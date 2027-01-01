# LM-HIST-REL-R333 — Shift/raw HHI difference ratio
Research-owner: Kanutsanan Pongpanna · A-core historical finance. [DLA FY2568 p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) and [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), original factual arithmetic, no PDF redistribution. R327 exact raw difference and R332 conservative joint normalization shift bounds. Each denominator interval excludes zero. Taking min/max of four endpoint ratios gives conservative outer bounds; conditional raw sign reverses iff ratio <−1 for negative raw differences (subsidy and total only). Distinct ratios ordered subsidy < total < allocated < own. No actual currency, unrounded amount, or sharp simultaneous endpoint claim.

- own: [5350188320736664723/15259910200859461500, 2207113793673696508212723685259833457501913253138217908039/6096307186645817143064577872004199210077399187429310341600].
- allocated: [-2947157571072931/3034651323590425, -26509243418741279/27305237472731525].
- subsidy: [-866667548156549/812612388720985, -65002423266826291/60983835894727295].
- total: [-395907614871443514003627593308400/374057009414079005955533651680293, -176251117058121022697186830724367292/166568666681321113183109238070297925].

[Packet](datasets/LM-HIST-REL-R333.json) · `python research/verify_lm_hist_rel_r333.py`.
