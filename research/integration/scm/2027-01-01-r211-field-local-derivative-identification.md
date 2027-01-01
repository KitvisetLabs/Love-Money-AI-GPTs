# SCM R211 — สนามจุดเดียวและความชันยังระบุต้นกำเนิดไม่เป็นเอกลักษณ์

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT · B-SPECIAL SCM

ต่อยอด [R210 สนาม/ฟลักซ์/ศักย์](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/01a994499f694877e13417e2d0cd984f962ad77a/research/integration/scm/2027-01-01-r210-field-flux-potential-identification.md) และ [ปัฏฐาน บาลี27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json). ตามกรอบจิต เจตสิก รูปขันธ์ ให้แยกชนิดความสัมพันธ์ ไม่ถือว่ารูปตรงตัวกับพาหะไฟฟ้าหรือจิตสร้างสนาม. หลัก superposition ของ [OpenStax §5.4](https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field), [dipole §5.7](https://openstax.org/books/university-physics-volume-2/pages/5-7-electric-dipoles), [Gauss §6.2](https://openstax.org/books/university-physics-volume-2/pages/6-2-explaining-gausss-law) เป็นฐานฟิสิกส์ที่แยกต่างหาก.

**การคำนวณเชิงทฤษฎี**: พิกัด x/a, สนาม E/(kq/a²), ประจุ q เป็นหน่วยสัญลักษณ์ ไม่มีค่าจริง. กรณี A มี −1 ที่−1 และ +1 ที่+1; กรณี B มี −4 ที่−2 และ +4 ที่+2. ทั้งสอง net charge=0, กระแส=0 ในสมมติฐานหยุดนิ่ง. ที่กึ่งกลาง สนามแบบ A และ B เท่ากับ −2 และอนุพันธ์ตามแกนแรกเท่ากับ0 จากสมมาตร. แต่ที่ x/a=1/2:

- A: −1/(1/2)²−1/(3/2)² = −40/9.
- B: −4/(3/2)²−4/(5/2)² = −544/225.

สองแบบมีสนามจุดกลางและความชันที่จุดนั้นเท่ากัน แต่สนามอีกจุดไม่เท่ากัน จึงหาต้นกำเนิดที่เป็นเอกลักษณ์ไม่ได้จากข้อมูลเฉพาะจุดนั้น. ไม่ได้ระบุว่าวัตถุชนิดใดสร้างสนามจริง หรือสนับสนุน/หักล้างการสื่อสารภพภูมิ. ข้อสังเกตขนลุกและอุปกรณ์ยังไม่ได้แปลงเป็นค่าประจุ/สนาม/กระแสจากการวัด. ไม่สร้างเครื่องหรือทดลองจริง. [Machine packet](2027-01-01-r211-field-local-derivative-identification.json) ตรวจซ้ำ `python research/integration/scm/verify_r211_field_local_derivative_identification.py`.
