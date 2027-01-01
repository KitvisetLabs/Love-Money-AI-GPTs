# LM CORE R315 — Exact conditional paired weighted shift

Research-owner: Kanutsanan Pongpanna · 2027-01-01 ICT.

[R314](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/976df0bbd7b86e6f2055ba91e88cca95ff3899f3/research/LM-HIST-REL-R314.md); DLA FY2568 [p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), prior visual verified R224. Doubled half-unit rounding errors for five SAO aggregate satisfy polygon −5≤x,t≤5, x−t≤8, four square rows plus one residual-one triangle; all five vertices feasible. The municipality has independent square. Weighted shift W=(Am+Ao)/(Tm+To)−Ao/To is increasing Am, decreasing Ao,Tm. Max select Am+1,Tm−1,Ao−5, vary t; min Am−1,Tm+1, Ao upper x=min(5,t+8), so ramp then flat. On each fixed-Ao segment derivative sign is sign[Ao(Tm+To)²−(Am+Ao)To²]; ramp Ao and To move equally, using constant complements reverses derivative sign. Positive quantities make the ratio (Tm+To)/To monotonically decreasing, so equal signs at both ends certify sign throughout each segment. Each component separately.

| Component | exact min/max pp | min (x,t) | max (x,t) |
|---|---:|---|---|
| Own | 1.266863–1.274802 | 5,5 | -5,-5 |
| Allocated | -1.743138–-1.732220 | 5,-3 | -5,5 |
| Subsidy | 0.460737–0.472100 | 5,-3 | -5,5 |

Tighter than R314 products (except equal endpoint), conditional closed envelope, no actual unrounded cash/funding/receipt/authority or effect. [Machine packet](datasets/LM-HIST-REL-R315.json) · `python research/verify_lm_hist_rel_r315.py`.
