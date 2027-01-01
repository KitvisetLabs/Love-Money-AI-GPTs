# SCM R228 — เงื่อนไขจุดตัดเสียงข้างมากภายใต้น้ำหนัก audit สมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R227](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/18290bd972cf079ddf307ac6c8bc07925433b595/research/integration/scm/2027-01-01-r227-audit-reweighting.md), [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias; [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 เป็นข้อความหลักธรรม ไม่ใช่ตัวแปรฟิสิกส์; [จริยธรรม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

ใน toy R226, ให้ N,A เป็นน้ำหนัก no-audit/audit และ u,v เป็น det-positive. R227 ให้ P(+)=(u+λv)/(N+λA), λ≥0. เสียงข้างมากแบบเข้ม P(+)>1/2 สมมูล C+Dλ>0 เมื่อ C=2u−N, D=2v−A. จุดตัดด้านลบอยู่นอกโดเมน ไม่ใช่ค่า threshold ที่ใช้จริง.

| c | pattern | p | C | D | λ*=−C/D | ขอบเขต strict |
|---|---|---|---:|---:|---|---|
| 2..4 | D | 1/4 | 10773 | 15471 | -133/191 | all lambda≥0 strict |
| 2..4 | D | 1/2 | 13 | 87 | -13/87 | all lambda≥0 strict |
| 2..4 | D | 3/4 | -747 | 5103 | 83/567 | lambda>threshold |
| 2..4 | O | 1/4 | -13365 | -24219 | -165/299 | none strict |
| 2..4 | O | 1/2 | -77 | -67 | -77/67 | none strict |
| 2..4 | O | 3/4 | -4725 | -2331 | -75/37 | none strict |
| 2..6 | D | 1/4 | 24381 | 3303 | -2709/367 | all lambda≥0 strict |
| 2..6 | D | 1/2 | 93 | 71 | -93/71 | all lambda≥0 strict |
| 2..6 | D | 3/4 | 3357 | 24327 | -373/2703 | all lambda≥0 strict |
| 2..6 | O | 1/4 | -14805 | -24327 | -1645/2703 | none strict |
| 2..6 | O | 1/2 | -149 | -71 | -149/71 | none strict |
| 2..6 | O | 3/4 | -35829 | -3303 | -3981/367 | none strict |

มี D ห้าเงื่อนไขที่ strict majority ทุก λ≥0, D c≤4 p=3/4 ต้อง λ>83/567 และเท่ากับครึ่งที่ค่า threshold, O ทั้งหกไม่มี strict majority. เกิดจากสูตรและเกณฑ์ตามที่กำหนด ไม่ใช่การทดสอบภาคสนามหรือผลตรวจผี/การสื่อสารต่างภพ ไม่กำหนดคุณค่าหรือเจตนาของบุคคล.

[Machine packet](2027-01-01-r228-audit-majority-threshold.json) · `python research/integration/scm/verify_r228_audit_majority_threshold.py` · R229 alternative toy support.
