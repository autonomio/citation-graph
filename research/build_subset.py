#!/usr/bin/env python3
"""Build a citation backbone in DuckDB. Requires Python and the duckdb package.

Bulk: set S2_API_KEY or pass --key-file, then select a release with --release.
Local: supply --papers and --citations one or more times for each data type.
Re-run the same command to resume. Use a dedicated --work directory per build.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import time
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

API = "https://api.semanticscholar.org/datasets/v1/release"
CITATION_BATCH_SIZE = 1_000_000


class RejectedShardLink(Exception):
    """The download host rejected a signed shard URL."""


def api(path, key=None):
    request = Request(f"{API}/{path}", headers={"x-api-key": key} if key else {})
    delays = (2, 4, 8, 16, 32, 0)
    for delay in delays:
        try:
            with urlopen(request, timeout=60) as response:
                return json.load(response)
        except (OSError, URLError) as error:
            status = error.code if isinstance(error, HTTPError) else None
            retry = status is None or status == 429 or status >= 500
            if not retry or not delay:
                detail = f"HTTP {status}" if status else type(error).__name__
                raise SystemExit(f"S2AG API failed ({detail}) for {path}") from None
            retry_after = error.headers.get("Retry-After", "") if isinstance(error, HTTPError) else ""
            pause = max(delay, int(retry_after)) if retry_after.isdecimal() else delay
            print(f"S2AG API busy for {path}; retrying in {pause}s", flush=True)
            time.sleep(pause)


def shard_urls(release, dataset, key):
    files = api(f"{release}/dataset/{dataset}", key)["files"]
    if not files:
        raise SystemExit(f"No files listed for {release}/{dataset}")
    urls = {urlsplit(url).path: url for url in files}
    if len(urls) != len(files):
        raise SystemExit(f"Duplicate shard paths listed for {release}/{dataset}")
    return urls


def manifest_expiry(urls):
    fallback = time.time() + 600
    expirations = []
    for url in urls.values():
        query = parse_qs(urlsplit(url).query)
        if "X-Amz-Date" in query and "X-Amz-Expires" in query:
            signed = datetime.strptime(query["X-Amz-Date"][0], "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
            expirations.append(signed.timestamp() + int(query["X-Amz-Expires"][0]) - 120)
        elif "Expires" in query and query["Expires"][0].isdecimal():
            expirations.append(int(query["Expires"][0]) - 120)
        else:
            expirations.append(fallback)
    return min(expirations)


def download(url, path):
    if urlsplit(url).scheme != "https":
        raise SystemExit("The S2AG API supplied a non-HTTPS download URL")
    for attempt in range(3):
        try:
            with urlopen(url, timeout=120) as response, path.open("wb") as output:
                shutil.copyfileobj(response, output, length=1024 * 1024)
                size = response.headers.get("Content-Length")
                if size is not None and output.tell() != int(size):
                    raise OSError("incomplete download")
            return
        except (OSError, URLError) as error:
            path.unlink(missing_ok=True)
            if isinstance(error, HTTPError) and error.code in (400, 403):
                error.close()
                raise RejectedShardLink(error.code) from None
            if attempt == 2:
                detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else type(error).__name__
                raise SystemExit(f"Shard download failed ({detail}). Re-run to resume.") from None
            time.sleep(2 ** attempt)


def download_shard(get_urls, dataset, sources, source, path):
    for refresh in (False, True):
        urls = get_urls(dataset, refresh=refresh)
        if sorted(urls) != sources:
            raise SystemExit(f"The shard listing for {dataset} changed during the build")
        try:
            download(urls[source], path)
            return
        except RejectedShardLink as error:
            status = error.args[0]
            if refresh:
                raise SystemExit(
                    f"{dataset} shard download failed (HTTP {status}) after refreshing its link. Re-run to resume."
                ) from None
            print(f"{dataset} shard link rejected (HTTP {status}); refreshing the manifest", flush=True)


def ingest_citation_shard(db, path):
    db.execute("""
        CREATE TEMP TABLE shard_edges AS
        SELECT row_number() OVER () - 1 AS shard_row,
               citingcorpusid AS citing_id, citedcorpusid AS cited_id,
               coalesce(isinfluential, false) AS influential
        FROM read_ndjson(?, columns = {
            citingcorpusid: 'BIGINT', citedcorpusid: 'BIGINT', isinfluential: 'BOOLEAN'
        }, maximum_object_size = 67108864)
    """, [str(path)])
    rows = db.execute("SELECT count(*) FROM shard_edges").fetchone()[0]
    for start in range(0, rows, CITATION_BATCH_SIZE):
        db.execute("""
            INSERT INTO candidates
            SELECT e.citing_id, e.cited_id, e.influential,
                   src.paper_id IS NOT NULL, dst.paper_id IS NOT NULL
            FROM shard_edges e
            LEFT JOIN anchors src ON src.paper_id = e.citing_id
            LEFT JOIN anchors dst ON dst.paper_id = e.cited_id
            WHERE e.shard_row >= ? AND e.shard_row < ?
              AND e.citing_id IS NOT NULL AND e.cited_id IS NOT NULL
              AND e.citing_id <> e.cited_id
              AND (src.paper_id IS NOT NULL OR dst.paper_id IS NOT NULL)
        """, [start, start + CITATION_BATCH_SIZE])
    db.execute("DROP TABLE shard_edges")
    return rows


def ingest(db, dataset, sources, scratch, get_urls=None):
    for number, source in enumerate(sources):
        if db.execute("FROM completed WHERE dataset = ? AND shard = ?", [dataset, number]).fetchone():
            continue
        print(f"{dataset} shard {number + 1}/{len(sources)}", flush=True)
        path = scratch / "current.jsonl.gz" if get_urls else source
        if get_urls:
            download_shard(get_urls, dataset, sources, source, path)
        try:
            db.begin()
            if dataset == "papers":
                db.execute("""
                    INSERT INTO paper_input
                    SELECT corpusid, title, year, coalesce(citationcount, 0), lower(externalids.DOI),
                           list_distinct(list_transform(s2fieldsofstudy, lambda field: field.category))
                    FROM read_ndjson(?, columns = {
                        corpusid: 'BIGINT', title: 'VARCHAR', year: 'INTEGER',
                        citationcount: 'INTEGER', externalids: 'STRUCT(DOI VARCHAR)',
                        s2fieldsofstudy: 'STRUCT(category VARCHAR)[]'
                    }, maximum_object_size = 67108864)
                    WHERE corpusid IS NOT NULL
                """, [str(path)])
                rows = None
            else:
                rows = ingest_citation_shard(db, path)
            db.execute("INSERT INTO completed VALUES (?, ?, ?)", [dataset, number, rows])
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            if get_urls:
                path.unlink(missing_ok=True)


def select_anchors(db, fraction):
    db.execute("""
        CREATE TABLE IF NOT EXISTS anchor_cohorts AS
        WITH labeled AS (
            SELECT paper_id, year, citation_count,
                   unnest(CASE WHEN coalesce(len(fields), 0) = 0
                               THEN ['Unclassified'] ELSE fields END) AS field
            FROM paper_input
        ), ranked AS (
            SELECT *, count(*) OVER cohort AS cohort_size,
                   row_number() OVER (cohort ORDER BY citation_count DESC, paper_id) AS rank
            FROM labeled
            WINDOW cohort AS (PARTITION BY field, year)
        )
        SELECT paper_id, field, year, cohort_size
        FROM ranked
        WHERE rank <= greatest(1, ceil(cohort_size * ?))
    """, [fraction])
    db.execute("CREATE TABLE IF NOT EXISTS anchors AS SELECT DISTINCT paper_id FROM anchor_cohorts")


def publish(db, output, release, fraction):
    rows = db.execute("SELECT coalesce(sum(rows), 0) FROM completed WHERE dataset = 'citations'").fetchone()[0]
    target = int(rows * fraction)
    if not target:
        raise SystemExit("The requested edge fraction rounds down to zero")
    partial = output.with_name(output.name + ".incomplete")
    partial.unlink(missing_ok=True)
    partial.with_name(partial.name + ".wal").unlink(missing_ok=True)
    # Quote the path because ATTACH does not accept bound parameters.
    escaped_path = str(partial).replace("'", "''")
    db.execute(f"ATTACH '{escaped_path}' AS result")
    # External sorting can spill, while a large top-N heap must fit in memory.
    db.execute("SET disabled_optimizers = 'top_n'")
    print("Publishing: deduplicating citation candidates", flush=True)
    db.execute("""
        CREATE TEMP TABLE publish_unique_edges AS
        SELECT citing_id, cited_id, bool_or(influential) AS influential,
               bool_or(src_anchor) AS src_anchor, bool_or(dst_anchor) AS dst_anchor
        FROM candidates GROUP BY citing_id, cited_id
    """)
    print("Publishing: ranking each anchor's citations", flush=True)
    db.execute("""
        CREATE TEMP TABLE publish_ranked_edges AS
        WITH visits AS (
            SELECT *, citing_id AS anchor, true AS outgoing FROM publish_unique_edges WHERE src_anchor
            UNION ALL
            SELECT *, cited_id AS anchor, false AS outgoing FROM publish_unique_edges WHERE dst_anchor
        )
        SELECT citing_id, cited_id, influential, row_number() OVER (
            PARTITION BY anchor, outgoing
            ORDER BY influential DESC, (src_anchor AND dst_anchor) DESC,
                     hash(citing_id, cited_id), citing_id, cited_id
        ) AS neighbor_rank
        FROM visits
    """)
    db.execute("DROP TABLE publish_unique_edges")
    print("Publishing: applying the edge cap", flush=True)
    db.execute("""
        CREATE TEMP TABLE publish_edge_scores AS
        SELECT citing_id, cited_id, bool_or(influential) AS influential, min(neighbor_rank) AS score
        FROM publish_ranked_edges GROUP BY citing_id, cited_id
    """)
    db.execute("DROP TABLE publish_ranked_edges")
    db.execute(f"""
        CREATE TEMP TABLE publish_kept_edges AS
        SELECT citing_id, cited_id, influential FROM publish_edge_scores
        ORDER BY score, influential DESC, hash(citing_id, cited_id), citing_id, cited_id
        LIMIT {target}
    """)
    db.execute("DROP TABLE publish_edge_scores")
    db.execute("""
        CREATE TABLE result.citations AS
        SELECT * FROM publish_kept_edges ORDER BY citing_id, cited_id
    """)
    db.execute("DROP TABLE publish_kept_edges")
    db.execute("""
        CREATE TABLE result.incoming_citations AS
        SELECT * FROM result.citations ORDER BY cited_id, citing_id
    """)
    print("Publishing: joining paper metadata and measuring coverage", flush=True)
    db.execute("""
        CREATE TEMP TABLE publish_paper_ids AS
        WITH kept AS (
            SELECT citing_id AS paper_id, false AS is_anchor, true AS linked FROM result.citations
            UNION ALL SELECT cited_id, false, true FROM result.citations
            UNION ALL SELECT paper_id, true, false FROM anchors
        )
        SELECT paper_id, bool_or(is_anchor) AS is_anchor, bool_or(linked) AS linked
        FROM kept GROUP BY paper_id
    """)
    db.execute("""
        CREATE TEMP TABLE publish_paper_details AS
        SELECT paper_id, title, year, citation_count, doi, fields, is_anchor
        FROM publish_paper_ids LEFT JOIN paper_input USING (paper_id)
    """)
    db.execute("""
        CREATE TABLE result.papers AS
        SELECT * FROM publish_paper_details ORDER BY paper_id
    """)
    db.execute("DROP TABLE publish_paper_details")
    db.execute("""
        CREATE TEMP TABLE publish_linked_anchors AS
        SELECT paper_id FROM publish_paper_ids WHERE is_anchor AND linked
    """)
    db.execute("DROP TABLE publish_paper_ids")
    db.execute("""
        CREATE TABLE result.coverage AS
        SELECT field, year, max(cohort_size) AS source_papers, count(*) AS anchors,
               count(linked.paper_id) AS anchors_with_edges
        FROM anchor_cohorts LEFT JOIN publish_linked_anchors linked USING (paper_id)
        GROUP BY field, year ORDER BY field, year
    """)
    db.execute("DROP TABLE publish_linked_anchors")
    db.execute("""
        CREATE TABLE result.build_info AS
        SELECT ? AS release_id, ? AS target_fraction, ? AS source_edges, ? AS target_edges,
               (SELECT count(*) FROM result.citations) AS kept_edges,
               (SELECT count(*) FROM result.papers) AS kept_papers,
               (SELECT count(*) FROM result.coverage WHERE anchors_with_edges = 0) AS uncovered_cohorts
    """, [release, fraction, rows, target])
    columns = ("release_id", "target_fraction", "source_edges", "target_edges", "kept_edges",
               "kept_papers", "uncovered_cohorts")
    report = dict(zip(columns, db.execute("FROM result.build_info").fetchone()))
    db.execute("DETACH result")
    partial.rename(output)
    print(json.dumps(report), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", default="latest")
    parser.add_argument("--key-file", type=Path)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fraction", type=float, default=0.01)
    parser.add_argument("--memory", default="12GB")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--spill-limit", default="160GB")
    parser.add_argument("--papers", type=Path, action="append")
    parser.add_argument("--citations", type=Path, action="append")
    args = parser.parse_args()
    if not 0 < args.fraction <= 1 or args.threads < 1 or bool(args.papers) != bool(args.citations):
        parser.error("Supply a fraction in (0, 1], positive threads, and both local input types or neither")
    if args.output.exists():
        parser.error("The output database already exists")
    scratch = args.work.resolve()
    output = args.output.resolve()
    if output in {scratch / "staging.duckdb", scratch / "current.jsonl.gz", scratch / "build.json"}:
        parser.error("The output path conflicts with a staging file")
    remote = not args.papers
    scratch.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    config_path = scratch / "build.json"
    previous = json.loads(config_path.read_text()) if config_path.is_file() else None
    get_urls = None
    if remote:
        key = args.key_file.read_text().strip() if args.key_file else os.environ.get("S2_API_KEY")
        if not key:
            parser.error("Bulk access requires S2_API_KEY or --key-file")
        if args.release == "latest":
            release = previous["release"] if previous and previous["mode"] == "bulk" else api("latest")["release_id"]
        else:
            release = args.release
        manifests = {}

        def get_urls(dataset, *, refresh=False):
            expires, urls = manifests.get(dataset, (0, {}))
            if refresh or time.time() >= expires:
                urls = shard_urls(release, dataset, key)
                manifests[dataset] = manifest_expiry(urls), urls
            return urls

        files = {name: sorted(get_urls(name)) for name in ("papers", "citations")}
        config = {"mode": "bulk", "release": release, "shards": files}
    else:
        release = "local"
        files = {"papers": list(map(Path.resolve, args.papers)),
                 "citations": list(map(Path.resolve, args.citations))}
        config = {"mode": "local", "release": release, "shards": {
            name: [[str(path), path.stat().st_size, path.stat().st_mtime_ns] for path in paths]
            for name, paths in files.items()
        }}
    config["fraction"] = args.fraction
    if previous is not None and previous != config:
        parser.error("The work directory already belongs to a different build")
    if previous is None:
        pending = config_path.with_suffix(".tmp")
        pending.write_text(json.dumps(config, indent=2) + "\n")
        pending.replace(config_path)
    import duckdb

    db = duckdb.connect(str(scratch / "staging.duckdb"), config={
        "memory_limit": args.memory, "threads": args.threads,
        "temp_directory": str(scratch / "spill"), "preserve_insertion_order": False,
        "max_temp_directory_size": args.spill_limit,
    })
    try:
        db.execute("""
            CREATE TABLE IF NOT EXISTS completed (dataset VARCHAR, shard INTEGER, rows BIGINT);
            CREATE TABLE IF NOT EXISTS paper_input (
                paper_id BIGINT, title VARCHAR, year INTEGER, citation_count INTEGER, doi VARCHAR, fields VARCHAR[]
            );
            CREATE TABLE IF NOT EXISTS candidates (
                citing_id BIGINT, cited_id BIGINT, influential BOOLEAN, src_anchor BOOLEAN, dst_anchor BOOLEAN
            );
        """)
        ingest(db, "papers", files["papers"], scratch, get_urls)
        select_anchors(db, args.fraction)
        ingest(db, "citations", files["citations"], scratch, get_urls)
        publish(db, output, release, args.fraction)
    finally:
        db.close()


if __name__ == "__main__":
    main()
