# LM-HIST-REL-R332 — Rank normalization shifts

Research-owner: Kanutsanan Pongpanna · A-core historical finance.
[DLA FY2568 source p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114), [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116). Same six historical district-label rows; citation only, no PDF redistribution. Marginal intervals from R330/R331 imply strictly positive adjacent outer gaps. Allocated < subsidy < total < own for the normalization shift, unlike the normalized difference rank allocated < total < subsidy < own. This is conditional rounding-box arithmetic, not actual money or simultaneous extrema.

- subsidy minus allocated: [8059200616181139550602572849921/17297259766091783456636408725881000, 980225993224160164214220390899/2074338096146606351434780669548000].
- total minus subsidy: [43905415266552070805173060352/3124217954988073375563168643455375, 4623300631650253798557424339648/234332650998269963371615050766000125].
- own minus total: [223868241222184686496427747/4264638838207754475710656800, 55736283680360522926240013883749839376740847832301759029383679/1042072669649555377611864142232197800829282245173117826661638400].

[Machine packet](datasets/LM-HIST-REL-R332.json) · `python research/verify_lm_hist_rel_r332.py`.
