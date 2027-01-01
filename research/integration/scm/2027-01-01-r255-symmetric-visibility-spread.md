# SCM R255 — Symmetric visibility spread at fixed mean

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM. [R254](2027-01-01-r254-regime-information-jensen.md), [R250 affine envelope](2027-01-01-r250-visibility-affine-envelope.md). [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection context; [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) textual only. For d in {0,1/8,1/4,3/8,1/2}, observed loss = (V(1/2-d)+V(1/2+d))/2, unobserved = V(1/2). Since minimum of affine functions is concave, the symmetric average cannot increase with d (each inner point is convex combination of outer points); the information gap cannot decrease. Zero when support lies on the same affine segment. Six k, 30 comparisons, no actual sensing or communications.

- k1: gap 0/1, 0/1, 0/1, 8073437/227247712, 4079410/21304473.
- k2: gap 0/1, 27476502488418683/1650191454978348798, 65120874188658827/825095727489174399, 25889666029579625/183354606108705422, 167886120077557798/825095727489174399.
- k3: gap 0/1, 0/1, 0/1, 0/1, 8078594345858730969435796/70922729790883359392879295.
- k4: gap 0/1, 871690774690339581179/14763791916002202563826, 66632661760809660283/434229174000064781289, 1219776741681572439355/4921263972000734187942, 36043981555714982/105309727349260329.
- k5: gap 0/1, 0/1, 0/1, 123519798509/5520364780896, 383385110761/2070136792836.
- k6: gap 0/1, 0/1, 0/1, 0/1, 0/1.

[Packet](2027-01-01-r255-symmetric-visibility-spread.json) · `python research/integration/scm/verify_r255_symmetric_visibility_spread.py`. No actual device effect, observer, or supernatural cause established.
