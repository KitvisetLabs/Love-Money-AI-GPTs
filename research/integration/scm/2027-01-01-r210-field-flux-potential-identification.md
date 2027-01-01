# SCM R210 — สนามไฟฟ้า ฟลักซ์ ประจุสะสม และศักย์: ตัวแปรคนละชนิด

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT · B-SPECIAL SCM

ต่อยอด [พาหะประจุ R209](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/10b31be8628d91ce7a463b8da9459ae9488d4b81/research/integration/scm/2027-01-01-r209-charge-carrier-identification.md) และกรอบจิต เจตสิก รูปขันธ์ตาม [บาลี Nikkhepavāra 27.1–29.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json). ตัวบทจำแนกปัจจัย ไม่ระบุสนามไฟฟ้าหรือพาหะ. ในฟิสิกส์ ฟลักซ์สนามไฟฟ้าผ่านผิวปิด ∮E·dA = Q_enc/ε₀ ([OpenStax §6.2](https://openstax.org/books/university-physics-volume-2/pages/6-2-explaining-gausss-law)); สนาม ณ จุดเป็นผลรวมเชิงเวกเตอร์ ([§5.4](https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field)). จึงไม่อนุมานจาก Q_enc=0 ว่า E=0 ทุกจุด.

**คณิตศาสตร์ทฤษฎี (ไม่สร้างเครื่อง):** เลือกพิกัดไร้มิติ −1,+1, จุดประเมิน0; สัญลักษณ์หน่วยประจุ q, ระยะ a, k=1/(4πε₀) โดยไม่กำหนดค่าจริง. ตารางใช้ E/(kq/a²) และ V/(kq/a), ประจุหยุดนิ่งในแบบจำลอง.

| กรณี | Q_enc/q | ฟลักซ์ปรับหน่วย | ศักย์ที่0 | สนามทิศ x ที่0 | กระแส |
|---|---:|---:|---:|---:|---:|
| ไม่มีประจุ | 0 | 0 | 0 | 0 | 0 |
| + ที่−1, − ที่+1 | 0 | 0 | 0 | +2 | 0 |
| − ที่−1, + ที่+1 | 0 | 0 | 0 | −2 | 0 |

ศักย์ไฟฟ้ากลาง dipole หักล้าง แต่สนามมีทิศ ตามหลัก superposition และ [OpenStax §5.7](https://openstax.org/books/university-physics-volume-2/pages/5-7-electric-dipoles). กรณีอยู่กับที่มีกระแสศูนย์แต่สนามอาจไม่ศูนย์. ดังนั้นการรู้ประจุรวม/ฟลักซ์/ศักย์ ณ จุดไม่พอระบุสนามเวกเตอร์หรือการเคลื่อนของอิเล็กตรอน; และสนามเองไม่บอกต้นกำเนิดที่เป็นเอกลักษณ์โดยไม่มีขอบเขตและเงื่อนไขเพิ่ม. ไม่แปลงข้อสังเกตขนลุก พัดลม หลอดไฟ มือถือ หรือการเพ่งเป็นปริมาณไฟฟ้า. ยังไม่มีข้อมูลตรวจวัดที่ยืนยันเหตุเชื่อมโยง. ไม่ทดลองไฟบ้านหรืออุปกรณ์จริง. [Machine packet](2027-01-01-r210-field-flux-potential-identification.json) · `python research/integration/scm/verify_r210_field_flux_potential_identification.py`.
