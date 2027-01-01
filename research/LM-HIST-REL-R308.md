# LM CORE R308 — ขอบเขตการปัดเศษรวมแบบสมมติ

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT.

[ต่อ R307](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc185df4ed7d83ce39c47d012cdf47ddb2ccab4c/research/LM-HIST-REL-R307.md) กรมส่งเสริมการปกครองท้องถิ่น DLA รายได้ปีงบ 2568 [PDF p114/พิมพ์109](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114), [p116/พิมพ์111](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116); SHA256 `eaec11b535af8632c81b01e14be46379fdf2c8e7b15ef87c4b01f6d04125c408`, verified visual R224. หน่วย0.01m THB; ไม่ทราบกฎปัดเศษจริง.

หกแถวพิมพ์ aggregate660/13157/16805/30621 หน่วยร้อยละล้านบาท (จัดเก็บเอง/รัฐจัดสรร/อุดหนุน/รวม), ส่วนประกอบรวมมากกว่ายอดพิมพ์1 หน่วย. ภายใต้สมมติฐานทุก error อยู่ [-0.5,+0.5] และยอดจริงก่อนปัดเท่าผลรวม: ให้ยอดรวมรายแถว error t และ residual r, เลือก e_i=(t−r)/3 ทั้งสาม. แถว r=0 หรือ1 ต่างมี t ทุกค่าภายใน [-.5,.5] ที่สอดคล้องกับอสมการ; กรณี r=1 และ t=-.5 ต้อง tie ทั้งสาม จึงไม่ยืนยันว่าเกิดได้จริงตามกฎที่ไม่ทราบ.

- ผลรวม error ของยอดพิมพ์หกแถว T อยู่ใน closed outer [-3,3] หน่วย, ยอดจริงสมมติอยู่ 306.18–306.24m THB.
- ผลรวม error ของส่วนประกอบทั้งหมด = T−1 อยู่ใน [-4,2] หน่วย. จุดภายในใช้ witness ไม่ต้อง tie; ไม่อ้างค่าขอบเป็นค่าจริง.
- แต่ละ component aggregate error อยู่ใน [-3,3] แยกกัน ไม่ใช่ว่าค่าขอบทุกองค์ประกอบเกิดพร้อมกันได้.

นี่คือ **conditional envelope** ไม่ใช่การประมาณค่าก่อนปัดหรือกล่าวหาความคลาดเคลื่อน. ไม่รวม อบจ. ซ้อนเขต, ไม่สรุปการจ่ายเงินจริงให้บุคคลหรือจุฬามณี. [กรอบศักดิ์ศรี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

[Machine packet](datasets/LM-HIST-REL-R308.json) · `python research/verify_lm_hist_rel_r308.py` · R309 conditional component share bounds.
