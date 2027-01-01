# SCM R232 — all-row majority และ coverage ภายใต้ตัวหารเดียวกันแบบสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R231](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/03a25ecb608d396d910522a3d9025ddc0b084fa2/research/integration/scm/2027-01-01-r231-coverage-threshold-grid.md); [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) เชิงหลักธรรม; [Hernán et al.](https://doi.org/10.1097/01.ede.0000135174.63482.43) selection bias; [กรอบศักดิ์ศรี](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

R231 coverage≥u/v ต้อง λ≥L=max(0,(uN−vn)/((v−u)A)); R228 all-row majority ต้อง C+Dλ>0. ทดสอบที่ L ซึ่งเป็นขอบขั้นต่ำของ coverage. 

| c | pattern | p | C | D | L75% | L80% | L90% | L95% | all-majority ที่ทุก L? |
|---|---|---|---:|---:|---|---|---|---|---|
| 2..4 | D | 1/4 | 10773 | 15471 | 0 | 51/191 | 401/191 | 1101/191 | ใช่ |
| 2..4 | D | 1/2 | 13 | 87 | 7/29 | 43/87 | 51/29 | 373/87 | ใช่ |
| 2..4 | D | 3/4 | -747 | 5103 | 341/567 | 491/567 | 1241/567 | 2741/567 | ใช่ |
| 2..4 | O | 1/4 | -13365 | -24219 | 89/299 | 159/299 | 509/299 | 93/23 | ไม่ |
| 2..4 | O | 1/2 | -77 | -67 | 1/67 | 23/67 | 133/67 | 353/67 | ไม่ |
| 2..4 | O | 3/4 | -4725 | -2331 | 33/259 | 183/259 | 933/259 | 2433/259 | ไม่ |
| 2..6 | D | 1/4 | 24381 | 3303 | 0 | 0 | 2121/367 | 8481/367 | ใช่ |
| 2..6 | D | 1/2 | 93 | 71 | 0 | 0 | 113/71 | 393/71 | ใช่ |
| 2..6 | D | 3/4 | 3357 | 24327 | 641/2703 | 1277/2703 | 4457/2703 | 10817/2703 | ใช่ |
| 2..6 | O | 1/4 | -14805 | -24327 | 641/2703 | 1277/2703 | 4457/2703 | 10817/2703 | ไม่ |
| 2..6 | O | 1/2 | -149 | -71 | 0 | 0 | 113/71 | 393/71 | ไม่ |
| 2..6 | O | 3/4 | -35829 | -3303 | 0 | 0 | 2121/367 | 8481/367 | ไม่ |

D ทั้งหกมี all-majority ณ coverage threshold ที่ตรวจทั้งสี่; O ทั้งหกไม่มี all-majority สำหรับ λ≥0. D c≤4 p3/4 all-row strict threshold83/567 แต่ coverage75% ต้อง341/567 จึงผ่านทั้งสอง ณ L. ข้อสรุปเกี่ยวกับ toy กำหนดไว้ ไม่ใช่หลักฐานใหม่ ไม่ตรวจอุปกรณ์/บุคคล/ภพภูมิหรือเจตนา; ให้รายงาน coverage และ all-row denominator เสมอ.

[Machine packet](2027-01-01-r232-all-row-coverage.json) · `python research/integration/scm/verify_r232_all_row_coverage.py` · R233 finite weight budget feasibility.
