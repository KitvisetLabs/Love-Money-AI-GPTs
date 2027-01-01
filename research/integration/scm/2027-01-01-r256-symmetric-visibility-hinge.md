# SCM R256 — Exact symmetric spread hinge law
Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM. [R255](2027-01-01-r255-symmetric-visibility-spread.md), [R250](2027-01-01-r250-visibility-affine-envelope.md); [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection context and [Paṭṭhāna](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) textual only. For each k1–5 the lower envelope has one slope drop b at c, V(r)=a+br−b max(0,r−c). Therefore at mean m=1/2, symmetric spread d, Jensen gap = (b/2) max(0,d−abs(c−m)); equality through threshold, strictly positive beyond. k6 remains exactly zero. This is a stipulated decision-loss envelope, no actual sensing or observer.

- k1:  threshold 7767/22414, half-slope 106320809/85217892
- k2:  threshold 443117748/4838662703, half-slope 411060983555595884/825095727489174399
- k3:  threshold 448264706836069/1093973709581962, half-slope 154335328935735831391542376529/122270786159482911593323904580
- k4:  threshold 8153202588/174119356223, half-slope 5575278900708755473772/7381895958001101281913
- k5:  threshold 3116619/8709962, half-slope 2696521490561/2070136792836
- k6: constant zero

[Packet](2027-01-01-r256-symmetric-visibility-hinge.json) · `python research/integration/scm/verify_r256_symmetric_visibility_hinge.py`.
