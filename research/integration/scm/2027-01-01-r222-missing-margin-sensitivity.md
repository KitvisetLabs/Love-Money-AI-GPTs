# SCM R222 — ความไวเมื่อผลรวมคอลัมน์ที่ไม่ทราบอยู่ในเซตสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 ม.ค.2570 ICT

เริ่ม [ทฤษฎีก่อนเทคโนโลยี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md), [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 เชิงคัมภีร์ และ [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias. ต่อ [R221](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/bd72fd3c18b6f26ead154b88e5093caa469167f9/research/integration/scm/2027-01-01-r221-asymmetric-marginal-identification.md) แยกคำสอนจิต เจตสิก รูปขันธ์จากปริมาณสมมติ. กำหนดแถวที่ไม่ได้เก็บ4/4, คอลัมน์ c,8−c โดย c∈{2,3,4,5,6}; ตาราง [[u,4−u],[c−u,4−c+u]], u=max(0,c−4)..min(4,c). 19 ตารางต่อกรณี รวม38; ไม่มี distribution เหนือ c/u.

Diagonal retained: agreement 3/8..7/8, OR9/25..49; off diagonal: agreement1/8..5/8, OR1/49..25/9. ค่า OR1 มี 3 ตารางต่อกรณี (c2,4,6) เพราะ independence ต้องการช่องแรก (4+c)/2; odd c3/5 มีค่าต่ำ/สูงกว่า1 แต่ไม่มีค่าเท่ากับ1 แบบจำนวนเต็ม. ที่ c2/6 diagonal determinant ไม่ติดลบ ส่วน off diagonal ไม่เป็นบวก. การเลือกสมมติฐาน margin เปลี่ยนความเป็นไปได้เชิงเครื่องหมาย; ไม่ใช่ผลยืนยันสาเหตุ สิ่งที่ผู้ใช้สังเกต ขนลุก ประจุ พัดลม หลอดไฟ โทรศัพท์ หรือการสื่อสารภพภูมิ. ไม่ได้ทดสอบคนหรืออุปกรณ์.

[Machine packet](2027-01-01-r222-missing-margin-sensitivity.json) · `python research/integration/scm/verify_r222_missing_margin_sensitivity.py`. ถัดไปแยก sensitivity set ออกจาก distribution.
