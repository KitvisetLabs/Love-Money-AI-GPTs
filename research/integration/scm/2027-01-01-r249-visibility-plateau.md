# SCM R249 — Exact partial-visibility plateau onset

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM. [R248](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/2a33f3a3521782ef908419edcd78813b1b6f119d/research/integration/scm/2027-01-01-r248-all-k-partial-visibility.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) contextual selection bias; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) textual only. Given deterministic minimax m and action two-state regrets R1,R2, M=max(R), require adversarial state probability q such that q(R1−R2)+λ(M−m)≥m−R2, λ=r/(1−r). Feasibility of all inequalities certifies mixed optimum m; otherwise strict benefit. Intersect lower/upper affine bounds on q∈[0,1], solve exact first λ. Monotonic as M≥m. r=1 separately deterministic. Exact onset:

- k1: r=9487/11207; dual q interval 1/1 to 1/1.
- k2: r=5724898199/9677325406; dual q interval 0/1 to 0/1.
- k3: r=497625780813525/546986854790981; dual q interval 0/1 to 0/1.
- k4: r=157812951047/348238712446; dual q interval 1/1 to 1/1.
- k5: r=619181/4354981; dual q interval 0/1 to 0/1.
- k6: r=0/1; dual q interval 0/1 to 1/1.

q describes state mixture, not action mix; r not observed. No actual agent, person, sensing, communication, equipment or real cost. [Packet](2027-01-01-r249-visibility-plateau.json) · `python research/integration/scm/verify_r249_visibility_plateau.py`.
