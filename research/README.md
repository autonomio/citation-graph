# Graph methods and research artifacts

## Dataset construction

The verified Parquet files derive from the `papers` and `citations` datasets in the November 17, 2026 S2AG release. [The dataset card](../release/README.md) documents the two selection steps, full snapshot checks and known defects. [The original builder](build_subset.py) records the source schema, ranking rules, and exact tie-breaks. It accepts local shards or official bulk downloads with a Semantic Scholar API key.

## Exact tiers

Write each retained edge as `citing → cited`. For forward influence, traverse the reverse direction from the seed. At depth \(k\), collect neighbors of the previous frontier and remove every record already reached at a shorter depth, including the seed. The frontier cardinality is the number of records at exact shortest distance \(k\). Cycles, multiple paths, and equal-hop convergence never cause double counting.

[The SQL examples](../examples/queries.sql) show two layers explicitly. The [query implementation](../citation_graph/graph.py) extends the same operation through six layers. The two example methods can be compared on the same local dataset. The earliest permitted citing year is the cited year when the year screen is active. Same-year ordering follows the recorded links.

## Archived analyses

| Analysis | Outputs | Scoring source |
| --- | --- | --- |
| Recent cohorts | [Six tiers and holdout checks](s2ag-cleaned-tier-rankings.md) | [chronological.cpp](chronological.cpp) |
| All fields before 2022 | [Six tier rankings](s2ag-top-ten-before-2022.md) | [historical.cpp](historical.cpp) |
| Title cohorts before 2022 | [Protein](pre-2022-protein.md), [vaccine](pre-2022-vaccine.md), [API result data](../citation_graph/rankings.json) | [historical.cpp](historical.cpp) |

The archived ranking reports use weighted shortest paths. Each step multiplies credit by `1 / (retained_reference_count + 15)`. The branch-adjusted score subtracts the strongest branch into the seed. Field-year comparisons divide the score by the peer benchmark described in each report. These ranks use date corrections, record screenings, and cohort peer calculations performed for the original analyses. The live API replays the archived title rankings and computes fresh exact counts from the released graph. The reports preserve their original caveats. Some original screening and cohort intermediates are outside this release, so reproducing every archived rank requires those inputs.

The original C++ kernels compile with `c++ -O2 -std=c++20 -pthread`. Both accept headerless `citing_id,cited_id` and `paper_id,year` CSV files, a whitespace-separated `paper_id YYYYMMDD` dates file, one excluded CorpusID per line, worker count, and smoothing value. Empty date and exclusion files use source years and unadjusted record eligibility. To run a simple exact-score audit for one pre-2022 paper from the local database, export the graph and known pre-2022 years with DuckDB, then use an archival kernel:

```sql
COPY (SELECT citing_id, cited_id FROM citations) TO 'edges.csv' (HEADER false);
COPY (SELECT paper_id, year FROM papers WHERE year < 2022) TO 'years.csv' (HEADER false);
```

```sh
c++ -O2 -std=c++20 -pthread research/historical.cpp -o historical
touch dates.txt excluded.txt
./historical edges.csv years.csv dates.txt excluded.txt 1 15 audit 677129
```

The raw graph preserves upstream bibliographic anomalies. Screens and sensitivity checks matter most where one questionable, highly connected record can influence many indirect paths.
