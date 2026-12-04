"""Download and verify the release, then initialize a local DuckDB database."""

import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb

PACKAGE = Path(__file__).parent
RELEASE = json.loads((PACKAGE / "release.json").read_text())
HASHES = {
    Path(filename).name: digest
    for digest, filename in (
        line.split() for line in (PACKAGE / "SHA256SUMS").read_text().splitlines()
    )
}


def verify(directory: Path) -> None:
    for name, expected in HASHES.items():
        with (directory / name).open("rb") as source:
            actual = hashlib.file_digest(source, "sha256").hexdigest()
        if actual != expected:
            raise ValueError(f"Checksum mismatch: {directory / name}")


def download(directory: Path) -> None:
    from huggingface_hub import snapshot_download

    directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory) as temporary:
        temp = Path(temporary)
        snapshot_download(
            repo_id=RELEASE["repo"],
            repo_type="dataset",
            revision=RELEASE["revision"],
            allow_patterns=[f"data/{name}" for name in HASHES],
            local_dir=temp,
        )
        verify(temp / "data")
        for name in HASHES:
            (temp / "data" / name).replace(directory / name)


def materialize(directory: Path, database: Path, *, check: bool = True) -> None:
    if check:
        verify(directory)
    database.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".citation-build-", dir=database.parent) as temp:
        pending = Path(temp) / "build.duckdb"
        with duckdb.connect(str(pending), config={"threads": 4, "memory_limit": "4GB"}) as db:
            files = sorted(str(directory / name) for name in HASHES if name.startswith("papers-"))
            db.execute("CREATE TABLE papers AS SELECT * FROM read_parquet(?) ORDER BY paper_id", [files])
            for table in ("citations", "coverage", "build_info"):
                db.execute(
                    f"CREATE TABLE {table} AS SELECT * FROM read_parquet(?)",
                    [str(directory / f"{table}.parquet")],
                )
            db.execute("""
                CREATE TABLE incoming_citations AS
                SELECT * FROM citations ORDER BY cited_id, citing_id
            """)
            db.execute("CHECKPOINT")
        # A concurrent or repeated setup cannot overwrite an existing database.
        database.hardlink_to(pending)
