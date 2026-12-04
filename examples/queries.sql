-- Run against the local citation-graph.duckdb.
-- List the most cited computer science records in the 2020 snapshot cohort.
SELECT paper_id, title, year, citation_count
FROM papers
WHERE year = 2020 AND list_contains(fields, 'Computer Science')
ORDER BY citation_count DESC NULLS LAST, paper_id
LIMIT 10;

-- Retained direct citers of the Transformer paper.
SELECT p.paper_id, p.title, p.year, c.influential
FROM incoming_citations c
JOIN papers p ON p.paper_id = c.citing_id
WHERE c.cited_id = 13756489
ORDER BY c.influential DESC, p.citation_count DESC NULLS LAST, p.paper_id
LIMIT 10;

-- Two exact forward tiers. Anti-join the seed and tier 1 before counting tier 2.
WITH first_tier AS (
  SELECT citing_id AS paper_id
  FROM incoming_citations
  WHERE cited_id = 13756489
),
second_tier AS (
  SELECT DISTINCT e.citing_id AS paper_id
  FROM first_tier f
  JOIN incoming_citations e ON e.cited_id = f.paper_id
  WHERE e.citing_id <> 13756489
    AND NOT EXISTS (SELECT 1 FROM first_tier WHERE paper_id = e.citing_id)
)
SELECT 1 AS tier, count(*) AS papers FROM first_tier
UNION ALL
SELECT 2 AS tier, count(*) AS papers FROM second_tier
ORDER BY tier;

-- Assess how well a cohort's anchors connect to the sampled graph.
SELECT field, year, source_papers, anchors, anchors_with_edges
FROM coverage
WHERE year = 2020
ORDER BY field;
