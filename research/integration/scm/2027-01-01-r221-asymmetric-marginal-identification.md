# SCM R221 — ผลรวมแถวสมดุลแต่คอลัมน์ไม่สมดุล

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT

อ่าน [ทฤษฎีก่อนเทคโนโลยีของเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc8ffa34342879c87d2c394c9f5028f03919e7d6/research/integration/scm/2027-01-01-scm-theory-first-citta-rupa-electricity.md), [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 ในขอบเขตคัมภีร์ และ [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) เรื่อง selection bias. จิต เจตสิก รูปขันธ์เป็นกรอบคำถาม ไม่แปลงเป็นปริมาณทางฟิสิกส์. จาก [R220](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/b58d670712de87201073946e0beb817cdc7e787b/research/integration/scm/2027-01-01-r220-balanced-marginal-identification.md) ทดลองทางคณิตศาสตร์โดยถือแถวส่วนที่ไม่ได้เก็บ4/4 คอลัมน์3/5 ตามสมมติฐาน: [[u,4−u],[3−u,1+u]], u∈{0,1,2,3}. ตารางเต็มรวมแถว8/8 คอลัมน์7/9.

| retained | u | full agreement | OR |
|---|---:|---:|---:|
| 3,1,1,3 | 0 | 7/16 | 3/5 |
| 3,1,1,3 | 1 | 9/16 | 5/3 |
| 3,1,1,3 | 2 | 11/16 | 5 |
| 3,1,1,3 | 3 | 13/16 | 21 |
| 1,3,3,1 | 0 | 3/16 | 1/21 |
| 1,3,3,1 | 1 | 5/16 | 1/5 |
| 1,3,3,1 | 2 | 7/16 | 3/5 |
| 1,3,3,1 | 3 | 9/16 | 5/3 |

กรณี diagonal ช่วง agreement 7/16–13/16, OR3/5–21; off-diagonal 3/16–9/16, OR1/21–5/3. ทั้งสองมี OR ต่ำและสูงกว่า1 แต่ไม่มี OR=1 ที่เป็นจำนวนเต็ม เพราะตารางอิสระต้องการช่องแรก8×7/16=3.5. การไม่มีค่าเท่ากับ1 ในเซตจำนวนเต็มไม่ได้พิสูจน์สาเหตุหรือทิศทาง. ไม่มีการสังเกตจริงเกี่ยวกับไฟฟ้าสถิต ขนลุก พัดลม หลอดไฟ โทรศัพท์ จิตวิญญาณ หรือภพภูมิ; ไม่มีการทดสอบคนหรืออุปกรณ์. ถัดไปเปลี่ยนผลรวมคอลัมน์เป็นเซตสมมติที่ระบุและหาขอบเขต.

[Machine packet](2027-01-01-r221-asymmetric-marginal-identification.json) · `python research/integration/scm/verify_r221_asymmetric_marginal_identification.py`.
