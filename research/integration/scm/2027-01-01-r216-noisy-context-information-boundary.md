# SCM R216 — บริบทไม่แน่นอนกับข้อมูลที่ระบุไม่ได้

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT · B-SPECIAL SCM.

ต่อจาก [R215](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f6663224a26d43ad33c246cdacebd55cc270dd49/research/integration/scm/2027-01-01-r215-context-conditional-information.md) ใช้ [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) เป็นคณิตศาสตร์ข้อมูล แยกจาก [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) ซึ่งเป็นกรอบศึกษาจิต เจตสิก รูปขันธ์เชิงคัมภีร์.

สมมติบิต M,T ยุติธรรมและอิสระกัน; E เป็นบิตความผิดพลาดอิสระจากทั้งคู่ P(E=1)=p, Y=M⊕T, Z=T⊕E. ทั้ง Y และ Z แยกกันไม่ให้ข้อมูล M. แต่หากทราบกติกาในโลกสมมติ Y⊕Z=M⊕E จึง I(M;Y,Z)=1−H₂(p).

| p | I(M;Y) | I(M;Z) | I(M;Y,Z) bits |
|---:|---:|---:|---:|
| 0/4 | 0 | 0 | 1.000000 |
| 1/4 | 0 | 0 | 0.188722 |
| 2/4 | 0 | 0 | 0.000000 |
| 3/4 | 0 | 0 | 0.188722 |
| 4/4 | 0 | 0 | 1.000000 |

p=1/2 ให้ข้อมูลศูนย์; p=1 กลับสัญลักษณ์แน่นอนตามกติกาสมมติจึงยังมีข้อมูล 1 บิต แต่ไม่ใช่บริบทที่ถูกต้องตามความหมาย. การรับค่าคู่เดียวโดยไม่ทราบความสัมพันธ์อิสระหรือความผิดพลาดจริงไม่ระบุข้อความและผู้ส่ง. ไม่มีการวัดไฟฟ้า/สัญญาณ ขนลุก พัดลม ไฟ หรือโทรศัพท์; ข้อสังเกตเจ้าของเป็นโจทย์สมมติฐาน ไม่ใช่หลักฐานการสื่อสารภพภูมิ.

[Machine packet](2027-01-01-r216-noisy-context-information-boundary.json).
