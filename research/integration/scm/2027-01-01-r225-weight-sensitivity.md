# SCM R225 — ความไวต่อน้ำหนักการจัดหน่วยสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

ต่อ [R224](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a9efc63d89f630e82236d3c6874e5a82fb80abaa/research/integration/scm/2027-01-01-r224-table-versus-assignment-weighting.md), [อภิธรรมปัฏฐาน 27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json), [Hernán et al. selection bias](https://doi.org/10.1097/01.ede.0000135174.63482.43), [ทฤษฎีก่อนเทคโนโลยี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md) และ [บารมี/จริยธรรม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/c836823e9d6772368793f6f49d9f98dc301a221c/research/integration/OWNER_PARAMI_RESTRAINT_PEACE_2027-01-01.md) แยกหลักธรรมกับตัวแปรเชิงสถิติ.

แถวหาย 4/4; retained D=[3,1,1,3], O=[1,3,3,1]. หารตาม c=2..4 หรือ 2..6; น้ำหนักสมมติ C(4,u)C(4,c−u)a^c b^(8−c) สำหรับ p=a/(a+b); ตัวหารรวมภายในเงื่อนไข. ไม่ใช่การวัดหรือแจกแจงจริง.

| c | retained | p | det−/0/+ numerator | รวม | audit |
|---|---|---|---|---:|---:|
| 2..4 | D | 1/4 | 1053/5670/32967 | 39690 | 15471 |
| 2..4 | D | 1/2 | 5/22/127 | 154 | 87 |
| 2..4 | D | 3/4 | 189/1350/5895 | 7434 | 5103 |
| 2..4 | O | 1/4 | 32967/5670/1053 | 39690 | 24219 |
| 2..4 | O | 1/2 | 127/22/5 | 154 | 67 |
| 2..4 | O | 3/4 | 5895/1350/189 | 7434 | 2331 |
| 2..6 | D | 1/4 | 1161/5724/34569 | 41454 | 3303 |
| 2..6 | D | 1/2 | 9/28/201 | 238 | 71 |
| 2..6 | D | 3/4 | 1161/5724/34569 | 41454 | 24327 |
| 2..6 | O | 1/4 | 34569/5724/1161 | 41454 | 24327 |
| 2..6 | O | 1/2 | 201/28/9 | 238 | 71 |
| 2..6 | O | 3/4 | 34569/5724/1161 | 41454 | 3303 |

D กว้าง p1/4 หรือ3/4 มีสัดส่วนบวกเดียวกัน 34569/41454 แต่ audit 3303/41454 vs 24327/41454 ต่างกัน; O สลับ audit. ในเซตแคบ ตัวหาร 39690 vs7434 จึงไม่เปรียบ numerator ดิบ. ข้อสมมติไม่พิสูจน์ไฟฟ้าสถิต ขนลุก อุปกรณ์หรือสื่อสารต่างภพ ไม่ให้ประเมินคน/เจตนาร้าย. จิต เจตสิก รูปขันธ์เป็นกรอบคัมภีร์ ไม่ใช่ปริมาณฟิสิกส์.

[Machine packet](2027-01-01-r225-weight-sensitivity.json) · `python research/integration/scm/verify_r225_weight_sensitivity.py` · next audit odds vs sign conditional p.
