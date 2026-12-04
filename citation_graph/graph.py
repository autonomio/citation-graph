"""Read-only graph queries shared by HTTP, MCP and the command line."""

from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from threading import BoundedSemaphore, Timer
from typing import Annotated, Literal

import duckdb
from pydantic import BaseModel, Field

from .data import RELEASE

PaperId = Annotated[int, Field(gt=0, le=2**63 - 1)]
Depth = Annotated[int, Field(ge=1, le=6)]
Limit = Annotated[int, Field(ge=1, le=50)]
Year = Annotated[int, Field(ge=1, le=3000)]
Direction = Literal["citing", "cited"]
MAX_VISITED = 2_000_000


class MissingPaper(Exception):
    pass


class QueryLimit(Exception):
    pass


class Paper(BaseModel):
    paper_id: int
    title: str | None
    year: int | None
    citation_count: int | None
    doi: str | None
    fields: list[str] | None
    is_anchor: bool


class Neighbor(Paper):
    influential: bool


class Tier(BaseModel):
    depth: int
    papers: int


class Reach(BaseModel):
    paper_id: int
    release: str
    dataset_revision: str = RELEASE["revision"]
    direction: Direction
    chronological: bool
    before: int | None
    tiers: list[Tier]


class Summary(BaseModel):
    dataset_repo: str = RELEASE["repo"]
    dataset_revision: str = RELEASE["revision"]
    release_id: str
    target_fraction: float
    source_edges: int
    kept_edges: int
    kept_papers: int
    uncovered_cohorts: int


class Search(BaseModel):
    title: str = Field(default="", max_length=160)
    year: Year | None = None
    field: str = Field(default="", max_length=80)
    limit: Limit = 15


def records(db: duckdb.DuckDBPyConnection, model, query: str, values=()):
    result = db.execute(query, values)
    names = [column[0] for column in result.description]
    return [model(**dict(zip(names, row, strict=True))) for row in result.fetchall()]


class Graph:
    def __init__(self, path: Path):
        self.path = path
        self.slots = BoundedSemaphore(2)

    @contextmanager
    def connect(self) -> Iterator[duckdb.DuckDBPyConnection]:
        if not self.path.is_file():
            raise QueryLimit("The local dataset has not been initialized.")
        if not self.slots.acquire(blocking=False):
            raise QueryLimit("Both query slots are busy. Retry shortly.")
        try:
            with duckdb.connect(str(self.path), read_only=True, config={
                "threads": 2, "memory_limit": "2GB", "enable_external_access": False,
            }) as db:
                timer = Timer(45, db.interrupt)
                timer.daemon = True
                timer.start()
                try:
                    yield db
                except (duckdb.InterruptException, duckdb.OutOfMemoryException) as error:
                    raise QueryLimit("Query exceeded its time or memory budget.") from error
                finally:
                    timer.cancel()
                    timer.join()
        finally:
            self.slots.release()

    def summary(self) -> Summary:
        with self.connect() as db:
            return records(db, Summary, "SELECT * EXCLUDE(target_edges) FROM build_info")[0]

    def search(self, filters: Search) -> list[Paper]:
        title = filters.title.strip()
        predicates = []
        values = []
        if title:
            predicates.append("contains(lower(title), lower(?))")
            values.append(title)
        if filters.year is not None:
            predicates.append("year = ?")
            values.append(filters.year)
        if filters.field.strip():
            predicates.append("list_contains(fields, ?)")
            values.append(filters.field.strip())
        where = "WHERE " + " AND ".join(predicates) if predicates else ""
        with self.connect() as db:
            return records(db, Paper, f"""
                SELECT * FROM papers {where}
                ORDER BY citation_count DESC NULLS LAST, paper_id LIMIT ?
            """, [*values, filters.limit])

    @staticmethod
    def find(db, paper_id: int) -> Paper:
        rows = records(db, Paper, "FROM papers WHERE paper_id = ?", [paper_id])
        if not rows:
            raise MissingPaper(f"CorpusID {paper_id} is absent from this snapshot.")
        return rows[0]

    def paper(self, paper_id: int) -> Paper:
        with self.connect() as db:
            return self.find(db, paper_id)

    def neighbors(
        self, paper_id: int, direction: Direction, limit: int,
    ) -> list[Neighbor]:
        table, near, far = edge_columns(direction)
        with self.connect() as db:
            self.find(db, paper_id)
            return records(db, Neighbor, f"""
                SELECT p.*, e.influential FROM {table} e
                JOIN papers p ON p.paper_id = e.{far}
                WHERE e.{near} = ?
                ORDER BY e.influential DESC, p.citation_count DESC NULLS LAST, p.paper_id
                LIMIT ?
            """, [paper_id, limit])

    def reach(
        self, paper_id: int, depth: int, direction: Direction,
        chronological: bool = False, before: int | None = None,
    ) -> Reach:
        table, near, far = edge_columns(direction)
        with self.connect() as db:
            seed = self.find(db, paper_id)
            if before is not None and (seed.year is None or seed.year >= before):
                raise ValueError("The selected paper must have a year before the cutoff.")
            release = db.execute("SELECT release_id FROM build_info").fetchone()[0]
            tiers = traverse(db, seed.paper_id, depth, table, near, far, chronological, before)
        return Reach(
            paper_id=paper_id, release=release, direction=direction,
            chronological=chronological, before=before, tiers=tiers,
        )


def edge_columns(direction: Direction) -> tuple[str, str, str]:
    if direction == "citing":
        return "incoming_citations", "cited_id", "citing_id"
    return "citations", "citing_id", "cited_id"


def traverse(db, seed: int, depth: int, table: str, near: str, far: str,
             chronological: bool, before: int | None) -> list[Tier]:
    db.execute("CREATE TEMP TABLE frontier AS SELECT ?::BIGINT AS paper_id", [seed])
    db.execute("CREATE TEMP TABLE seen AS FROM frontier")
    joins = ""
    if chronological or before is not None:
        joins += f"JOIN papers candidate ON candidate.paper_id = e.{far} "
    if chronological:
        joins += f"JOIN papers parent ON parent.paper_id = e.{near} "
    conditions = ["NOT EXISTS (SELECT 1 FROM seen WHERE paper_id = e." + far + ")"]
    if chronological:
        comparison = ">=" if far == "citing_id" else "<="
        conditions.append(f"candidate.year {comparison} parent.year")
    if before is not None:
        conditions.append("candidate.year < ?")
    unvisited = " AND ".join(conditions)
    remaining = MAX_VISITED
    tiers = []
    for level in range(1, depth + 1):
        params = [remaining + 1] if before is None else [before, remaining + 1]
        db.execute(f"""
            CREATE TEMP TABLE next_frontier AS
            SELECT DISTINCT e.{far} AS paper_id
            FROM frontier JOIN {table} e ON e.{near} = frontier.paper_id
            {joins}
            WHERE {unvisited}
            LIMIT ?
        """, params)
        count = db.execute("SELECT count(*) FROM next_frontier").fetchone()[0]
        if count > remaining:
            raise QueryLimit(f"Traversal exceeds {MAX_VISITED:,} papers. Lower the depth or apply a year cutoff.")
        tiers.append(Tier(depth=level, papers=count))
        if not count:
            tiers.extend(Tier(depth=k, papers=0) for k in range(level + 1, depth + 1))
            break
        remaining -= count
        db.execute("INSERT INTO seen FROM next_frontier")
        db.execute("DROP TABLE frontier")
        db.execute("ALTER TABLE next_frontier RENAME TO frontier")
    return tiers
