# SCM R212 — พลังงานสนาม ทิศการส่งผ่าน และความหมายของสัญญาณต้องแยกกัน

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT · B-SPECIAL SCM

ต่อยอด [R211 สนามและอนุพันธ์](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/aa7678aab26cc11f4555657ec11cb09b301a3c4d/research/integration/scm/2027-01-01-r211-field-local-derivative-identification.md) และ [ปัฏฐาน บาลี27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) ใช้จิต เจตสิก รูปขันธ์ตามบริบทข้อความ ไม่ถือว่าความตั้งใจมีหน่วยพลังงานหรือผลิตสนาม. ตาม [OpenStax §16.3 Energy Carried by Electromagnetic Waves](https://openstax.org/books/university-physics-volume-2/pages/16-3-energy-carried-by-electromagnetic-waves) พลังงานสนามในสุญญากาศ u=ε₀|E|²/2+|B|²/(2μ₀), ฟลักซ์พลังงาน S=E×B/μ₀. ทิศของ S ต้องอาศัยเวกเตอร์ทั้งสอง; ขนาดสนามเดียวไม่ระบุทิศ.

**ตัวอย่างไร้มิติทางคณิตศาสตร์** ให้ E'=E/Eref, B'=cB/Eref, u'=u/(ε₀Eref²), S'=S/(ε₀cEref²) โดยไม่กำหนดค่าจริง. เปรียบเทียบค่าที่จุดและช่วงเวลาหนึ่งของคลื่นสุญญากาศสมมติสองทิศ และสนามคงที่แบบ B=0:

| กรณี | E' | B' | u' | S' |
|---|---|---|---:|---|
| คลื่น +x | (0,1,0) | (0,0,1) | 1 | (1,0,0) |
| คลื่น −x | (0,1,0) | (0,0,−1) | 1 | (−1,0,0) |
| static B=0 | (0,1,0) | (0,0,0) | 1/2 | (0,0,0) |

สองคลื่นมีค่า E และความหนาแน่นพลังงานเดียวกัน แต่ทิศพลังงานต่างกัน ส่วนสนามคงที่อาจมีพลังงานสะสมแต่ไม่มีฟลักซ์ในแบบสมมตินี้. ไม่สรุปความเป็นแหล่งเดียวหรือการส่งข้อความจากค่าพลังงานเพียงค่าเดียว; ต้องแยกระบบข้อมูล ตำแหน่ง เวลา และการตีความ. ข้อสังเกตเจ้าของเรื่องพัดลม ไฟ โทรศัพท์และขนลุกยังไม่มีการวัดที่ระบุสนาม พลังงานหรือสัญญาณจริง. ไม่ทดสอบกับคน อุปกรณ์ หรือไฟบ้าน และไม่อ้างจิตหรือวิญญาณเป็นต้นเหตุ. [Machine packet](2027-01-01-r212-energy-density-flux-meaning-boundary.json) · `python research/integration/scm/verify_r212_energy_density_flux_meaning_boundary.py`.
