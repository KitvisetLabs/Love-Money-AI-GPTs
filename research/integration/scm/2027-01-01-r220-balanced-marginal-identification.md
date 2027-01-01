# SCM R220 — ข้อจำกัดจากผลรวมแถวและคอลัมน์ที่สมมติ

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT · B-SPECIAL SCM

เริ่มจาก [กรอบเจ้าของ จิต เจตสิก รูปขันธ์](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md) และ [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) ข้อ27.1–29.1 เฉพาะการศึกษาเอกสาร มิใช่การแปลงธรรมเป็นสนามไฟฟ้า. ใช้ [Hernán et al. 2004](https://doi.org/10.1097/01.ede.0000135174.63482.43) เป็นกรอบ selection bias และ [R219](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/1a27713e5bdeb34f129da3c84e7418d0fc56b6f7/research/integration/scm/2027-01-01-r219-retention-agreement-identification.md) เป็นโจทย์ต่อเนื่อง.

เพิ่มสมมติฐานทางคณิตศาสตร์ว่า 16 หน่วยมีผลรวมแถวและคอลัมน์ 8/8 และ 8 หน่วยที่เก็บมีแถว/คอลัมน์4/4. หน่วยที่ไม่ได้เก็บจึงมีตาราง [[u,4−u],[4−u,u]], u∈{0,1,2,3,4}. มี 5 ตารางต่อกรณี (10 ตาราง) ไม่ใช่ข้อมูลวัด. ผล:

| เก็บ | u | agreement เต็ม | OR เต็ม |
|---|---:|---:|---:|
| 3,1,1,3 | 0 | 3/8 | 9/25 |
| 3,1,1,3 | 1 | 1/2 | 1 |
| 3,1,1,3 | 2 | 5/8 | 25/9 |
| 3,1,1,3 | 3 | 3/4 | 9 |
| 3,1,1,3 | 4 | 7/8 | 49 |
| 1,3,3,1 | 0 | 1/8 | 1/49 |
| 1,3,3,1 | 1 | 1/4 | 1/9 |
| 1,3,3,1 | 2 | 3/8 | 9/25 |
| 1,3,3,1 | 3 | 1/2 | 1 |
| 1,3,3,1 | 4 | 5/8 | 25/9 |

กรณีเก็บแนวทแยง OR ที่เก็บ9 แต่ประชากรที่เข้ากันได้มี OR 9/25–49; null ที่ u=1. กรณีเก็บนอกแนวทแยง OR ที่เก็บ1/9 แต่ประชากรที่เข้ากันได้มี OR 1/49–25/9; null ที่ u=3. แม้กำหนดผลรวมแถว/คอลัมน์แล้ว ทั้งสองกรณียังมี OR=1 และกลับทิศได้. ช่วง agreement เดิมใน R219 ยังครอบคลุมผล แต่จุดเป็น discrete step1/8 ไม่ใช่ทุกค่าต่อเนื่อง. นี่ไม่ใช่การรับรองความสัมพันธ์หรือสาเหตุจากข้อสังเกตขนลุก พัดลมหรือหลอดไฟ โทรศัพท์ หรือการสื่อสารภพภูมิ. ไม่ทดลองกับคนหรืออุปกรณ์.

ถัดไปผ่อนสมมติฐานผลรวมเพียงหนึ่งมิติและหาตารางจำนวนเต็มที่เป็นไปได้. [Machine packet](2027-01-01-r220-balanced-marginal-identification.json) · `python research/integration/scm/verify_r220_balanced_marginal_identification.py`.
