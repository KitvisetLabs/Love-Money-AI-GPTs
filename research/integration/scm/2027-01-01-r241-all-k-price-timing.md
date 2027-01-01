# SCM R241 — Exact all-k fixed versus adaptive toy budget

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 2027-01-01 ICT.

[R240](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f707c63590ff996d8b0a0b37f1682cccc45bd60f/research/integration/scm/2027-01-01-r240-slope-and-timing.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) doctrinal reference only. At 90% coverage, independently allocable six D cases and two fictional joint price states (1,4),(4,1). For k=1..6 enumerate all subsets of size k. Fixed-before-price minimizes worst state; after-price decision minimizes state-specific subset cost and takes worst. No real cost or measurements.

| k | fixed worst | adaptive worst | strict gap |
|---:|---:|---:|---|
| 1 | 452/71 | 51/29 | true |
| 2 | 17761/2059 | 21370/5539 | true |
| 3 | 81926339/5565477 | 635279635/70432071 | true |
| 4 | 19849349794/1063006107 | 32791251899/2042530059 | true |
| 5 | 5510447882782/200908154223 | 9539347327345/390123241269 | true |
| 6 | 3106074492417313/73733292599841 | 3106074492417313/73733292599841 | false |

All k1–5 strict, k6 equal when all six are required. Exact synthetic timing only; no actual sensing, persons, communications, equipment or causal efficacy. [Machine packet](2027-01-01-r241-all-k-price-timing.json) · `python research/integration/scm/verify_r241_all_k_price_timing.py`.
