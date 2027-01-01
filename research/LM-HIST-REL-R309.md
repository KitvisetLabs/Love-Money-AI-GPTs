# LM CORE R309 — ขอบเขตอัตราส่วนองค์ประกอบภายใต้การปัดเศษสมมติ

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT.

[ต่อ R308](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/03a25ecb608d396d910522a3d9025ddc0b084fa2/research/LM-HIST-REL-R308.md) DLA รายได้ปีงบ2568 [PDF p114/พิมพ์109](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=114) และ [p116/พิมพ์111](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf#page=116), SHA256 `eaec11b535af8632c81b01e14be46379fdf2c8e7b15ef87c4b01f6d04125c408` verified source visual R224.

ให้ x คือ error ของ component เดียว, t คือ error ยอดรวม, r คือ residual พิมพ์. จาก t−r−x∈[-1,1] และ x,t∈[-.5,.5] หน่วย0.01m: แถว r=0 เป็น square; แถว110 r=1 ต้อง t≥x. อัตราส่วน component/total <1 จึง minimum ที่ x=-.5,t=.5 ทุกแถว; maximum ที่ x=.5 ทุกแถว t=-.5 สำหรับ r=0 และ t=.5 สำหรับ r=1 (เมื่อ t=x การเพิ่มทั้งคู่ยังเพิ่มอัตราส่วน). ค่าขอบอาจพึ่ง tie ไม่ยืนยันว่าเกิดขึ้นจริง.

| ขอบเขต | component | minimum % | maximum % |
|---|---|---:|---:|
| fiveSAO | จัดเก็บเอง | 0.874079 | 0.894989 |
| fiveSAO | รัฐจัดสรร | 44.690128 | 44.718317 |
| fiveSAO | อุดหนุน | 54.398422 | 54.428224 |
| six | จัดเก็บเอง | 2.145376 | 2.165322 |
| six | รัฐจัดสรร | 42.953239 | 42.979849 |
| six | อุดหนุน | 54.865465 | 54.894020 |

แต่ละขอบคำนวณแยก component จึงไม่ถือว่าทุก maximum เกิดพร้อมกัน. เป็นขอบเขต conditional closed envelope ไม่ใช่ค่าก่อนปัดหรือการประเมินเงินบุคคล/สิทธิ/เงินจุฬามณี. ไม่รวมพื้นที่ อบจ. ซ้อน. [หลักศักดิ์ศรี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

[Machine packet](datasets/LM-HIST-REL-R309.json) · `python research/verify_lm_hist_rel_r309.py` · R310 conditional simple mean bounds.
