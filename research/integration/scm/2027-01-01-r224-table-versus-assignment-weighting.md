# SCM R224 — นับตารางสมมติเท่ากัน กับนับการจัดหน่วยสมมติแบบมี multiplicity

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT

อ่าน [ทฤษฎีก่อนเทคโนโลยี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md), [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 เชิงเอกสาร และ [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias. จาก [R223](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/2ffdb40401733450980a7772bf71bf5cccebfbde/research/integration/scm/2027-01-01-r223-minimum-missing-cell-sign-audit.md) แยก feasible set จาก distribution สมมติ. ข้อมูลที่ไม่ได้เก็บมีแถว4/4, c=2..4 หรือ2..6, u ช่องแรก. ถ้าสมมติแยกว่าหน่วยแต่ละตัวได้ป้ายคอลัมน์สุ่มยุติธรรมอิสระ multiplicity ของตารางคือ C(4,u)C(4,c−u), ไม่เท่ากัน. เปรียบเทียบกับให้น้ำหนักแต่ละตารางหนึ่งโดยไม่อ้างว่าสิ่งใดเป็นการแจกแจงจริง.

| c set | retained | จำนวนตาราง det−/0/+ | จำนวน assignment det−/0/+ | รวม assignment | audit assignment |
|---|---|---|---|---:|---:|
| 2..4 | D | 2/2/8 | 5/22/127 | 154 | 87 |
| 2..4 | O | 8/2/2 | 127/22/5 | 154 | 67 |
| 2..6 | D | 3/3/13 | 9/28/201 | 238 | 71 |
| 2..6 | O | 13/3/3 | 201/28/9 | 238 | 71 |

เช่น D กว้าง c2..6 สัดส่วนบวกตามจำนวนตาราง13/19 แต่ตามสมมติฐาน assignment fair201/238. เงื่อนไข u≥3 หรือ O u≤1 มี assignment71/238 เท่ากันในเซตกว้าง แต่ในเซตแคบ D u≥2 มี87/154 vs O u≤1 67/154. ตัวเลขขึ้นกับการสมมติ ไม่ใช่ sampling จริง ไม่ได้ยืนยันเหตุ กลไก ประจุ ขนลุก พัดลม หลอดไฟ โทรศัพท์ หรือการสื่อสารต่างภพใด ๆ. จิต เจตสิก รูปขันธ์ยังเป็นกรอบคำถามเชิงคัมภีร์ ไม่ใช่ปริมาณทางฟิสิกส์.

[Machine packet](2027-01-01-r224-table-versus-assignment-weighting.json) · `python research/integration/scm/verify_r224_table_versus_assignment_weighting.py`. ถัดไปเปรียบเทียบการให้น้ำหนักเมื่อ p ไม่เท่ากับ1/2 แบบสมมติเท่านั้น.
