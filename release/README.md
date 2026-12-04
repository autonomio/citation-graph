---
license: odc-by
pretty_name: S2AG 1% Citation Graph
size_categories:
- 10M<n<100M
tags:
- bibliometrics
- citation-graph
- scholarly-metadata
configs:
- config_name: papers
  default: true
  data_files:
  - split: train
    path: data/papers-*.parquet
- config_name: citations
  data_files:
  - split: train
    path: data/citations.parquet
- config_name: coverage
  data_files:
  - split: train
    path: data/coverage.parquet
- config_name: build_info
  data_files:
  - split: train
    path: data/build_info.parquet
---

# S2AG 1% Citation Graph

A citation graph for finding highly cited scholarly works and tracing their references and citing works. It contains **24,367,642 scholarly records** and **59,459,123 directed citation edges** derived from the [November 17, 2026 Semantic Scholar Academic Graph release](https://api.semanticscholar.org/datasets/v1/release/2026-11-17).

The [GitHub project](https://github.com/autonomio/citation-graph) includes a DuckDB setup command, example queries, a playground, and research methods.

## How it was built

1. Group the 241,230,368 upstream paper records by Semantic Scholar field of study and publication year. Include each record in every field it carries, assign unlabelled records to `Unclassified`, and keep cohorts for missing years. Within each cohort, select the top 1% by upstream citation count, rounded up to at least one, breaking ties by CorpusID. This produced 2,607,803 distinct anchors.
2. Take citation candidates touching an anchor at either endpoint. Exclude null endpoints and self-loops, and collapse repeated directed pairs, using the logical OR of their influential flags.
3. Rank each anchor’s incoming and outgoing candidates independently. Prefer Semantic Scholar’s influential label, then edges joining two anchors, then a DuckDB hash and endpoint IDs. Sort edges by their best rank across the lists, with the influential label, hash and IDs as tie breakers. Keep 59,459,123 edges, the floor of 1% of the 5,945,912,364 raw upstream citation rows.
4. Include every anchor and every retained edge endpoint. Add upstream bibliographic metadata by CorpusID, lowercase DOI values, and deduplicate field labels. The Parquet exports contain one copy of each citation edge.

The production builder revision was `466aaa83f5470fb2b29ef48023d46f6e06f5c261`. The inputs were 60 paper shards and 418 citation shards.

## Tables

| Configuration | Rows | Fields |
|---|---:|---|
| `papers` | 24,367,642 | `paper_id` (Semantic Scholar CorpusID), `title`, `year`, `citation_count`, `doi`, `fields`, `is_anchor` |
| `citations` | 59,459,123 | `citing_id`, `cited_id`, `influential` (Semantic Scholar’s citation classification) |
| `coverage` | 5,787 | `field`, `year`, `source_papers`, `anchors`, `anchors_with_edges` |
| `build_info` | 1 | `release_id`, `target_fraction`, `source_edges`, `target_edges`, `kept_edges`, `kept_papers`, `uncovered_cohorts` |

Join both citation endpoints to `papers.paper_id`. An edge points from the citing work to the cited work. Hub configurations use the conventional `train` split name for the sole partition of each table.

## Use in a literature review

Filter for a topic and rank candidates with `citation_count`, Semantic Scholar's direct citation count for the source snapshot. Use the retained edges to expand from promising candidates, then screen relevance and study quality. Compare works within similar fields and publication years when citation opportunity matters. For a systematic review, apply the review’s database search and eligibility criteria. [TARCiS citation-search guidance](https://doi.org/10.1136/bmj-2023-078384)

```sql
SELECT paper_id, title, year, citation_count
FROM read_parquet('data/papers-*.parquet')
WHERE year = 2020 AND list_contains(fields, 'Computer Science')
ORDER BY citation_count DESC NULLS LAST, paper_id
LIMIT 10;
```

In seven spot checks against the full source papers table, the subset preserved every top-ten entry by source citation count. The global list, three field-year cohorts and two title-word cohorts retained all top 100. A recent title-phrase cohort retained 99. Source counts matched for every retained entry in these checks.

| Source query | Top 10 retained | Top 100 retained |
|---|---:|---:|
| All records | 10 | 100 |
| Biology, 2020 | 10 | 100 |
| Computer Science, 2020 | 10 | 100 |
| Medicine, 2015 | 10 | 100 |
| Title word “protein”, before 2022 | 10 | 100 |
| Title word “vaccine”, before 2022 | 10 | 100 |
| Title phrase “graph neural network” or “graph neural networks”, 2022 onward | 10 | 99 |

## Limitations

The graph is a selective sample. An edge can be dropped even when both endpoint records are present, so direct degree, centrality and shortest-path tiers describe this graph. For example, Lowry et al.'s protein measurement paper has 301,481 upstream citations and 3,646 retained direct citing records. Arbitrary topic filters can miss top-cited works. The dataset includes bibliographic metadata and citation relationships.

Of the 5,787 field-year cohorts across 25 labels, 337 have zero retained edges incident to their anchors, including 3 of 3,175 cohorts dated 1900–2026. A total of 342,903 records have a missing year and 20,951 have a missing or blank title. Missing upstream citation counts were set to zero during ingestion. Edge endpoints absent from the source papers table retain null metadata. Source records can represent different versions of the same work.

The sample retains upstream linkage errors. For example, CorpusID `761710` (an Elsevier publisher’s note, 303,639 upstream citations) receives an edge from a Springer Nature paper whose own publisher’s note appears after its references. CorpusID `124633341` (an alphabetic section of an 1827 bibliography, 170,904 upstream citations) receives an edge from a quantum machine learning paper whose references contain no such work. Screen high-ranked records and their citation evidence before interpreting citation counts as scholarly influence. [DeepImageJ](https://www.nature.com/articles/s41592-021-01262-9) · [Marsden’s chapter](https://doi.org/10.1017/CBO9781139207249.009) · [Quantum machine learning paper](https://arxiv.org/html/1803.07128)

The release preserves the sampled edges before any analysis-specific chronology filtering. The recorded citing year predates the cited year on 810,382 edges. One or both years are missing on 1,426,638 edges. Publication-version and metadata differences can also produce these discrepancies.

## License and attribution

Contains information from the Allen Institute for AI’s [Semantic Scholar Academic Graph, November 17, 2026 release](https://api.semanticscholar.org/datasets/v1/release/2026-11-17), made available under the [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/). The database has been sampled, deduplicated and converted to Parquet. Rights in individual works and independently protected content follow their respective terms. See [NOTICE](NOTICE.md).

Please cite:

- Kinney, Rodney, et al. (2023). *The Semantic Scholar Open Data Platform*. arXiv:2301.10140. [DOI](https://doi.org/10.48550/arXiv.2301.10140)
- Cohan, Arman, Waleed Ammar, Madeleine van Zuylen, and Field Cady (2019). *Structural Scaffolds for Citation Intent Classification in Scientific Publications*. NAACL-HLT. [DOI](https://doi.org/10.18653/v1/N19-1361)
