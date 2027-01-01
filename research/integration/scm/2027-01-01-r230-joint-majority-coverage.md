# SCM R230 — เงื่อนไขเสียงข้างมากแบบ decisive ร่วมกับ coverage 90%

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R229](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/b8ae78d34053148aa8ea26ba8b8617291e9c4a8e/research/integration/scm/2027-01-01-r229-decisive-coverage.md), [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias; [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 เชิงหลักธรรม ไม่ใช่ตัวแปรฟิสิกส์; [ศักดิ์ศรี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

R229 coverage=(n+λm)/(N+λA); ใน toy เดิม audited ทุกตัว det≠0 จึง m=A. สมมติข้อจำกัด coverage≥9/10 ร่วมกับ decisive+>1/2 ทำให้ λ≥max(0,(9N−10n)/A). Threshold นี้ไม่ใช่ข้อเสนอปฏิบัติจริงหรือประสิทธิภาพการตรวจวัด.

| c | pattern | p | coverage λ=0 (เศษ/ส่วน) | λ ต่ำสุดสำหรับ coverage≥90% | decisive majority ทุก λ≥0? |
|---|---|---|---|---|---|
| 2..4 | D | 1/4 | 18549/24219 | 401/191 | ใช่ |
| 2..4 | D | 1/2 | 45/67 | 51/29 | ใช่ |
| 2..4 | D | 3/4 | 981/2331 | 1241/567 | ใช่ |
| 2..4 | O | 1/4 | 9801/15471 | 509/299 | ไม่ |
| 2..4 | O | 1/2 | 65/87 | 133/67 | ไม่ |
| 2..4 | O | 3/4 | 3753/5103 | 933/259 | ไม่ |
| 2..6 | D | 1/4 | 32427/38151 | 2121/367 | ใช่ |
| 2..6 | D | 1/2 | 139/167 | 113/71 | ใช่ |
| 2..6 | D | 3/4 | 11403/17127 | 4457/2703 | ใช่ |
| 2..6 | O | 1/4 | 11403/17127 | 4457/2703 | ไม่ |
| 2..6 | O | 1/2 | 139/167 | 113/71 | ไม่ |
| 2..6 | O | 3/4 | 32427/38151 | 2121/367 | ไม่ |

ทั้งหก D ผ่านสองเงื่อนไขได้ใน toy เมื่อ λ ถึงขอบที่กำหนด; O ทั้งหกไม่มี decisive majority แม้ coverage สูงขึ้น. ตัวอย่าง D c≤4 p=3/4, coverage≥90% ต้อง λ≥1241/567 ขณะที่ all-positive strict cutoff R228=83/567. การกำหนดเกณฑ์เปลี่ยน feasible set ไม่ใช่หลักฐานใหม่ ไม่ใช้ตรวจบุคคล/เจตนา อุปกรณ์ ไฟฟ้า หรือภพภูมิ.

[Machine packet](2027-01-01-r230-joint-majority-coverage.json) · `python research/integration/scm/verify_r230_joint_majority_coverage.py` · R231 compare variable threshold, toy only.
