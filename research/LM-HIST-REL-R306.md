# LM CORE R306 — ค่าเฉลี่ยองค์ประกอบรายได้และน้ำหนักยอดพิมพ์

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT.

[ต่อ R305](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/e28347bc2add0ed67efe0dc9fc6cced1952d1a1f/research/LM-HIST-REL-R305.md) กรมส่งเสริมการปกครองท้องถิ่น (DLA) ปีงบ 2568 [PDF p114/พิมพ์109](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) และ [p116/พิมพ์111](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116) SHA256 `eaec11b535af8632c81b01e14be46379fdf2c8e7b15ef87c4b01f6d04125c408`, ตรวจภาพ R224. ตัวหารยอดรายได้พิมพ์ มิใช่ข้อมูลไม่ปัดเศษ.

| ขอบเขต | ตัวถ่วง | จัดเก็บเอง % | รัฐจัดสรร % | อุดหนุน % |
|---|---|---:|---:|---:|
| fiveSAO | องค์กรเท่ากัน | 0.855081 | 44.817764 | 54.330760 |
| fiveSAO | ยอดรายได้พิมพ์ | 0.884551 | 44.705150 | 54.414452 |
| fiveSAO | ต่างจุดร้อยละ (แรก−หลัง) | -0.029471 | 0.112615 | -0.083692 |
| six | องค์กรเท่ากัน | 1.851537 | 43.443025 | 54.708442 |
| six | ยอดรายได้พิมพ์ | 2.155384 | 42.967245 | 54.880637 |
| six | ต่างจุดร้อยละ (แรก−หลัง) | -0.303847 | 0.475781 | -0.172196 |

ผลรวมส่วนประกอบมากกว่ายอดรายได้พิมพ์ 0.01m ทั้งสอง scope เนื่องจากแถว110; เก็บ residual ตามพิมพ์ ไม่แก้ให้รวม100%. การเฉลี่ยรายองค์กรให้แต่ละองค์กรน้ำหนักเท่ากัน ขณะที่อัตราส่วนถ่วงยอดรายได้มิได้ให้น้ำหนักประชาชนหรือขนาดพื้นที่. หกแถวไม่ใช่ตัวอย่างสุ่มหรือทั้งพื้นที่รวม อบจ. ไม่สรุปเงินรับบุคคล/เงินก่อสร้างจุฬามณี/ผลเชิงนโยบาย. [หลักศักดิ์ศรีและไม่ครอบงำ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md) แยกเป็นจริยธรรม.

[Machine packet](datasets/LM-HIST-REL-R306.json) · `python research/verify_lm_hist_rel_r306.py` · R307 rounding residual bounds (conditional).
