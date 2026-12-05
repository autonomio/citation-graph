# Citation graph

An Autonomio playground and read-only API for finding highly cited scholarly work and tracing citation paths. The verified release contains 24,367,642 scholarly records and 59,459,123 directed edges from the November 17, 2026 Semantic Scholar Academic Graph snapshot.

The [Hugging Face dataset](https://huggingface.co/datasets/Autonomio/citation-graph) contains the Parquet shards. This repository contains the build, queries, application, and reviewed dataset documentation. The [release manifest](citation_graph/release.json) pins the data revision and source builder. [Expected SHA-256 digests](citation_graph/SHA256SUMS) cover every data shard.

## Get started

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run:

```sh
uv run --locked citation-graph setup
uv run --locked citation-graph serve
```

Open [the playground](http://127.0.0.1:8000/). Setup downloads 1.50 GB, verifies every shard, and builds a read-only query database with both edge orderings. Allow approximately 8 GB of free disk space for data, the database, and temporary build files. The application serves the dataset locally once setup completes. To initialize from previously downloaded shards, pass `setup --source /path/to/data`.

## Query the graph

The playground uses the same queries as the REST API and MCP tools.

```sh
curl -G http://127.0.0.1:8000/api/v1/papers --data-urlencode 'title=Attention is all you need'
curl 'http://127.0.0.1:8000/api/v1/papers/13756489/tiers?depth=3&chronological=true'
curl 'http://127.0.0.1:8000/api/v1/rankings/protein?depth=6'
uv run --locked citation-graph tiers 13756489 --depth 3 --chronological
```

| Interface | Location |
| --- | --- |
| Playground | [127.0.0.1:8000](http://127.0.0.1:8000/) |
| REST reference | [/docs](http://127.0.0.1:8000/docs) |
| Agent-readable API schema | [/openapi.json](http://127.0.0.1:8000/openapi.json) |
| MCP Streamable HTTP | `http://127.0.0.1:8000/mcp/` |
| DuckDB examples | [examples/queries.sql](examples/queries.sql) |

MCP exposes the snapshot summary, paper search and lookup, retained direct citations, exact tiers, and historical rankings. For local SQL, open `citation-graph.duckdb` with DuckDB in read-only mode. If you have the DuckDB CLI, run `duckdb -readonly citation-graph.duckdb < examples/queries.sql`.

## Research use

Use `citation_count` to rank by Semantic Scholar's source citation count. The graph walk starts from a CorpusID and counts each reachable record once, at its first distance. `citing` walks from the seed to its citing records. `cited` follows its references. The optional year screen requires known years in a compatible order. An exclusive `before` cutoff applies to the seed and each visited record.

Live traversal stops with an explicit error if it exceeds 2 million visited records, 45 seconds, or the database memory budget. [Methods and archived results](research/README.md) describe the separate weighted and field-year-normalized studies, the exact-tier algorithm, known source linkage errors, and what can be reproduced from the released files.

## Attribution

The derived database is ODC-BY 1.0. Follow the [dataset card](release/README.md) and [attribution notice](release/NOTICE.md) when reusing it. Cite the Hub revision and this repository revision for reproducible analysis.

The application and analysis code use the [MIT License](LICENSE). Finlandica uses the [SIL Open Font License](citation_graph/web/finlandica-OFL.txt).

## Maintain the release

Review dataset-card changes in `release/` through a GitHub pull request. After merge, publish just the reviewed text files with the Hugging Face CLI:

```sh
hf upload Autonomio/citation-graph release . --repo-type dataset --include README.md --include NOTICE.md
```

For a new data release, verify the exported Parquet files, upload them with the reviewed card and notices, and update the release manifest and digest list to the verified Hub commit. Documentation updates leave older pinned releases available.
