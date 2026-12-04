"""Shared read-only REST API and MCP tools."""

from contextlib import asynccontextmanager
import json
from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI, Query, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import BaseModel
from starlette.concurrency import run_in_threadpool

from .data import RELEASE
from .graph import (
    Depth, Direction, Graph, Limit, MissingPaper, Neighbor, Paper, PaperId,
    QueryLimit, Reach, Search, Summary, Year,
)

PACKAGE = Path(__file__).parent
WEB = PACKAGE / "web"
RANKINGS = json.loads((PACKAGE / "rankings.json").read_text())
Topic = Literal["protein", "vaccine"]


class RankingRow(BaseModel):
    paper_id: int
    title: str
    year: int
    papers: int
    branch_adjusted_credit: float
    peer_ratio: float


class Ranking(BaseModel):
    release: str = RELEASE["upstream_release"]
    dataset_revision: str = RELEASE["revision"]
    before: int = 2022
    metric: str = "branch-adjusted shortest-path credit / field-year peer benchmark"
    topic: Topic
    depth: int
    papers: list[RankingRow]


def ranking(topic: Topic, depth: Depth) -> Ranking:
    return Ranking(topic=topic, depth=depth, papers=RANKINGS[topic][str(depth)])


def create_app(database: Path) -> FastAPI:
    graph = Graph(database)
    mcp = FastMCP(
        "Autonomio Citation Graph", stateless_http=True, json_response=True,
        streamable_http_path="/",
    )
    readonly = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)

    @mcp.tool(annotations=readonly)
    async def dataset_summary() -> Summary:
        """Get the source release and counts for the retained graph."""
        return await run_in_threadpool(graph.summary)

    @mcp.tool(annotations=readonly)
    async def search_papers(filters: Search) -> list[Paper]:
        """Match a title phrase, optional year and exact field label. Rank by upstream citations."""
        return await run_in_threadpool(graph.search, filters)

    @mcp.tool(annotations=readonly)
    async def get_paper(paper_id: PaperId) -> Paper:
        """Get a record and its upstream citation count by Semantic Scholar CorpusID."""
        return await run_in_threadpool(graph.paper, paper_id)

    @mcp.tool(annotations=readonly)
    async def citation_neighbors(
        paper_id: PaperId, direction: Direction = "citing", limit: Limit = 15,
    ) -> list[Neighbor]:
        """Get retained direct citers or references for a record."""
        return await run_in_threadpool(graph.neighbors, paper_id, direction, limit)

    @mcp.tool(annotations=readonly)
    async def exact_citation_tiers(
        paper_id: PaperId, depth: Depth = 3, direction: Direction = "citing",
        chronological: bool = False, before: Year | None = None,
    ) -> Reach:
        """Count distinct records per shortest-hop layer of the retained graph."""
        return await run_in_threadpool(graph.reach, paper_id, depth, direction, chronological, before)

    @mcp.tool(annotations=readonly)
    def historical_tier_ranking(topic: Topic, depth: Depth = 1) -> Ranking:
        """Get the published pre-2022 protein or vaccine title benchmark at one tier."""
        return ranking(topic, depth)

    mcp_app = mcp.streamable_http_app()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        async with mcp.session_manager.run():
            yield

    app = FastAPI(
        title="Autonomio Citation Graph", version="0.1.0", lifespan=lifespan,
        description="Read-only queries on the S2AG 1% citation subset.",
    )

    @app.exception_handler(MissingPaper)
    async def missing(_: Request, error: MissingPaper):
        return JSONResponse({"detail": str(error)}, status_code=404)

    @app.exception_handler(QueryLimit)
    async def limited(_: Request, error: QueryLimit):
        return JSONResponse({"detail": str(error)}, status_code=503)

    @app.get("/api/v1/dataset", operation_id="dataset_summary")
    def dataset() -> Summary:
        return graph.summary()

    @app.get("/api/v1/papers", operation_id="search_papers")
    def papers(filters: Annotated[Search, Query()]) -> list[Paper]:
        return graph.search(filters)

    @app.get("/api/v1/papers/{paper_id}", operation_id="get_paper")
    def paper(paper_id: PaperId) -> Paper:
        return graph.paper(paper_id)

    @app.get("/api/v1/papers/{paper_id}/citations", operation_id="citation_neighbors")
    def citations(paper_id: PaperId, direction: Direction = "citing", limit: Limit = 15) -> list[Neighbor]:
        return graph.neighbors(paper_id, direction, limit)

    @app.get("/api/v1/papers/{paper_id}/tiers", operation_id="exact_citation_tiers", response_model=Reach)
    def tiers(
        paper_id: PaperId, depth: Depth = 3, direction: Direction = "citing",
        chronological: bool = False, before: Year | None = None,
    ) -> Reach | JSONResponse:
        try:
            return graph.reach(paper_id, depth, direction, chronological, before)
        except ValueError as error:
            return JSONResponse({"detail": str(error)}, status_code=422)

    @app.get("/api/v1/rankings/{topic}", operation_id="historical_tier_ranking")
    def rankings(topic: Topic, depth: Depth = 1) -> Ranking:
        return ranking(topic, depth)

    @app.get("/", include_in_schema=False)
    def playground():
        return FileResponse(WEB / "index.html")

    app.mount("/assets", StaticFiles(directory=WEB), name="assets")
    app.mount("/mcp", mcp_app)
    return app
