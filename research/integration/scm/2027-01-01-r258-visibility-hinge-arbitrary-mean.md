# SCM R258 — Symmetric hinge gap at arbitrary fixed mean
Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM. [R256 hinge](2027-01-01-r256-symmetric-visibility-hinge.md), [R257 order](2027-01-01-r257-visibility-hinge-threshold-rank.md), [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection context; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) textual only. V(r)=a+br−b(r−c)₊, gap at mean m equals half slope-drop b times max(0,d−|c−m|), for d ≤ min(m,1−m). A hinge is reachable with positive gap iff |c−m| < min(m,1−m). For three exact means:

- m=1/4, max spread 1/4, active order k5, k4.
- m=1/2, max spread 1/2, active order k4, k2, k1, k5, k3.
- m=3/4, max spread 1/4, active order k1, k2, k3.

All inactive or constant k retain zero gap, no observer or sensing claim. [Packet](2027-01-01-r258-visibility-hinge-arbitrary-mean.json) · `python research/integration/scm/verify_r258_visibility_hinge_arbitrary_mean.py`.
