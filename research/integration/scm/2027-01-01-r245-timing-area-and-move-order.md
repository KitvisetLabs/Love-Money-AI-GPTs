# SCM R245 — Uniform mixture area and minimax move order

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 2027-01-01 ICT.

[R244](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/2b3875aec47dd64835b2abdcb4111b3dfa78a2fa/research/integration/scm/2027-01-01-r244-max-timing-gap.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection-bias context; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) doctrinal only. Integrate each affine gap by exact trapezoid across ten regions under a stipulated uniform mixture probability. k1..6 areas: 1.247635, 2.585470, 3.261323, 2.524267, 1.302581, 0.000000. This is a mathematical comparator, not a distribution inferred from measurements.

For the k1 two-state toy A and B, regret matrix is ((0,11207/2059),(9487/2059,0)). Deterministic minimax B=9487/2059. If state is fixed before a hidden random draw, q(A)=9487/20694 equalizes the two expected regrets to 106320809/42608946. If state can select after seeing draw, expected maximum is q·11207/2059+(1−q)·9487/2059; minimum is deterministic B. Do not confuse an expectation guarantee with a per-draw cap.

No actual equipment, costs, causal relation, detection or communication. [Machine packet](2027-01-01-r245-timing-area-and-move-order.json) · `python research/integration/scm/verify_r245_timing_area_and_move_order.py`.
