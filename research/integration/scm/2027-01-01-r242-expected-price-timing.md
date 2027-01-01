# SCM R242 — Hypothetical mixture expected timing cost

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 2027-01-01 ICT.

[R241](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/63ea9e5da311d399f45289a61a986f48ce9dccee/research/integration/scm/2027-01-01-r241-all-k-price-timing.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias, [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) doctrinal reference only. At 90% coverage, six D cases. Price states (1,4),(4,1), stipulated probabilities p and 1−p. Fixed-before-price minimizes expected cost over k-subsets; adaptive-after-price takes expected statewise minimum. Exact arithmetic and exhaustive finite subsets. 15 of 18 cases strict fixed−adaptive expected gap, all three k6 tie. Probabilities and costs synthetic; no actual resources, sensors, equipment, people or communication.

| p | k1 gap | k3 gap | k5 gap |
|---|---:|---:|---:|
| 1/4 | 9487/8236 | 917184376482713/294933170399364 | 619181/277452 |
| 1/2 | 9487/4118 | 732085615636847/147466585199682 | 619181/416178 |
| 3/4 | 11207/8236 | 1118348914543807/294933170399364 | 619181/832356 |

[Machine packet](2027-01-01-r242-expected-price-timing.json) · `python research/integration/scm/verify_r242_expected_price_timing.py`.
