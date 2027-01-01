# LM-HIST-REL-R334 — Normalized/raw factors and rank gaps
Research-owner: Kanutsanan Pongpanna · A-core historical finance. [DLA FY2568 p114](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) and [p116](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), historical factual numerical analysis only, no PDF redistribution. Normalized/raw = 1 + shift/raw for nonzero raw difference. The marginal factor intervals translate exactly and the strict rank remains subsidy < total < allocated < own. For subsidy/total factors negative, allocated in (0,1), own >1. No actual unrounded amounts or sharp joint endpoint attainment.

- own: [20610098521596126223/15259910200859461500, 8303420980319513651277301557264032667579312440567528249639/6096307186645817143064577872004199210077399187429310341600].
- allocated: [87493752517494/3034651323590425, 795994053990246/27305237472731525].
- subsidy: [-54055159435564/812612388720985, -4018587372098996/60983835894727295].
- total: [-21850605457364508048093941628107/374057009414079005955533651680293, -9682450376799909514077592654069367/166568666681321113183109238070297925].

Adjacent conservative lower gaps (all positive): total−subsidy=170647037064183351406059375812115091292666205263/22811431277380656985004725465901975513035760697435; allocated−total=251180448864793787323933820899357061743524579491/2888444713218076803052995478941079068531773870675; own−allocated=22024673467370636697430771867150043/16667018873881032822609001822951500.

[Packet](datasets/LM-HIST-REL-R334.json) · `python research/verify_lm_hist_rel_r334.py`.
