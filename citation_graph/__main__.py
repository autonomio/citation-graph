"""Local entry points for setup, interactive exploration and exact tiers."""

import argparse
from pathlib import Path

from .data import download, materialize
from .graph import Graph, MissingPaper, QueryLimit


def main() -> None:
    parser = argparse.ArgumentParser(prog="citation-graph")
    parser.add_argument("--db", type=Path, default=Path("citation-graph.duckdb"))
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("setup", help="Verify the Parquet release and build DuckDB")
    setup.add_argument("--source", type=Path, help="Use a local directory with the release Parquet files")
    serve = commands.add_parser("serve", help="Start the playground, REST API and MCP tools")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    tiers = commands.add_parser("tiers", help="Return exact shortest-hop counts as JSON")
    tiers.add_argument("paper_id", type=int)
    tiers.add_argument("--depth", type=int, choices=range(1, 7), default=6)
    tiers.add_argument("--direction", choices=("citing", "cited"), default="citing")
    tiers.add_argument("--before", type=int)
    tiers.add_argument("--chronological", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "setup":
            if args.db.exists():
                parser.error(f"{args.db} already exists. Choose a new --db path to rebuild.")
            directory = args.source or Path("data")
            if args.source is None:
                download(directory)
            materialize(directory, args.db)
            print(f"Ready: {args.db}")
        elif args.command == "serve":
            import uvicorn
            from .api import create_app

            if not args.db.is_file():
                parser.error("Run setup before starting the playground.")
            uvicorn.run(create_app(args.db), host=args.host, port=args.port)
        else:
            result = Graph(args.db).reach(
                args.paper_id, args.depth, args.direction, args.chronological, args.before,
            )
            print(result.model_dump_json(indent=2))
    except (OSError, ValueError, MissingPaper, QueryLimit) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
