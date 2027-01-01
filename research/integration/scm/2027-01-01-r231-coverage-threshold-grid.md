# SCM R231 — บันไดเกณฑ์ coverage 75/80/90/95% แบบสมมติ

Research-owner: Kanutsanan Pongpanna · B-SPECIAL SCM · 1 มกราคม 2570 ICT.

[ต่อ R230](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/fc185df4ed7d83ce39c47d012cdf47ddb2ccab4c/research/integration/scm/2027-01-01-r230-joint-majority-coverage.md) · [Hernán et al. selection bias](https://doi.org/10.1097/01.ede.0000135174.63482.43) · [ปัฏฐาน](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json) 27.1–29.1 เชิงหลักธรรม ไม่ใช่ตัวแปรฟิสิกส์. [จริยธรรม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d07787b011623dc0c023ef5d077d63b0963b283f/research/integration/OWNER_PARAMI_NONCOERCION_DIGNITY_2027-01-01.md).

R230 coverage=(n+λA)/(N+λA) เนื่องจาก audit ทุกแถว det≠0 ตามนิยาม toy. สำหรับ coverage≥u/v<1 ต้อง λ≥max(0,(uN−vn)/((v−u)A)). เปรียบเทียบ 4 เกณฑ์สมมติเท่านั้น.

| c | pattern | p | 75% | 80% | 90% | 95% | decisive majority ทุก λ≥0? |
|---|---|---|---|---|---|---|---|
| 2..4 | D | 1/4 | 0 | 51/191 | 401/191 | 1101/191 | ใช่ |
| 2..4 | D | 1/2 | 7/29 | 43/87 | 51/29 | 373/87 | ใช่ |
| 2..4 | D | 3/4 | 341/567 | 491/567 | 1241/567 | 2741/567 | ใช่ |
| 2..4 | O | 1/4 | 89/299 | 159/299 | 509/299 | 93/23 | ไม่ |
| 2..4 | O | 1/2 | 1/67 | 23/67 | 133/67 | 353/67 | ไม่ |
| 2..4 | O | 3/4 | 33/259 | 183/259 | 933/259 | 2433/259 | ไม่ |
| 2..6 | D | 1/4 | 0 | 0 | 2121/367 | 8481/367 | ใช่ |
| 2..6 | D | 1/2 | 0 | 0 | 113/71 | 393/71 | ใช่ |
| 2..6 | D | 3/4 | 641/2703 | 1277/2703 | 4457/2703 | 10817/2703 | ใช่ |
| 2..6 | O | 1/4 | 641/2703 | 1277/2703 | 4457/2703 | 10817/2703 | ไม่ |
| 2..6 | O | 1/2 | 0 | 0 | 113/71 | 393/71 | ไม่ |
| 2..6 | O | 3/4 | 0 | 0 | 2121/367 | 8481/367 | ไม่ |

เกณฑ์สูงขึ้นทำให้ λ ขั้นต่ำไม่ลดลง แต่ไม่สร้างหลักฐานเพิ่ม. D ทั้งหก decisive majority ทุก λ≥0 และ feasible สำหรับทั้งสี่ระดับ; O ไม่มี decisive majority แม้ coverage ผ่าน. ไม่ใช่ข้อกำหนดใช้กับคนจริง ไม่ตรวจจับเจตนาหรือภพภูมิ/อุปกรณ์.

[Machine packet](2027-01-01-r231-coverage-threshold-grid.json) · `python research/integration/scm/verify_r231_coverage_threshold_grid.py` · R232 compare all-row threshold jointly.
