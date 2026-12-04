from pathlib import Path

import duckdb
from fastapi.testclient import TestClient
import pytest

from citation_graph.api import create_app
from citation_graph.graph import Graph, QueryLimit


@pytest.fixture
def database(tmp_path: Path) -> Path:
    path = tmp_path / "test.duckdb"
    with duckdb.connect(str(path)) as db:
        db.execute("""
            CREATE TABLE papers (
                paper_id BIGINT, title VARCHAR, year INTEGER, citation_count INTEGER,
                doi VARCHAR, fields VARCHAR[], is_anchor BOOLEAN
            );
            INSERT INTO papers VALUES
                (1, 'Seed protein paper', 2010, 100, NULL, ['Biology'], true),
                (2, 'Protein study', 2011, 23, NULL, ['Biology'], true),
                (3, 'Another study', 2012, 31, NULL, ['Chemistry'], false),
                (4, 'Via two routes', 2013, 5, NULL, NULL, false),
                (5, 'Impossible year', 2009, NULL, NULL, NULL, false),
                (6, 'Beyond cutoff', 2022, 7, NULL, NULL, false),
                (7, 'Missing year', NULL, 0, NULL, NULL, false),
                (8, 'Isolate', 2020, 0, NULL, NULL, false);
            CREATE TABLE citations(citing_id BIGINT, cited_id BIGINT, influential BOOLEAN);
            INSERT INTO citations VALUES
                (2,1,true),(3,1,false),(4,2,true),(4,3,true),(1,4,false),
                (5,1,false),(6,2,false),(7,1,false);
            CREATE TABLE incoming_citations AS FROM citations ORDER BY cited_id, citing_id;
            CREATE TABLE build_info AS
            SELECT '2026-11-17' AS release_id, 0.01 AS target_fraction,
                   800 AS source_edges, 8 AS target_edges, 8 AS kept_edges,
                   8 AS kept_papers, 0 AS uncovered_cohorts;
        """)
    return path


def test_shortest_tiers_and_filters(database):
    graph = Graph(database)
    counts = lambda result: [tier.papers for tier in result.tiers]
    assert counts(graph.reach(1, 6, "citing")) == [4, 2, 0, 0, 0, 0]
    assert counts(graph.reach(1, 3, "citing", True, 2022)) == [2, 1, 0]
    assert counts(graph.reach(1, 3, "cited")) == [1, 2, 0]
    assert counts(graph.reach(8, 2, "citing")) == [0, 0]
    with pytest.raises(ValueError):
        graph.reach(6, 2, "citing", before=2022)


def test_over_budget_is_not_a_partial_result(database, monkeypatch):
    monkeypatch.setattr("citation_graph.graph.MAX_VISITED", 1)
    with pytest.raises(QueryLimit):
        Graph(database).reach(1, 3, "citing")


def test_http_and_mcp_use_the_same_data(database):
    with TestClient(create_app(database), base_url="http://127.0.0.1:8000") as client:
        response = client.get("/api/v1/papers", params={"title": "protein", "field": "Biology"})
        assert [p["paper_id"] for p in response.json()] == [1, 2]
        assert client.get("/api/v1/papers/1/tiers?depth=7").status_code == 422
        assert client.get("/api/v1/papers/1/citations?limit=51").status_code == 422
        assert client.get("/api/v1/papers/999").status_code == 404
        assert client.get("/api/v1/rankings/protein?depth=6").json()["papers"][0]["paper_id"] == 677129
        assert client.get("/").status_code == 200
        assert client.get("/assets/finlandica.woff2").status_code == 200
        rest = client.get("/api/v1/papers/1/tiers?depth=2").json()

        headers = {"Accept": "application/json, text/event-stream"}
        init = client.post("/mcp/", headers=headers, json={
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-11-25", "capabilities": {},
                       "clientInfo": {"name": "pytest", "version": "0"}},
        })
        assert init.status_code == 200
        tools = client.post("/mcp/", headers=headers, json={
            "jsonrpc": "2.0", "id": 2, "method": "tools/list",
        }).json()["result"]["tools"]
        assert len(tools) == 6 and all(item["annotations"]["readOnlyHint"] for item in tools)
        response = client.post("/mcp/", headers=headers, json={
            "jsonrpc": "2.0", "id": 3, "method": "tools/call",
            "params": {"name": "exact_citation_tiers", "arguments": {"paper_id": 1, "depth": 2}},
        })
        assert response.json()["result"]["structuredContent"] == rest
