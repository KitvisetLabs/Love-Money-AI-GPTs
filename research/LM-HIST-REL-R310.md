# LM CORE R310 — Equal organization weights versus revenue weights

Research-owner: Kanutsanan Pongpanna · 2027-01-01 ICT.

[R309 weighted shares](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/0bbf338aa51d290d80c12770639f63f86a24868b/research/LM-HIST-REL-R309.md) · DLA [FY2568 p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) and [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), previously visually verified R224. Each component separately: for displayed A,T and residual r=0 or 1, row minimum (2A-1)/(2T+1); maximum (2A+1)/(2T-1+2r), since the r=1 row requires t≥x. Independent row errors permit averaging the respective extrema, without assuming components attain their extremes jointly.

| Scope | own % | allocated % | subsidy % |
|---|---:|---:|---:|
| fiveSAO | 0.844471–0.865643 | 44.802512–44.831351 | 54.314531–54.345104 |
| six | 1.841335–1.861700 | 43.428576–43.456088 | 54.692922–54.722391 |

Equal-weight organization means are different estimands from revenue-weighted shares: five SAO own revenue 0.844471–0.865643% versus 0.874079–0.894989%; six 1.841335–1.861700% versus 2.145376–2.165322%. Closed hypothetical envelopes, not actual unrounded cash, receipt, title, site funding or causality. [Machine packet](datasets/LM-HIST-REL-R310.json); `python research/verify_lm_hist_rel_r310.py`.
