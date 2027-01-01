# SCM R246 — Finite all-k minimax regret and dual maximum

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 2027-01-01 ICT.

[R245](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/52463a318ee90a7930f184af2a6dc77081948be5/research/integration/scm/2027-01-01-r245-timing-area-and-move-order.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection-bias context; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) textual only. Six synthetic candidates: all k-subsets give finite two-state regret points. Convex hull minimum of max coordinates occurs at a vertex or face intersection with the diagonal, so at most two actions suffice. Enumerate all vertices/equalizers; best fixed-state mixed value equals prior maximum expected gap for all k. If state sees action first, mixing cannot beat deterministic optimum.

- k1: 6 subsets, 9 candidate pairs; deterministic/reactive 9487/2059, hidden-draw mixed 106320809/42608946.
- k2: 15 subsets, 54 candidate pairs; deterministic/reactive 422159/78387, hidden-draw mixed 291812144005111/60843280546359.
- k3: 20 subsets, 91 candidate pairs; deterministic/reactive 43980561982/5494693539, hidden-draw mixed 6882202476962118337/1205813497236222294.
- k4: 15 subsets, 26 candidate pairs; deterministic/reactive 2251351/510867, hidden-draw mixed 392003786752007273/105309727349260329.
- k5: 6 subsets, 5 candidate pairs; deterministic/reactive 619181/208089, hidden-draw mixed 2696521490561/1035068396418.
- k6: 1 subsets, 0 candidate pairs; deterministic/reactive 0/1, hidden-draw mixed 0/1.

Entirely synthetic; no actual sensing, spiritual communication, cost or causal claims. [Machine packet](2027-01-01-r246-all-k-minimax.json) · `python research/integration/scm/verify_r246_all_k_minimax.py`.
