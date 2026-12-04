# S2AG influence after citation data screening

Publication window runs from November 30, 2024 through November 30, 2026. The underlying 1% citation subset is the November 17, 2026 release. All scores are derived from that release.

## Citation data screen

Traversal requires a recorded publication year. Known arXiv posting months and available publication dates tighten chronological ordering. An edge within the same year can still remain when its exact chronology is unavailable.

| Edge accounting | Edges |
|---|---:|
| Original subset | 59,459,123 |
| Outside the candidate years at one or both endpoints, including unknown years | 56,532,881 |
| Known out-of-window or quarantined endpoint | 70,799 |
| Incompatible publication years | 25,732 |
| Incompatible dates within the same year | 1,169 |
| Retained for analysis | 2,828,542 |

The candidate file contains 3,891,858 graph records initially dated 2024–2026. It contains 3,867,840 after exclusions, including 2024 records with year-only dates. Ranked papers were screened against the exact reporting window using their available first-publication evidence. Linked versions share a ranking entry and retain their original paths. Of 17 flagged records, 13 required quarantine after date filtering. This was an analysis view of the existing snapshot.

## Scoring and validation

- **Exact-hop count** counts distinct records at shortest citation distance k.
- **Weighted credit** sums the weights of all shortest paths at distance k. At each step the weight is divided by the citing record’s reference count in the original subset plus 15. The added denominator limits leverage from sparsely retained references. Smoothing values of 0, 5, and 30 were also tested. This adaptation uses the random-walk idea behind CiteRank with a finite horizon and an exact-shortest-path constraint. [CiteRank](https://arxiv.org/abs/physics/0612122)
- **Branch-adjusted credit** takes the weighted credit and subtracts the contribution of the single strongest incoming citation branch. The remaining credit is calculated on the original shortest-path layer. Each branch is the final edge into the target. For every tier, the tenth ranked adjusted score exceeded the weighted-score upper bound for omitted candidates.

The retrospective test ranks papers dated 2025 using only edges among records dated through 2025 and measures retained direct citations from 2026 papers. Values are totals for each method’s top 20 and the number of those 20 with a 2026 citation. The November 2026 subset was selected using information available at that release, so the test has selection leakage and gives an internal comparison.

| Tier | Count | Weighted | Branch-adjusted |
|---:|---:|---:|---:|
| 1 | 1120 (20/20) | 1057 (20/20) | 1057 (20/20) |
| 2 | 682 (20/20) | 772 (18/20) | 762 (16/20) |
| 3 | 373 (20/20) | 312 (12/20) | 332 (12/20) |
| 4 | 210 (20/20) | 208 (19/20) | 348 (19/20) |
| 5 | 145 (19/20) | 286 (19/20) | 349 (20/20) |
| 6 | 135 (19/20) | 335 (20/20) | 332 (20/20) |

## Top tens

Weighted credit and branch-adjusted credit are comparable within a tier. A branch share of 100% means every counted shortest path uses one incoming citation edge.

### Tier 1

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 296 | 9.30497 | 9.25234 | 0.57% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 265 | 8.24887 | 8.21438 | 0.42% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5-VL Technical Report | 207 | 6.31527 | 6.28079 | 0.55% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 4 | Wan: Open and Advanced Large-Scale Video Generative Models | 168 | 5.10736 | 5.0689 | 0.75% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 5 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 166 | 5.25781 | 5.21019 | 0.91% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 6 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 159 | 4.76986 | 4.73538 | 0.72% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |
| 7 | Qwen2.5 Technical Report | 156 | 4.91755 | 4.88183 | 0.73% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 8 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 135 | 4.23421 | 4.18875 | 1.07% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 9 | DeepSeek-V3 Technical Report | 132 | 4.164 | 4.12233 | 1.00% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 10 | GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 126 | 3.78529 | 3.75196 | 0.88% | 277113335 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14734) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 296 | 9.30497 | 9.25234 | 0.57% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 265 | 8.24887 | 8.21438 | 0.42% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5-VL Technical Report | 207 | 6.31527 | 6.28079 | 0.55% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 4 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 166 | 5.25781 | 5.21019 | 0.91% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 5 | Wan: Open and Advanced Large-Scale Video Generative Models | 168 | 5.10736 | 5.0689 | 0.75% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 6 | Qwen2.5 Technical Report | 156 | 4.91755 | 4.88183 | 0.73% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 7 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 159 | 4.76986 | 4.73538 | 0.72% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |
| 8 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 135 | 4.23421 | 4.18875 | 1.07% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 9 | DeepSeek-V3 Technical Report | 132 | 4.164 | 4.12233 | 1.00% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 10 | GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 126 | 3.78529 | 3.75196 | 0.88% | 277113335 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14734) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 296 | 9.30497 | 9.25234 | 0.57% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 265 | 8.24887 | 8.21438 | 0.42% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5-VL Technical Report | 207 | 6.31527 | 6.28079 | 0.55% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 4 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 166 | 5.25781 | 5.21019 | 0.91% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 5 | Wan: Open and Advanced Large-Scale Video Generative Models | 168 | 5.10736 | 5.0689 | 0.75% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 6 | Qwen2.5 Technical Report | 156 | 4.91755 | 4.88183 | 0.73% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 7 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 159 | 4.76986 | 4.73538 | 0.72% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |
| 8 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 135 | 4.23421 | 4.18875 | 1.07% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 9 | DeepSeek-V3 Technical Report | 132 | 4.164 | 4.12233 | 1.00% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 10 | GR00T N1: An Open Foundation Model for Generalist Humanoid Robots | 126 | 3.78529 | 3.75196 | 0.88% | 277113335 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14734) |


### Tier 2

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 3,938 | 6.84595 | 6.77763 | 1.00% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 3,163 | 5.70188 | 5.64972 | 0.91% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5 Technical Report | 2,592 | 4.11241 | 3.86453 | 6.03% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 4 | Qwen2.5-VL Technical Report | 2,480 | 4.4406 | 4.40331 | 0.84% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 5 | DeepSeek-V3 Technical Report | 2,111 | 3.35432 | 3.1126 | 7.21% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 6 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 1,939 | 3.63016 | 3.58395 | 1.27% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 7 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 1,733 | 2.89629 | 2.83762 | 2.03% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 8 | OpenAI o1 System Card | 1,590 | 2.52773 | 2.47012 | 2.28% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 9 | Wan: Open and Advanced Large-Scale Video Generative Models | 1,546 | 3.32243 | 3.28745 | 1.05% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 10 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 1,406 | 3.08918 | 3.05996 | 0.95% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 3,938 | 6.84595 | 6.77763 | 1.00% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 3,163 | 5.70188 | 5.64972 | 0.91% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5-VL Technical Report | 2,480 | 4.4406 | 4.40331 | 0.84% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 4 | Qwen2.5 Technical Report | 2,592 | 4.11241 | 3.86453 | 6.03% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 5 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 1,939 | 3.63016 | 3.58395 | 1.27% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 6 | DeepSeek-V3 Technical Report | 2,111 | 3.35432 | 3.1126 | 7.21% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 7 | Wan: Open and Advanced Large-Scale Video Generative Models | 1,546 | 3.32243 | 3.28745 | 1.05% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 8 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 1,406 | 3.08918 | 3.05996 | 0.95% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |
| 9 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 1,733 | 2.89629 | 2.83762 | 2.03% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 10 | OpenAI o1 System Card | 1,590 | 2.52773 | 2.47012 | 2.28% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 3,938 | 6.84595 | 6.77763 | 1.00% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen3 Technical Report | 3,163 | 5.70188 | 5.64972 | 0.91% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 3 | Qwen2.5-VL Technical Report | 2,480 | 4.4406 | 4.40331 | 0.84% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 4 | Qwen2.5 Technical Report | 2,592 | 4.11241 | 3.86453 | 6.03% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 5 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 1,939 | 3.63016 | 3.58395 | 1.27% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 6 | Wan: Open and Advanced Large-Scale Video Generative Models | 1,546 | 3.32243 | 3.28745 | 1.05% | 277321639 | [Publication 2025-03-26](https://arxiv.org/abs/2503.20314) |
| 7 | DeepSeek-V3 Technical Report | 2,111 | 3.35432 | 3.1126 | 7.21% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 8 | π0.5: a Vision-Language-Action Model with Open-World Generalization | 1,406 | 3.08918 | 3.05996 | 0.95% | 277993634 | [Publication 2025-04-22](https://arxiv.org/abs/2504.16054) |
| 9 | Gemini 2.5: Pushing the Frontier with Advanced Reasoning, Multimodality, Long Context, and Next Generation Agentic Capabilities | 1,733 | 2.89629 | 2.83762 | 2.03% | 280151524 | [Publication 2025-07-07](https://arxiv.org/abs/2507.06261) |
| 10 | OpenAI o1 System Card | 1,590 | 2.52773 | 2.47012 | 2.28% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |


### Tier 3

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 9,859 | 0.902913 | 0.858697 | 4.90% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 9,167 | 0.775223 | 0.620566 | 19.95% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | DeepSeek-V3 Technical Report | 7,410 | 0.60013 | 0.445192 | 25.82% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 4 | OpenAI o1 System Card | 6,543 | 0.49196 | 0.451034 | 8.32% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 5 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 5,365 | 0.456243 | 0.366194 | 19.74% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 6 | Qwen2.5-VL Technical Report | 4,519 | 0.405886 | 0.386668 | 4.73% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 7 | Qwen3 Technical Report | 4,431 | 0.33328 | 0.307666 | 7.69% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 8 | WritingBench: A Comprehensive Benchmark for Generative Writing | 4,074 | 0.224372 | 0.0504431 | 77.52% | 276885385 | [Publication 2025-03-07](https://arxiv.org/abs/2503.05244) |
| 9 | s1: Simple test-time scaling | 3,923 | 0.26599 | 0.249311 | 6.27% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 10 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 3,825 | 0.347383 | 0.323798 | 6.79% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 9,859 | 0.902913 | 0.858697 | 4.90% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 9,167 | 0.775223 | 0.620566 | 19.95% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | DeepSeek-V3 Technical Report | 7,410 | 0.60013 | 0.445192 | 25.82% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 4 | OpenAI o1 System Card | 6,543 | 0.49196 | 0.451034 | 8.32% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 5 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 5,365 | 0.456243 | 0.366194 | 19.74% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 6 | Qwen2.5-VL Technical Report | 4,519 | 0.405886 | 0.386668 | 4.73% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 7 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 3,825 | 0.347383 | 0.323798 | 6.79% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 8 | Qwen3 Technical Report | 4,431 | 0.33328 | 0.307666 | 7.69% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 9 | s1: Simple test-time scaling | 3,923 | 0.26599 | 0.249311 | 6.27% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 10 | Process Reinforcement through Implicit Rewards | 2,836 | 0.229908 | 0.187185 | 18.58% | 276107672 | [Publication 2025-02-03](https://arxiv.org/abs/2502.01456) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 9,859 | 0.902913 | 0.858697 | 4.90% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 9,167 | 0.775223 | 0.620566 | 19.95% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | OpenAI o1 System Card | 6,543 | 0.49196 | 0.451034 | 8.32% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 4 | DeepSeek-V3 Technical Report | 7,410 | 0.60013 | 0.445192 | 25.82% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 5 | Qwen2.5-VL Technical Report | 4,519 | 0.405886 | 0.386668 | 4.73% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 6 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 5,365 | 0.456243 | 0.366194 | 19.74% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 7 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 3,825 | 0.347383 | 0.323798 | 6.79% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |
| 8 | Qwen3 Technical Report | 4,431 | 0.33328 | 0.307666 | 7.69% | 278602855 | [Publication 2025-05-14](https://arxiv.org/abs/2505.09388) |
| 9 | s1: Simple test-time scaling | 3,923 | 0.26599 | 0.249311 | 6.27% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 10 | Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning | 2,785 | 0.224682 | 0.211941 | 5.67% | 276937772 | [Publication 2025-03-12](https://arxiv.org/abs/2503.09516) |


### Tier 4

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 7,694 | 0.03002 | 0.0283372 | 5.61% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 7,401 | 0.0299673 | 0.0249355 | 16.79% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | s1: Simple test-time scaling | 7,378 | 0.0225825 | 0.0186485 | 17.42% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 4 | OpenAI o1 System Card | 7,081 | 0.0257868 | 0.0237509 | 7.90% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 5 | DeepSeek-V3 Technical Report | 6,695 | 0.0249113 | 0.0193166 | 22.46% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 6 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 6,394 | 0.025646 | 0.0204345 | 20.32% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 7 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 5,949 | 0.0199523 | 0.0164878 | 17.36% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 8 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,712 | 0.0187505 | 0.0146136 | 22.06% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 9 | Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset | 5,427 | 0.0153238 | 0.000126285 | 99.18% | 274446256 | [Publication 2024-12-03](https://arxiv.org/abs/2412.02595) |
| 10 | Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | 5,076 | 0.0159766 | 0.0091728 | 42.59% | 275757345 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11651) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 7,694 | 0.03002 | 0.0283372 | 5.61% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 7,401 | 0.0299673 | 0.0249355 | 16.79% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | OpenAI o1 System Card | 7,081 | 0.0257868 | 0.0237509 | 7.90% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 4 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 6,394 | 0.025646 | 0.0204345 | 20.32% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 5 | DeepSeek-V3 Technical Report | 6,695 | 0.0249113 | 0.0193166 | 22.46% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 6 | s1: Simple test-time scaling | 7,378 | 0.0225825 | 0.0186485 | 17.42% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 7 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 5,949 | 0.0199523 | 0.0164878 | 17.36% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 8 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,712 | 0.0187505 | 0.0146136 | 22.06% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 9 | An Empirical Study on Eliciting and Improving R1-like Reasoning Models | 4,861 | 0.0181092 | 0.00856815 | 52.69% | 276813011 | [Publication 2025-03-06](https://arxiv.org/abs/2503.04548) |
| 10 | Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | 5,076 | 0.0159766 | 0.0091728 | 42.59% | 275757345 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11651) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 7,694 | 0.03002 | 0.0283372 | 5.61% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 2 | Qwen2.5 Technical Report | 7,401 | 0.0299673 | 0.0249355 | 16.79% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |
| 3 | OpenAI o1 System Card | 7,081 | 0.0257868 | 0.0237509 | 7.90% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 4 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 6,394 | 0.025646 | 0.0204345 | 20.32% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 5 | DeepSeek-V3 Technical Report | 6,695 | 0.0249113 | 0.0193166 | 22.46% | 275118643 | [Publication 2024-12-27](https://arxiv.org/abs/2412.19437) |
| 6 | s1: Simple test-time scaling | 7,378 | 0.0225825 | 0.0186485 | 17.42% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 7 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 5,949 | 0.0199523 | 0.0164878 | 17.36% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 8 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,712 | 0.0187505 | 0.0146136 | 22.06% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 9 | Qwen2.5-VL Technical Report | 4,307 | 0.0134647 | 0.0120312 | 10.65% | 276449796 | [Publication 2025-02-19](https://arxiv.org/abs/2502.13923) |
| 10 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale | 4,070 | 0.0128683 | 0.011909 | 7.45% | 277104124 | [Publication 2025-03-18](https://arxiv.org/abs/2503.14476) |


### Tier 5

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training | 6,980 | 0.000667279 | 9.95862e-05 | 85.08% | 275757809 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11425) |
| 2 | Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset | 6,413 | 0.000855852 | 4.04716e-06 | 99.53% | 274446256 | [Publication 2024-12-03](https://arxiv.org/abs/2412.02595) |
| 3 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 6,126 | 0.000732263 | 0.000594356 | 18.83% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 4 | Training Large Language Models to Reason in a Continuous Latent Space | 6,070 | 0.000723989 | 0.000288595 | 60.14% | 274610816 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06769) |
| 5 | ProcessBench: Identifying Process Errors in Mathematical Reasoning | 6,050 | 0.000555466 | 0.000326506 | 41.22% | 274598010 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06559) |
| 6 | Towards System 2 Reasoning in LLMs: Learning How to Think With Meta Chain-of-Thought | 5,869 | 0.000483437 | 0.000242464 | 49.85% | 275357763 | [Publication 2025-01-08](https://arxiv.org/abs/2501.04682) |
| 7 | Token-Budget-Aware LLM Reasoning | 5,829 | 0.00061003 | 0.000130838 | 78.55% | 274992044 | [Publication 2024-12-24](https://arxiv.org/abs/2412.18547) |
| 8 | s1: Simple test-time scaling | 5,680 | 0.000642883 | 0.000514258 | 20.01% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 9 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,669 | 0.000683835 | 0.000510097 | 25.41% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 10 | LIMO: Less is More for Reasoning | 5,084 | 0.000557204 | 0.000441533 | 20.76% | 276116748 | [Publication 2025-02-05](https://arxiv.org/abs/2502.03387) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset | 6,413 | 0.000855852 | 4.04716e-06 | 99.53% | 274446256 | [Publication 2024-12-03](https://arxiv.org/abs/2412.02595) |
| 2 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 6,126 | 0.000732263 | 0.000594356 | 18.83% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 3 | Training Large Language Models to Reason in a Continuous Latent Space | 6,070 | 0.000723989 | 0.000288595 | 60.14% | 274610816 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06769) |
| 4 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,669 | 0.000683835 | 0.000510097 | 25.41% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 5 | Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training | 6,980 | 0.000667279 | 9.95862e-05 | 85.08% | 275757809 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11425) |
| 6 | Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | 4,928 | 0.000654509 | 0.000419479 | 35.91% | 275757345 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11651) |
| 7 | s1: Simple test-time scaling | 5,680 | 0.000642883 | 0.000514258 | 20.01% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 8 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 4,448 | 0.000613989 | 0.000465314 | 24.21% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 9 | Token-Budget-Aware LLM Reasoning | 5,829 | 0.00061003 | 0.000130838 | 78.55% | 274992044 | [Publication 2024-12-24](https://arxiv.org/abs/2412.18547) |
| 10 | Training Language Models to Reason Efficiently | 5,022 | 0.000602356 | 9.83807e-05 | 83.67% | 276235717 | [Publication 2025-02-06](https://arxiv.org/abs/2502.04463) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 6,126 | 0.000732263 | 0.000594356 | 18.83% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 2 | s1: Simple test-time scaling | 5,680 | 0.000642883 | 0.000514258 | 20.01% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |
| 3 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 5,669 | 0.000683835 | 0.000510097 | 25.41% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 4 | Kimi k1.5: Scaling Reinforcement Learning with LLMs | 4,448 | 0.000613989 | 0.000465314 | 24.21% | 275789974 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12599) |
| 5 | LIMO: Less is More for Reasoning | 5,084 | 0.000557204 | 0.000441533 | 20.76% | 276116748 | [Publication 2025-02-05](https://arxiv.org/abs/2502.03387) |
| 6 | OpenAI o1 System Card | 4,198 | 0.000469164 | 0.000430152 | 8.32% | 272648256 | [Publication 2024-12-21](https://arxiv.org/abs/2412.16720) |
| 7 | Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | 4,928 | 0.000654509 | 0.000419479 | 35.91% | 275757345 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11651) |
| 8 | DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning | 3,493 | 0.000378676 | 0.000351435 | 7.19% | 275789950 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12948) |
| 9 | Process Reinforcement through Implicit Rewards | 4,382 | 0.000451317 | 0.000334492 | 25.89% | 276107672 | [Publication 2025-02-03](https://arxiv.org/abs/2502.01456) |
| 10 | Qwen2.5 Technical Report | 3,020 | 0.000400753 | 0.000332937 | 16.92% | 274859421 | [Publication 2024-12-19](https://arxiv.org/abs/2412.15115) |


### Tier 6

**Exact-hop count**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Yi-Lightning Technical Report | 6,050 | 1.85155e-05 | 0 | 100.00% | 274436664 | [Publication 2024-12-02](https://arxiv.org/abs/2412.01253) |
| 2 | ProcessBench: Identifying Process Errors in Mathematical Reasoning | 5,902 | 1.83529e-05 | 6.84616e-06 | 62.70% | 274598010 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06559) |
| 3 | Token-Budget-Aware LLM Reasoning | 5,496 | 1.90362e-05 | 3.57646e-06 | 81.21% | 274992044 | [Publication 2024-12-24](https://arxiv.org/abs/2412.18547) |
| 4 | Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training | 4,978 | 1.58622e-05 | 1.2621e-06 | 92.04% | 275757809 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11425) |
| 5 | Are DeepSeek R1 And Other Reasoning Models More Faithful? | 4,806 | 1.84265e-05 | 1.25942e-06 | 93.17% | 275515390 | [Publication 2025-01-14](https://arxiv.org/abs/2501.08156) |
| 6 | C3oT: Generating Shorter Chain-of-Thought without Compromising Effectiveness | 4,765 | 1.705e-05 | 9.87846e-06 | 42.06% | 274776959 | [Publication 2024-12-16](https://arxiv.org/abs/2412.11664) |
| 7 | Mulberry: Empowering MLLM with o1-like Reasoning and Reflection via Collective Monte Carlo Tree Search | 4,614 | 1.47189e-05 | 7.06817e-06 | 51.98% | 274992111 | [Publication 2024-12-24](https://arxiv.org/abs/2412.18319) |
| 8 | O1-Pruner: Length-Harmonizing Fine-Tuning for O1-Like Reasoning Pruning | 4,556 | 1.34583e-05 | 8.3534e-06 | 37.93% | 275790112 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12570) |
| 9 | LlamaV-o1: Rethinking Step-by-step Visual Reasoning in LLMs | 4,503 | 1.21308e-05 | 8.3417e-06 | 31.24% | 275458766 | [Publication 2025-01-10](https://arxiv.org/abs/2501.06186) |
| 10 | Towards System 2 Reasoning in LLMs: Learning How to Think With Meta Chain-of-Thought | 4,449 | 1.25787e-05 | 5.84739e-06 | 53.51% | 275357763 | [Publication 2025-01-08](https://arxiv.org/abs/2501.04682) |

**Weighted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset | 4,414 | 2.03722e-05 | 4.93977e-09 | 99.98% | 274446256 | [Publication 2024-12-03](https://arxiv.org/abs/2412.02595) |
| 2 | Token-Budget-Aware LLM Reasoning | 5,496 | 1.90362e-05 | 3.57646e-06 | 81.21% | 274992044 | [Publication 2024-12-24](https://arxiv.org/abs/2412.18547) |
| 3 | Yi-Lightning Technical Report | 6,050 | 1.85155e-05 | 0 | 100.00% | 274436664 | [Publication 2024-12-02](https://arxiv.org/abs/2412.01253) |
| 4 | Are DeepSeek R1 And Other Reasoning Models More Faithful? | 4,806 | 1.84265e-05 | 1.25942e-06 | 93.17% | 275515390 | [Publication 2025-01-14](https://arxiv.org/abs/2501.08156) |
| 5 | ProcessBench: Identifying Process Errors in Mathematical Reasoning | 5,902 | 1.83529e-05 | 6.84616e-06 | 62.70% | 274598010 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06559) |
| 6 | Training Large Language Models to Reason in a Continuous Latent Space | 4,198 | 1.71331e-05 | 5.62128e-06 | 67.19% | 274610816 | [Publication 2024-12-09](https://arxiv.org/abs/2412.06769) |
| 7 | C3oT: Generating Shorter Chain-of-Thought without Compromising Effectiveness | 4,765 | 1.705e-05 | 9.87846e-06 | 42.06% | 274776959 | [Publication 2024-12-16](https://arxiv.org/abs/2412.11664) |
| 8 | Training Language Models to Reason Efficiently | 4,150 | 1.62398e-05 | 2.18062e-06 | 86.57% | 276235717 | [Publication 2025-02-06](https://arxiv.org/abs/2502.04463) |
| 9 | Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training | 4,978 | 1.58622e-05 | 1.2621e-06 | 92.04% | 275757809 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11425) |
| 10 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 3,756 | 1.55116e-05 | 1.2355e-05 | 20.35% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |

**Branch-adjusted credit**

| Rank | Paper | Count | Weighted | After strongest branch | Largest branch share | CorpusID | Source |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Imitate, Explore, and Self-Improve: A Reproduction Report on Slow-thinking Reasoning Systems | 3,756 | 1.55116e-05 | 1.2355e-05 | 20.35% | 274656265 | [Publication 2024-12-12](https://arxiv.org/abs/2412.09413) |
| 2 | Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs | 3,820 | 1.54798e-05 | 1.10414e-05 | 28.67% | 275133600 | [Publication 2024-12-30](https://arxiv.org/abs/2412.21187) |
| 3 | C3oT: Generating Shorter Chain-of-Thought without Compromising Effectiveness | 4,765 | 1.705e-05 | 9.87846e-06 | 42.06% | 274776959 | [Publication 2024-12-16](https://arxiv.org/abs/2412.11664) |
| 4 | LIMO: Less is More for Reasoning | 3,887 | 1.28128e-05 | 9.3673e-06 | 26.89% | 276116748 | [Publication 2025-02-05](https://arxiv.org/abs/2502.03387) |
| 5 | O1-Pruner: Length-Harmonizing Fine-Tuning for O1-Like Reasoning Pruning | 4,556 | 1.34583e-05 | 8.3534e-06 | 37.93% | 275790112 | [Publication 2025-01-22](https://arxiv.org/abs/2501.12570) |
| 6 | LlamaV-o1: Rethinking Step-by-step Visual Reasoning in LLMs | 4,503 | 1.21308e-05 | 8.3417e-06 | 31.24% | 275458766 | [Publication 2025-01-10](https://arxiv.org/abs/2501.06186) |
| 7 | Process Reinforcement through Implicit Rewards | 3,273 | 1.07654e-05 | 7.63329e-06 | 29.09% | 276107672 | [Publication 2025-02-03](https://arxiv.org/abs/2502.01456) |
| 8 | Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling | 3,220 | 1.24108e-05 | 7.22635e-06 | 41.77% | 275757345 | [Publication 2025-01-20](https://arxiv.org/abs/2501.11651) |
| 9 | Demystifying Long Chain-of-Thought Reasoning in LLMs | 3,372 | 1.0132e-05 | 7.13387e-06 | 29.59% | 276116814 | [Publication 2025-02-05](https://arxiv.org/abs/2502.03373) |
| 10 | s1: Simple test-time scaling | 2,377 | 8.28686e-06 | 7.07517e-06 | 14.62% | 276079693 | [Publication 2025-01-31](https://arxiv.org/abs/2501.19393) |

## Records flagged by the path audit

| CorpusID | Record |
|---:|---|
| 5403368 | Journal of Applied (journal fragment) |
| 17003417 | Theory and Methodology (journal fragment) |
| 30870163 | The Epidemiology of Heart Failure (merged across decades) |
| 55557682 | Articles (generic title fragment) |
| 167757515 | Towards a Circular Economy (earlier original) |
| 261132279 | Healthy aging in humanitarian crises (predominantly prepublication and unrelated citation edges) |
| 261792875 | Data-Driven Artificial Intelligence in Education (earlier original) |
| 266362535 | A Survey of Reasoning with Foundation Models (earlier original) |
| 269989951 | Journal of Environmental Management (journal title) |
| 270359158 | Computers and Structures (journal title) |
| 271746294 | To the Cutoff and Beyond? (earlier original) |
| 276310414 | Evolutionary Cell Biology (review conflated with earlier book) |
| 278827004 | A Primer (predominantly prepublication and unrelated citation edges) |
| 280273363 | Overcoming catastrophic forgetting (old work reposted) |
| 282216119 | Reason and Emotion in Psychotherapy (paper conflated with historical book) |
| 282424143 | Christopher (title fragment with unrelated incoming citations) |
| 287833822 | Azelnidipine (predominantly prepublication and unrelated citation edges) |
