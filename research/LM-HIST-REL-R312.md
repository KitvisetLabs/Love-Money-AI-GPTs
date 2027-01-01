# LM CORE R312 — Paired spread difference, common extreme cancels

Research-owner: Kanutsanan Pongpanna · 2027-01-01 ICT.

[R311](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/5b3dfac34fa3f1db0299d3a608ced526085ebcfb/research/LM-HIST-REL-R311.md) · DLA FY2568 [p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), visual source verified R224. Both scopes share the same hypothetical underlying five SAO values. Own revenue share: common low row111 cancels; new high row24 minus old high row110. Allocated share: common high row113 cancels; old low row114 minus new low row24. Subsidy extremes are identical in both scopes so their spread difference is exactly zero. Each component separately, not simultaneous extrema.

| Component | exact min (share units) | exact max | difference pp |
|---|---|---|---:|
| Own | 292886/5377113 | 7956584/145159857 | 5.446901–5.481256 |
| Allocated | 2196752/132994527 | 2260592/132988695 | 1.651761–1.699838 |
| Subsidy | 0/1 | 0/1 | 0.000000–0.000000 |

These paired bounds avoid treating the shared rows as independent. Conditional report-rounding arithmetic only; not actual unrounded cash, receipts, funding, authority or a causal effect. [Machine packet](datasets/LM-HIST-REL-R312.json) · `python research/verify_lm_hist_rel_r312.py`.
