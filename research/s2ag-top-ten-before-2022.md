# S2AG top ten before 2022

The cutoff is January 1, 2022. All of 2021 is in scope. Records dated 2022 onward and records whose publication year is missing are excluded from both the ranking and citation paths.

The historical view contains 18,037,353 records and 41,909,368 edges from the November 17, 2026 S2AG release. Year and available arXiv dates determine whether directed citation edges are chronologically compatible. Field and year are the snapshot cohort labels.

The method preserves the previous exact-distance, branch-adjusted citation score. The top entries are leaders in all of their supported field-year cohorts. To screen cohorts and order their leaders at historical scale, I used walk-based upper bounds. Each cohort needed at least 200 records with a positive bound. Ties across leading papers use their exact score divided by the 95th percentile of the cohort’s upper bounds. A multi-field paper uses the lowest such ratio. [Earlier scoring method](s2ag-cleaned-tier-rankings.md)

The upper-bound ratio is a conservative comparison between cohort leaders. The score and paper count in the table are calculated from exact shortest paths through the historical graph. The count measures distinct papers at that distance. The score removes the strongest final citation branch.

The publication review excluded ambiguous finalist records from the tables. One record titled Wikipedia resolved to a specific media-studies paper, while the citation sample included unrelated uses of the encyclopedia. It was excluded from the rankings.

## Edge accounting

| Screen | Edges |
|---|---:|
| Original subset | 59,459,123 |
| Missing year or outside historical years at one or both endpoints | 16,828,019 |
| Known date or quarantine exclusions | 403 |
| Incompatible years | 720,691 |
| Incompatible dates within the same year | 642 |
| Retained | 41,909,368 |

## Tier 1

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Protein measurement with the Folin phenol reagent. | Chemistry, 1951 | 3,574 | 122.401 | 127.69 | 677129 | [Publication 1951-11-01](https://doi.org/10.1016/s0021-9258(19)52451-6) |
| 2 | Deep Residual Learning for Image Recognition | Computer Science, 2015 | 3,882 | 127.157 | 127.30 | 206594692 | [Publication 2015-12-10](https://arxiv.org/abs/1512.03385) |
| 3 | Adam: A Method for Stochastic Optimization | Computer Science, 2014 | 3,398 | 112.007 | 109.44 | 6628106 | [Publication 2014-12-22](https://arxiv.org/abs/1412.6980) |
| 4 | ImageNet classification with deep convolutional neural networks | Computer Science, 2012 | 3,363 | 110.58 | 99.99 | 195908774 | [Publication 2012](https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) |
| 5 | Cleavage of Structural Proteins during the Assembly of the Head of Bacteriophage T4 | Biology, 1970 | 3,022 | 101.065 | 84.27 | 3105149 | [Publication 1970-08-15](https://doi.org/10.1038/227680A0) |
| 6 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Computer Science, 2019 | 1,417 | 46.1168 | 80.61 | 52967399 | [Publication 2018](https://arxiv.org/abs/1810.04805) |
| 7 | Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement | Medicine, 2009 | 2,642 | 85.7591 | 66.01 | 1344981 | [Publication 2009-07-01](https://doi.org/10.1371/journal.pmed.1000097) |
| 8 | A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. | Biology, 1976 | 2,292 | 76.4532 | 58.52 | 4359292 | [Publication 1976-05-07](https://doi.org/10.1016/0003-2697(76)90527-3) |
| 9 | Attention is All you Need | Computer Science, 2017 | 1,583 | 51.7374 | 57.31 | 13756489 | [Publication 2017-06-12](https://arxiv.org/abs/1706.03762) |
| 10 | Cutoff criteria for fit indexes in covariance structure analysis : Conventional criteria versus new alternatives | Mathematics, 1999 | 2,301 | 73.9715 | 48.38 | 123504887 | [Publication 1999](https://doi.org/10.1080/10705519909540118) |

## Tier 2

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Protein measurement with the Folin phenol reagent. | Chemistry, 1951 | 57,475 | 95.0176 | 189.51 | 677129 | [Publication 1951-11-01](https://doi.org/10.1016/s0021-9258(19)52451-6) |
| 2 | ImageNet classification with deep convolutional neural networks | Computer Science, 2012 | 33,725 | 71.4743 | 188.89 | 195908774 | [Publication 2012](https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) |
| 3 | Deep Residual Learning for Image Recognition | Computer Science, 2015 | 24,739 | 50.3157 | 163.35 | 206594692 | [Publication 2015-12-10](https://arxiv.org/abs/1512.03385) |
| 4 | Cleavage of Structural Proteins during the Assembly of the Head of Bacteriophage T4 | Biology, 1970 | 54,648 | 92.0594 | 156.45 | 3105149 | [Publication 1970-08-15](https://doi.org/10.1038/227680A0) |
| 5 | Adam: A Method for Stochastic Optimization | Computer Science, 2014 | 24,597 | 46.6776 | 143.97 | 6628106 | [Publication 2014-12-22](https://arxiv.org/abs/1412.6980) |
| 6 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Computer Science, 2019 | 4,370 | 9.13607 | 130.41 | 52967399 | [Publication 2018](https://arxiv.org/abs/1810.04805) |
| 7 | A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. | Medicine, 1976 | 38,345 | 61.0492 | 93.16 | 4359292 | [Publication 1976-05-07](https://doi.org/10.1016/0003-2697(76)90527-3) |
| 8 | [Asymptomatic infection of COVID-19 and its challenge to epidemic prevention and control]. | Medicine, 2020 | 11,421 | 25.9604 | 88.22 | 210886197 | [Publication 2020-12-10](https://doi.org/10.3760/cma.j.cn112338-20200427-00659) |
| 9 | DNA sequencing with chain-terminating inhibitors. | Biology, 1977 | 30,593 | 48.1918 | 66.33 | 26460032 | [Publication 1977-12-01](https://doi.org/10.1073/pnas.74.12.5463) |
| 10 | Rich Feature Hierarchies for Accurate Object Detection and Semantic Segmentation | Computer Science, 2013 | 11,847 | 20.6141 | 62.48 | 215827080 | [Publication 2013-11-11](https://arxiv.org/abs/1311.2524) |

## Tier 3

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Origin and evolution of pathogenic coronaviruses | Medicine, 2018 | 18,778 | 1.57229 | 265.40 | 54462931 | [Publication 2018-12-10](https://doi.org/10.1038/s41579-018-0118-9) |
| 2 | ImageNet classification with deep convolutional neural networks | Computer Science, 2012 | 63,590 | 9.84134 | 152.80 | 195908774 | [Publication 2012](https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) |
| 3 | Protein measurement with the Folin phenol reagent. | Medicine, 1951 | 378,843 | 27.7269 | 142.78 | 677129 | [Publication 1951-11-01](https://doi.org/10.1016/s0021-9258(19)52451-6) |
| 4 | Cleavage of Structural Proteins during the Assembly of the Head of Bacteriophage T4 | Biology, 1970 | 362,408 | 31.0559 | 123.96 | 3105149 | [Publication 1970-08-15](https://doi.org/10.1038/227680A0) |
| 5 | Very Deep Convolutional Networks for Large-Scale Image Recognition | Computer Science, 2014 | 44,438 | 5.59133 | 103.23 | 14124313 | [Publication 2014-09-04](https://arxiv.org/abs/1409.1556) |
| 6 | Discovery of a rich gene pool of bat SARS-related coronaviruses provides new insights into the origin of SARS coronavirus | Medicine, 2017 | 15,288 | 1.08554 | 99.35 | 4878146 | [Publication 2017-11-01](https://doi.org/10.1371/journal.ppat.1006698) |
| 7 | Rich Feature Hierarchies for Accurate Object Detection and Semantic Segmentation | Computer Science, 2013 | 42,778 | 4.94599 | 92.83 | 215827080 | [Publication 2013-11-11](https://arxiv.org/abs/1311.2524) |
| 8 | A Randomized, Controlled Trial of Ebola Virus Disease Therapeutics | Medicine, 2019 | 7,639 | 0.297173 | 90.99 | 208335835 | [Publication 2019-11-27](https://doi.org/10.1056/NEJMoa1910993) |
| 9 | SARS and MERS: recent insights into emerging coronaviruses | Medicine, 2016 | 19,847 | 1.71618 | 85.48 | 5819785 | [Publication 2016-06-27](https://doi.org/10.1038/nrmicro.2016.81) |
| 10 | Deep Residual Learning for Image Recognition | Computer Science, 2015 | 37,363 | 4.36517 | 84.17 | 206594692 | [Publication 2015-12-10](https://arxiv.org/abs/1512.03385) |

## Tier 4

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Origin and evolution of pathogenic coronaviruses | Medicine, 2018 | 24,511 | 0.169533 | 411.91 | 54462931 | [Publication 2018-12-10](https://doi.org/10.1038/s41579-018-0118-9) |
| 2 | Discovery of a rich gene pool of bat SARS-related coronaviruses provides new insights into the origin of SARS coronavirus | Medicine, 2017 | 26,397 | 0.146411 | 177.47 | 4878146 | [Publication 2017-11-01](https://doi.org/10.1371/journal.ppat.1006698) |
| 3 | SARS and MERS: recent insights into emerging coronaviruses | Medicine, 2016 | 25,390 | 0.175558 | 93.35 | 5819785 | [Publication 2016-06-27](https://doi.org/10.1038/nrmicro.2016.81) |
| 4 | Protein measurement with the Folin phenol reagent. | Medicine, 1951 | 1,260,482 | 6.0677 | 83.25 | 677129 | [Publication 1951-11-01](https://doi.org/10.1016/s0021-9258(19)52451-6) |
| 5 | Cleavage of Structural Proteins during the Assembly of the Head of Bacteriophage T4 | Biology, 1970 | 1,072,197 | 6.57665 | 67.58 | 3105149 | [Publication 1970-08-15](https://doi.org/10.1038/227680A0) |
| 6 | Improving neural networks by preventing co-adaptation of feature detectors | Computer Science, 2012 | 63,793 | 0.488209 | 54.86 | 14832074 | [Publication 2012-07](https://arxiv.org/abs/1207.0580) |
| 7 | OverFeat: Integrated Recognition, Localization and Detection using Convolutional Networks | Computer Science, 2013 | 47,762 | 0.353194 | 48.64 | 4071727 | [Publication 2013-12](https://arxiv.org/abs/1312.6229) |
| 8 | MERS, SARS, and Ebola: The Role of Super-Spreaders in Infectious Disease | Medicine, 2015 | 28,783 | 0.132069 | 44.65 | 39395751 | [Publication 2015](https://doi.org/10.1016/j.chom.2015.09.013) |
| 9 | DNA sequencing with chain-terminating inhibitors. | Biology, 1977 | 961,690 | 5.39567 | 42.74 | 26460032 | [Publication 1977-12-01](https://doi.org/10.1073/pnas.74.12.5463) |
| 10 | From SARS to MERS, Thrusting Coronaviruses into the Spotlight | Biology, 2019 | 26,184 | 0.0523894 | 41.35 | 58618437 | [Publication 2019](https://doi.org/10.3390/v11010059) |

## Tier 5

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Middle East respiratory syndrome coronavirus: risk factors and determinants of primary, household, and nosocomial transmission | Medicine, 2018 | 22,706 | 0.00608705 | 191.03 | 5049950 | [Publication 2018](https://doi.org/10.1016/s1473-3099(18)30127-0) |
| 2 | Discovery of a rich gene pool of bat SARS-related coronaviruses provides new insights into the origin of SARS coronavirus | Medicine, 2017 | 11,476 | 0.00380124 | 65.42 | 4878146 | [Publication 2017-11-01](https://doi.org/10.1371/journal.ppat.1006698) |
| 3 | SARS-like WIV1-CoV poised for human emergence | Medicine, 2016 | 18,453 | 0.00540698 | 36.42 | 3976163 | [Publication 2016](https://doi.org/10.1073/pnas.1517719113) |
| 4 | 2014 MERS-CoV Outbreak in Jeddah — A Link to Health Care Facilities | Medicine, 2015 | 25,790 | 0.008911 | 33.36 | 205097073 | [Publication 2015](https://doi.org/10.1056/nejmoa1408636) |
| 5 | Protein measurement with the Folin phenol reagent. | Medicine, 1951 | 1,824,022 | 0.588057 | 22.34 | 677129 | [Publication 1951-11-01](https://doi.org/10.1016/s0021-9258(19)52451-6) |
| 6 | Family cluster of Middle East respiratory syndrome coronavirus infections. | Medicine, 2013 | 22,839 | 0.0127713 | 17.14 | 45633763 | [Publication 2013](https://doi.org/10.1056/nejmoa1303729) |
| 7 | Reversion of advanced Ebola virus disease in nonhuman primates with ZMapp™ | Medicine, 2014 | 27,689 | 0.00799519 | 15.27 | 4450070 | [Publication 2014](https://doi.org/10.1038/nature13777) |
| 8 | Context-Dependent Pre-Trained Deep Neural Networks for Large-Vocabulary Speech Recognition | Computer Science, 2012 | 44,600 | 0.0145463 | 13.70 | 14862572 | [Publication 2012](https://doi.org/10.1109/tasl.2011.2134090) |
| 9 | Cleavage of Structural Proteins during the Assembly of the Head of Bacteriophage T4 | Biology, 1970 | 1,347,210 | 0.486035 | 13.64 | 3105149 | [Publication 1970-08-15](https://doi.org/10.1038/227680A0) |
| 10 | Statistical aspects of the analysis of data from retrospective studies of disease. | Medicine, 1959 | 1,636,447 | 0.304291 | 10.98 | 17698270 | [Publication 1959](https://doi.org/10.1093/jnci/22.4.719) |

## Tier 6

| Rank | Paper | Reference field and year | Exact-hop papers | Branch-adjusted score | × peer bound P95 | CorpusID | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Global, regional, and national comparative risk assessment of 84 behavioural, environmental and occupational, and metabolic risks or clusters of risks for 195 countries and territories, 1990–2017: a systematic analysis for the Global Burden of Disease Study 2017 | Medicine, 2018 | 26,229 | 0.000188322 | 56.41 | 261347154 | [Publication 2018](https://doi.org/10.1016/s0140-6736(18)32225-6) |
| 2 | Prevalence, awareness, treatment, and control of hypertension in China: data from 1·7 million adults in a population-based screening study (China PEACE Million Persons Project). | Medicine, 2017 | 25,877 | 0.00018508 | 39.83 | 41817005 | [Publication 2017](https://doi.org/10.1016/s0140-6736(17)32478-9) |
| 3 | Anticipating the international spread of Zika virus from Brazil | Biology, 2016 | 27,073 | 0.000219079 | 18.70 | 13779200 | [Publication 2016](https://doi.org/10.1016/s0140-6736(16)00080-5) |
| 4 | Molecular Evidence of Sexual Transmission of Ebola Virus | Medicine, 2015 | 21,464 | 0.000337652 | 15.87 | 205098987 | [Publication 2015](https://doi.org/10.1056/nejmoa1509773) |
| 5 | Protection against filovirus diseases by a novel broad-spectrum nucleoside analogue BCX4430 | Medicine, 2014 | 15,311 | 0.000259427 | 5.34 | 4459971 | [Publication 2014](https://doi.org/10.1038/nature13027) |
| 6 | Clinical promise of next-generation complement therapeutics | Medicine, 2019 | 11,897 | 8.80155e-05 | 5.34 | 198136367 | [Publication 2019](https://doi.org/10.1038/s41573-019-0031-6) |
| 7 | Seroepidemiology for MERS coronavirus using microneutralisation and pseudoparticle virus neutralisation assays reveal a high prevalence of antibody in dromedary camels in Egypt, June 2013. | Medicine, 2013 | 12,408 | 0.000316456 | 4.37 | 12530031 | [Publication 2013](https://doi.org/10.2807/1560-7917.es2013.18.36.20574) |
| 8 | A PHOTOMETRIC ADAPTATION OF THE SOMOGYI METHOD FOR THE DETERMINATION OF GLUCOSE | Chemistry, 1944 | 1,905,835 | 0.0137644 | 3.40 | 7485652 | [Publication 1944](https://doi.org/10.1016/s0021-9258(18)71980-7) |
| 9 | Human Coronavirus EMC Does Not Require the SARS-Coronavirus Receptor and Maintains Broad Replicative Capability in Mammalian Cell Lines | Medicine, 2012 | 21,853 | 0.000369912 | 3.19 | 16550902 | [Publication 2012](https://doi.org/10.1128/mbio.00515-12) |
| 10 | Visual tracking with online Multiple Instance Learning | Computer Science, 2009 | 62,394 | 0.00111521 | 2.91 | 6478676 | [Publication 2009](https://doi.org/10.1109/cvpr.2009.5206737) |
