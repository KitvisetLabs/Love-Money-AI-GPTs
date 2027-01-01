# SCM R227 — น้ำหนักการเลือก audit และความไวของผลเครื่องหมายในตารางสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R226](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/2a876914bf9b2c2dbc848ab730ce8a900e8e9dce/research/integration/scm/2027-01-01-r226-sign-audit-joint.md), [Hernán et al. selection bias](https://doi.org/10.1097/01.ede.0000135174.63482.43), [ปัฏฐาน 27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) เชิงหลักธรรม; [จริยธรรม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

R226 ให้ joint sign×audit ตาม 12 เงื่อนไขสมมติ. หากเปลี่ยนน้ำหนัก audit เป็น λ≥0 เทียบ non-audit น้ำหนัก1, สัดส่วน det+ = (N₊+λA₊)/(N+λA); derivative (A₊N−N₊A)/(N+λA)². ไม่ใช่แบบจำลองประชากรจริง.

| c | pattern | p | λ=0 | 1/2 | 1 | 2 | audit-only |
|---|---|---|---|---|---|---|---|
| 2..4 | D | 1/4 | 216/299 | 623/789 | 407/490 | 598/681 | 1/1 |
| 2..4 | D | 1/2 | 40/67 | 167/221 | 127/154 | 214/241 | 1/1 |
| 2..4 | D | 3/4 | 88/259 | 743/1085 | 655/826 | 1222/1393 | 1/1 |
| 2..4 | O | 1/4 | 13/191 | 26/681 | 13/490 | 13/789 | 0/1 |
| 2..4 | O | 1/2 | 5/87 | 10/241 | 5/154 | 5/221 | 0/1 |
| 2..4 | O | 3/4 | 1/27 | 6/199 | 3/118 | 3/155 | 0/1 |
| 2..6 | D | 1/4 | 386/471 | 1463/1769 | 3841/4606 | 4208/4973 | 1/1 |
| 2..6 | D | 1/2 | 130/167 | 331/405 | 201/238 | 272/309 | 1/1 |
| 2..6 | D | 3/4 | 1138/1903 | 4979/6509 | 3841/4606 | 6544/7309 | 1/1 |
| 2..6 | O | 1/4 | 129/1903 | 258/6509 | 129/4606 | 129/7309 | 0/1 |
| 2..6 | O | 1/2 | 9/167 | 2/45 | 9/238 | 3/103 | 0/1 |
| 2..6 | O | 3/4 | 43/1413 | 258/8845 | 129/4606 | 129/4973 | 0/1 |

D no-audit มี det+ ไม่หมด, audit-positive ทั้งหมดตามนิยาม, จึงเพิ่มขึ้นเมื่อเพิ่ม λ. O audit-negative ตามนิยาม จึงลดลง. ไม่ใช่ผลการตรวจวัดหรือวิธีอนุมานเจตนาของผู้ใด การสื่อสารต่างภพ ไฟฟ้า อุปกรณ์ และการตรวจผีไม่ได้ทดสอบ. ไม่จัดอันดับบุคคลหรืออ้างหลักเหนือธรรมชาติ. 

[Machine packet](2027-01-01-r227-audit-reweighting.json) · `python research/integration/scm/verify_r227_audit_reweighting.py` · R228 formal positive-majority thresholds toy only.
