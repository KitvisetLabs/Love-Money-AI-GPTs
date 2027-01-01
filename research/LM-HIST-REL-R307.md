# LM CORE R307 — ขอบเขตเศษปัดตามสมมติฐานเชิงบัญชี

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT.

ต่อ [R306](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/b8ae78d34053148aa8ea26ba8b8617291e9c4a8e/research/LM-HIST-REL-R306.md). กรมส่งเสริมการปกครองท้องถิ่น DLA ปีงบ2568 [PDF p114/พิมพ์109](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) และ [p116/พิมพ์111](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), SHA256 `eaec11b535af8632c81b01e14be46379fdf2c8e7b15ef87c4b01f6d04125c408`; ตรวจภาพ R224. หน่วยพิมพ์0.01m THB. ไม่ทราบวิธีปัดจริงหรือค่าก่อนปัด.

สมมติให้ทุกองค์ประกอบและยอดรวมมี error ภายใน ±1/2 หน่วยพิมพ์ และก่อนปัดยอดรวมเท่ากับผลรวมองค์ประกอบ. ถ้า r=sum(displayed components)−displayed total แล้ว r+Σe_i−e_total=0. จึง |r|≤2; ขอบ±2 ขึ้นกับกฎจัดการ tie ที่ไม่ทราบ. ตัวอย่าง witness อยู่ภายในช่วงแบบเข้ม ไม่ต้องใช้ tie.

| แถว | residual หน่วยพิมพ์ | e components (หน่วย 1/4) | e total (หน่วย 1/4) |
|---|---:|---|---:|
| 24 | 0 | 0, 0, 0 | 0 |
| 110 | 1 | -1, -1, -1 | 1 |
| 111 | 0 | 0, 0, 0 | 0 |
| 112 | 0 | 0, 0, 0 | 0 |
| 113 | 0 | 0, 0, 0 | 0 |
| 114 | 0 | 0, 0, 0 | 0 |

แถว110 r=1 มีตัวอย่าง e_components=-.25 ทั้งสาม และ e_total=+.25 ทำให้ยอดสมการตรง; แถวอื่น witness ศูนย์. นี่เป็น **ตัวอย่างความเป็นไปได้ตามสมมติฐาน** ไม่ใช่ค่าก่อนปัดจริง, ไม่แก้ยอดรายงาน และไม่อนุมานผู้รับเงิน/ความผิดพลาด/เงินก่อสร้าง. [กรอบศักดิ์ศรี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md) ไม่กล่าวหาโดยไม่มีหลักฐาน.

[Machine packet](datasets/LM-HIST-REL-R307.json) · `python research/verify_lm_hist_rel_r307.py` · R308 conditional aggregate bound.
