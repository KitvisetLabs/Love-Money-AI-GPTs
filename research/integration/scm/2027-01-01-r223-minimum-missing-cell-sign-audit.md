# SCM R223 — จำนวนช่องที่ไม่ได้เก็บขั้นต่ำเพื่อแยกเครื่องหมายในโจทย์สมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT

อ่าน [ทฤษฎีก่อนเทคโนโลยี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md) และ [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 ในขอบเขตคัมภีร์ จิต เจตสิก รูปขันธ์เป็นฐานคำถาม ไม่ใช่ปริมาณทางฟิสิกส์. [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias; จาก [R222](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/75f689b78dfb3ec395fcd68bdeda1dc0981c7b55/research/integration/scm/2027-01-01-r222-missing-margin-sensitivity.md) ตารางเต็มแถว 8/8 จึง det = 8(agreement count−8). กรณี diagonal D มี agreement=10−c+2u, off-diagonal O มี6−c+2u. c เป็นผลรวมคอลัมน์แรกในครึ่งที่ไม่ได้เก็บ (สมมติ), u ช่องแรกของครึ่งนั้น. ไม่มีข้อมูลจริงหรือความน่าจะเป็นเหนือกรณีเหล่านี้.

| c set | Retained | feasible tables | det−/0/+ | เงื่อนไขจำนวนในเซต | feasible under audit | signs −/0/+ |
|---|---|---:|---|---|---:|---|
|2..4|D|12|2/2/8|ge2|6|0/0/6 |
|2..4|O|12|8/2/2|le1|6|6/0/0 |
|2..6|D|19|3/3/13|ge3|7|0/0/7 |
|2..6|O|19|13/3/3|le1|7|7/0/0 |

D ในเซตแคบ c2..4: u≥2 พอพิสูจน์ det>0 ภายใต้สมมติฐานนี้ (u1,c4 ให้ null). เมื่อขยาย c2..6 ต้อง u≥3 เพราะ u2,c6 ให้ null. O: u≤1 ให้ det<0 ทั้งสองเซต (u2,c2 ให้ null). การนับตารางไม่ใช่ probability; ไม่ได้สังเกตหรือทดสอบคนหรืออุปกรณ์ ไม่ยืนยันไฟฟ้าสถิต ขนลุก พัดลม หลอดไฟ โทรศัพท์ หรือการสื่อสารภพภูมิเป็นสาเหตุหรือกลไกจริง. ถัดไปแยกการแจกแจงสมมติจาก feasible set. [Machine packet](2027-01-01-r223-minimum-missing-cell-sign-audit.json) · `python research/integration/scm/verify_r223_minimum_missing_cell_sign_audit.py`.
