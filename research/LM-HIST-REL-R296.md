# LM CORE R296 — นิยามข้อมูลการคลังและรุ่นแหล่งข้อมูล

Research-owner: Kanutsanan Pongpanna · 1 มกราคม 2570 ICT

ต่อจาก [R295](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/d3cabb0b96578c5ee4a15fb7ae4b63d326902942/research/LM-HIST-REL-R295.md) และ FPO R285–290. [นิยาม FPO FIT_D118](https://www.fpo.go.th/main/getattachment/45f3640d-2bd4-41b1-b74b-72e0fcbdf0c9/4928.aspx#page=1) มีความถี่รายปีและกำหนดเผยแพร่วันทำการสุดท้ายของไตรมาสถัดไป; การปรับตามแหล่งข้อมูลทำร่วมกับข้อมูลปัจจุบัน. คำอธิบายมีทั้งการเปลี่ยนเงินฝากสุทธิในระบบธนาคารและดุลรายได้หักรายจ่าย. สองแนวคิดไม่ควรถือเป็นยอดเดียวกันโดยอัตโนมัติ.

ตรวจ [รายการ DGA](https://data.go.th/organization/dla?groups=government) ซึ่งระบุ FY2560–68 แต่ลิงก์ลงรายละเอียดไปหน้าเก่า [รายได้ FY65](https://data.go.th/dataset/256511) และ [รายได้จัดเก็บเอง FY60–65](https://data.go.th/dataset/2560-2565) ทั้งสอง metadata 9 ม.ค.2567 และไม่ระบุ license. พบ [DLA ต้นทางโดยตรง](https://opendata.dla.go.th/en/dataset/localincome) แสดง9 ปี (60–68), 8 XLS รายปี60–67 และ PDF ชื่อปี68; [วิเคราะห์รายได้ต้นทาง](https://opendata.dla.go.th/en/dataset/revenue) แสดงหน้าต่าง 60–65,61–66,63–68 ซึ่งซ้อนกัน ไม่ใช่ชุดรวมที่นำมาบวก. Catalog ต้นทางแสดง Open Data Common แต่ไม่ขยายสิทธิ์ไปยังสำเนาเก่าหรือทึกทักรุ่นอนุญาต.

[PDF resource FY68](https://opendata.dla.go.th/en/dataset/localincome/resource/23cecb0f-5bad-44a6-be48-656c58cd915c) ระบุช่วง63–68 (6 ปี) ต่างจากชื่อไฟล์ปีเดียว; metadata ระบุวันปรับเนื้อหา1 มิ.ย.2569, วันกำหนดเผยแพร่1 ก.ค., สร้าง resource13 ส.ค.; ห่างกัน30/43 วัน และ catalog ปรับ21 ต.ค. (อีก69 วัน). วันที่เหล่านี้ไม่ใช่เวลาจริงของธุรกรรม. ไม่ระบุหน่วยเงินใน resource metadata; catalog กว้างระบุหน่วยแห่ง จึงต้องอ่านหัวตารางจริงก่อนคำนวณ. [PDF ต้นทาง](https://opendata.dla.go.th/dataset/e865f164-6484-47e2-a3b4-62d17eb6f8e3/resource/23cecb0f-5bad-44a6-be48-656c58cd915c/download/untitled.pdf) และ [PDF การวิเคราะห์](https://opendata.dla.go.th/dataset/a206b3c4-e669-47eb-93a4-7b869855c970/resource/554f2fab-3091-45a3-a596-35dd5a502919/download/untitled.pdf) ถูกบล็อกในการเปิดครั้งนี้ จึงไม่เผยแพร่ตัวเลขที่ยังไม่เห็นและไม่แปลว่าไฟล์ว่าง.

**ขั้นถัดไป:** ติดตามไฟล์ต้นทางและ scope หน่วยงาน/หน่วยเงิน/รอบบัญชี/ใบอนุญาต; เทียบ FPO ที่ใช้ยอดเงินฝากกับชุดรายได้ ไม่อ้างเหตุของยอดต่างจนจับคู่จริง.

[Machine packet](datasets/LM-HIST-REL-R296.json).
