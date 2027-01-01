# SCM R226 — ตารางร่วมของผลเครื่องหมายกับเงื่อนไข audit ในกรณีสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R225](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/00ffba2caacd7f91a0c14fb8821092333d8ec7d9/research/integration/scm/2027-01-01-r225-weight-sensitivity.md); [Hernán, Hernández-Díaz, Robins (2004), selection bias](https://doi.org/10.1097/01.ede.0000135174.63482.43); [SuttaCentral ปัฏฐาน 27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) เชิงหลักธรรม ไม่ใช่ตัวแปรฟิสิกส์; [จริยธรรมภาคปฏิบัติ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6ec8b03a1b4c277658fea4e40bb7bc42df782090/research/integration/OWNER_PARAMI_BREATH_RESTRAINT_AUTONOMY_2027-01-01.md).

สำหรับ retained D=[3,1,1,3], O=[1,3,3,1], missing 4/4, c=2..4 หรือ 2..6 และ p=a/(a+b), weight C(4,u)C(4,c−u)a^c b^(8−c) (stipulated synthetic). R225 รายงาน marginal weight; R226 cross-tab joint audit×det sign (−,0,+). Audit D u≥2 (c≤4) หรือ u≥3 (c≤6); O u≤1.

| c | pattern | p | ไม่ audit −/0/+ | audit −/0/+ | P(+|ไม่ audit) | P(+|audit) |
|---|---|---|---|---|---|---|
| 2..4 | D | 1/4 | 1053/5670/17496 | 0/0/15471 | 216/299 | 1/1 |
| 2..4 | D | 1/2 | 5/22/40 | 0/0/87 | 40/67 | 1/1 |
| 2..4 | D | 3/4 | 189/1350/792 | 0/0/5103 | 88/259 | 1/1 |
| 2..4 | O | 1/4 | 8748/5670/1053 | 24219/0/0 | 13/191 | 0/1 |
| 2..4 | O | 1/2 | 60/22/5 | 67/0/0 | 5/87 | 0/1 |
| 2..4 | O | 3/4 | 3564/1350/189 | 2331/0/0 | 1/27 | 0/1 |
| 2..6 | D | 1/4 | 1161/5724/31266 | 0/0/3303 | 386/471 | 1/1 |
| 2..6 | D | 1/2 | 9/28/130 | 0/0/71 | 130/167 | 1/1 |
| 2..6 | D | 3/4 | 1161/5724/10242 | 0/0/24327 | 1138/1903 | 1/1 |
| 2..6 | O | 1/4 | 10242/5724/1161 | 24327/0/0 | 129/1903 | 0/1 |
| 2..6 | O | 1/2 | 130/28/9 | 71/0/0 | 9/167 | 0/1 |
| 2..6 | O | 3/4 | 31266/5724/1161 | 3303/0/0 | 43/1413 | 0/1 |

ในทั้ง 12 เงื่อนไข audit D รับเฉพาะ det+ และ O รับเฉพาะ det− **เพราะนิยามเกณฑ์และตารางสมมติ**; ไม่ใช่การทำนายผลจริง. ที่ c≤6, p=1/4→3/4, D P(+|ไม่ audit) 386/471→1138/1903 แม้ marginal + เท่ากัน. ไม่ใช่หลักฐานการตรวจวัด, ไม่พิสูจน์การสื่อสารต่างภพ อุปกรณ์ ขนลุกหรือเจตนาผู้ใด. ไม่ให้ใช้จัดอันดับหรือทดสอบบุคคล.

[Machine packet](2027-01-01-r226-sign-audit-joint.json) · `python research/integration/scm/verify_r226_sign_audit_joint.py` · R227 เปรียบเทียบการ reweight แบบสมมติภายใต้ support ต่างกัน.
