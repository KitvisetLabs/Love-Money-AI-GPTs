# LM CORE R318 — Displayed revenue distribution concentration

Research-owner: Kanutsanan Pongpanna · 2027-01-01 ICT.

[R317](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f707c63590ff996d8b0a0b37f1682cccc45bd60f/research/LM-HIST-REL-R317.md); DLA FY2568 [p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), prior source visual R224. For each component independently, H=Σ(a_i/Σa)² across reporting organizations. Normalize differing scope size with H*= (nH−1)/(n−1). Data are displayed rounded values, not unrounded receipts, households or market shares. A descriptive concentration of those report rows only; no inference of competition, inequality among citizens or causal effect.

| Component | five SAO H | six org H | five norm | six norm |
|---|---:|---:|---:|---:|
| Own | 0.240935 | 0.483792 | 4643/90738 | 6907/18150 |
| Allocated | 0.202948 | 0.168915 | 170797/46354090 | 2335169/865533245 |
| Subsidy | 0.203957 | 0.172523 | 1698623/343377218 | 396953/56481605 |
| Total | 0.202613 | 0.170927 | 378767/115969280 | 7989511/1562742735 |

Own component concentration increases with municipality inclusion; this is scope-sensitive, not evidence of actual funding, receipts or market power. [Machine packet](datasets/LM-HIST-REL-R318.json) · `python research/verify_lm_hist_rel_r318.py`.
