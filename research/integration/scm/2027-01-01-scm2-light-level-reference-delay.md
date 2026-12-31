# SCM-2 | เมื่อระดับสัญญาณเปลี่ยน เวลาของช่องแสงอ้างอิงยังเชื่อถือได้แค่ไหน

1 มกราคม 2570 · Kanutsanan Pongpanna · E0/E1 · การคำนวณจากข้อมูลสังเคราะห์

**ข้อเสนอสำหรับกล้องทดลอง** บันทึกระดับสัญญาณของช่องอ้างอิงพร้อมเวลาข้ามเกณฑ์และเวลาเปิดรับแสงของแถวที่ใช้ตัดสิน เก็บข้อมูลสอบเทียบแยกจากข้อมูลทดสอบ การตรวจด้วยพัลส์อ้างอิงก่อนและหลังชุดอาจพลาดความหน่วงที่เปลี่ยนเพียงช่วงสั้น ๆ ระหว่างสองครั้ง

## ที่มาของโจทย์และลำดับงาน

- ก่อนทดสอบอ่าน [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) และ [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) พร้อม [handoff R179](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/CURRENT_RESEARCH_HANDOFF.json) blob `aa5e2ac24427b0f575f7e74b80572e6d73ad4169` ที่ Love-Money-AI-GPTs `f250cc45f0bb9e73deb3baffc04b8a0950f56222`
- ตรวจโฟลเดอร์และประวัติ commit ด้วย ลำดับผลงานเฉพาะสายจากเก่าไปใหม่คือ [SCM-2 เวลาเปิดรับแสงรายแถว](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/research/integration/scm/2026-12-31-scm2-row-timing-reference-light.md) 34715441 → [SCM-3 การหายตามคะแนน](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/research/integration/scm/2026-12-31-scm3-unequal-copies-selective-loss.md) 75b88dbb → [SCM-1 ข้อมูลขาดและสิ่งรบกวนร่วม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f250cc45f0bb9e73deb3baffc04b8a0950f56222/research/integration/scm/2026-12-31-scm1-burst-loss-common-interference.md) 110e8701 จึงทำ SCM-2 ก่อน งานเดิมใช้ความคลาดของนาฬิกา รอบนี้แยกการหน่วงตามระดับสัญญาณออกจากความคลาดนั้น
- UQPU `ef493ace0c3220ca5443b438022129f3857e3ba8` ตรวจ [บันทึก SCM R179](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/ef493ace0c3220ca5443b438022129f3857e3ba8/docs/SCM_GATE002_GROUP_COUNT_LINEAGE_2026-12-31.md) และ [ข้อมูลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/ef493ace0c3220ca5443b438022129f3857e3ba8/benchmarks/results/scm-gate002-group-count-lineage-2026-12-31.json) ตรงกับ blob ใน handoff นับผลตรวจที่มาของยอดกลุ่มข้อมูลได้ 992 กรณี ผ่าน 64 พัก 928 รวม count-lineage-hold 64 เป็นการตรวจข้อมูลสังเคราะห์คนละชุดกับกล้อง นำแนวคิดตรวจป้ายกับที่มามาใช้ในฉากสลับระดับสัญญาณ

- ระหว่างตรวจซ้ำก่อน commit ตรวจ [UQPU R180](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/e8ef742d62f44dfd1a6d91364a6121cf0e10f76f/docs/SCM_GATE002_GROUP_COUNT_EXPECTED_2026-12-31.md) ที่ `e8ef742d62f44dfd1a6d91364a6121cf0e10f76f` เพิ่ม นับ [ผลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/e8ef742d62f44dfd1a6d91364a6121cf0e10f76f/benchmarks/results/scm-gate002-group-count-expected-2026-12-31.json) ได้ 1,056 รายการ ผ่าน 64 พัก 992 เป็นการตรวจยอดที่คาดไว้และที่มาของข้อมูล ไม่มีผลวัดทางแสง

## แยกพระอภิธรรม การตีความ และหลักการวัด

- พระอภิธรรมปิฎก ธรรมสังคณีปกรณ์ เล่ม 34 ฉบับไทยออนไลน์ 84000 [ตอนวิญญาณ ๕ ที่เป็นกุศลวิบาก](https://84000.org/tipitaka/read/v.php?A=3023&B=34&Z=3314) กล่าวถึงจักขุวิญญาณที่มีรูปเป็นอารมณ์ [ข้อ 341](https://84000.org/tipitaka/read/byitem.php?book=34&item=341&items=1&pagebreak=0&preline=0) กล่าวถึงสัญญาในแง่การจำที่สัมพันธ์กับสัมผัสทางตา ตรวจข้อความจากดัชนี 1 ม.ค. 2570 เปิดหน้าเต็มไม่ได้ จึงรอตรวจบริบทฉบับเต็มซ้ำ [กรอบโลกาธิบดีเล่ม 2](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) ใช้เป็นบริบทคำถามเรื่องภพภูมิ
- **การตีความของผู้วิจัย** เมื่อเราเห็นจุดสว่างและจำแนกว่าเกิดพร้อมแสงภายนอก ความพร้อมกันนั้นขึ้นกับเวลาตอบสนองของเครื่องมืออย่างไร สมการต่อไปนี้เป็นสมมติฐานทางวิศวกรรม ไม่ได้เทียบการรับรู้กับวงจรโดยตรง
- **แหล่งปฐมภูมิภายนอก** [Xie และคณะ, Sensors 21, 4681 (2021) §2.4 รูป 5](https://www.mdpi.com/1424-8220/21/14/4681) อธิบายว่าที่เกณฑ์คงที่ พัลส์รูปร่างเดียวกันที่เริ่มพร้อมกันแต่มีแอมพลิจูดสูงกว่าจะข้ามเกณฑ์เร็วกว่า งานนั้นศึกษาเครื่องตรวจ TOF-PET ใช้เฉพาะหลักการข้ามเกณฑ์ ไม่มีการนำค่าทดลองของเขามาแทนค่าของกล้อง

## สมมติฐานและวิธีทดสอบ

H0 ปิดไฟเป้าหมายทั้งสองเฟรม การเตือนในชุดนี้เป็นบวกลวง ชุดบวกเปิดไฟเป้าหมายธรรมดา ใช้พิกเซลที่กำหนดล่วงหน้าของแถว r=0…3 ในสองเฟรม แถวเดียวกันรับแสงช่วง [r,r+4) ms เทียบกับต้นเฟรมแต่ละเฟรม ต้องสว่าง ≥19 หน่วยดิจิทัลทั้งคู่ ใช้ช่วงเวลาเต็ม 1 ms ตัวเลขทั้งหมดสมมติ ไม่ใช่สเปกหรือผลสอบเทียบอุปกรณ์

**ช่องอ้างอิง** แสงวาบเกิดที่เวลา t สมมติว่าพัลส์ไฟฟ้าขาขึ้นที่เวลา k หลังแสงวาบมีค่า a·k จุดข้ามเกณฑ์ 6 จึงหน่วง d(a)=ceil(6/a) ms ใช้ a=2,3,6 หน่วยสัญญาณต่อ ms เป็นตัวแทนระดับแสงที่ช่องอ้างอิง ไม่ได้วัดความสว่างของฉากจากพิกเซลกล้อง เวลาในบันทึก T=t+d(a)+e+δ โดย e=−1,0,1 ms แยกกันต่อเฟรม และ δ เป็นความหน่วงเพิ่มที่จงใจใส่เพื่อทดสอบข้อจำกัด

**สอบเทียบแยก** ก่อนสร้างฉากทดสอบ ใช้พัลส์ที่เวลา 20 ms ในระเบียนสอบเทียบแยก 9 กรณี ครบทุก a,e โดย δ=0 บันทึก T−20 ได้ชุด {2,3,4}, {1,2,3}, {0,1,2} ms ตามลำดับ แล้วตรึงชุดเหล่านี้ ตัวสร้างข้อมูลใช้สมการเดียวกันทั้งสอบเทียบและทดสอบ จึงเป็นการตรวจตรรกะภายใน ไม่มีการพิสูจน์ว่ารูปคลื่นจริงเป็นเส้นตรง

| วิธี | เวลาหน่วงที่ยอมรับเพื่อย้อนจาก T ไปหา t |
|---|---|
| D | ใช้เพียง −1,0,1 ms ตามวิธีแยกเฟรมรอบก่อน |
| P | รวมทุกระดับได้ 0…4 ms |
| L | ใช้เฉพาะชุดของระดับที่บันทึก หากไม่รู้ระดับให้งด |
| Q | แบบ L และตรวจพัลส์ก่อนชุด |
| B | แบบ L และตรวจพัลส์ก่อนกับหลังชุด |

พัลส์ตรวจที่เวลา 40 และ 100 ms เป็นจุดอ้างอิงแยกที่คร่อมชุดทดสอบ ใช้ a=3, e=0 หากหน่วงนอก {1,2,3} ให้พักคู่ภาพที่ถึงเกณฑ์ทั้งชุด วิธี B ต้องรอผลหลังชุดจึงตัดสินได้

**กฎตัดสิน** ให้ N เมื่อพิกเซลไม่ถึงเกณฑ์ หากข้อมูลอ้างอิงหายหรือพัลส์ตรวจที่กำหนดไม่ผ่าน ให้ H งดตัดสิน รายการว่างที่บันทึกครบคือไม่พบแสงอ้างอิง พิจารณาทุกคู่เวลาที่เป็นไปได้ ถ้าทุกคู่มีแสงอ้างอิงทับช่วงรับแสงอย่างน้อยหนึ่งเฟรมให้ V ระงับเตือน ถ้าไม่มีคู่ใดทับให้ A เตือน นอกนั้น H การระงับเป็นการคัดความเสี่ยง ยังระบุสาเหตุของแสงไม่ได้ ตัวให้คะแนนไม่รับชื่อฉาก ผู้สร้างรู้กฎ ยังไม่มีการปิดบังอิสระ

## ผลคำนวณ

ชุดหลักใช้พิกเซล (19,19) เท่ากันทุกฉากเพื่อบังคับให้การจำแนกอาศัยช่องอ้างอิง ในแต่ละเฟรมมี 4 เวลาวาบ × 3 ระดับ × 3 ค่าคลาด รวม 36 ตัวเลือก สองเฟรมและ 4 แถวได้ 4×36²=5,184 คู่ต่อฉาก ให้น้ำหนักแต่ละกรณีเท่ากัน ตัวเลขต่อช่องคือ **เตือน A / งด H** ที่เหลือเป็น V ทั้งหมด

| ฉาก | D | P | L | Q | B |
|---|---:|---:|---:|---:|---:|
| flash | 400/2516 | 0/5184 | 0/1296 | 0/1296 | 0/1296 |
| outside | 1296/1840 | 256/4928 | 1296/3888 | 1296/3888 | 1296/3888 |
| swap | 400/2516 | 0/5184 | 144/2160 | 144/2160 | 144/2160 |
| shift | 2704/2196 | 64/5120 | 324/2592 | 0/5184 | 0/5184 |
| after | 2704/2196 | 64/5120 | 324/2592 | 324/2592 | 0/5184 |
| brief | 2704/2196 | 64/5120 | 324/2592 | 324/2592 | 324/2592 |

- **flash** ปิดเป้าหมาย วาบรบกวนที่ t−r ใน {0,1,2,3} ทั้งสองเฟรม เมื่อ δ=0 และป้ายถูกต้อง D เตือนผิด 400 จาก 5,184 คู่ทั้งหมด หรือ 400 จาก 2,668 คู่ที่ตัดสินได้ L ระงับ 3,888 คู่ งด 1,296 และไม่เตือนผิดในคู่ที่ตัดสินได้ P งดทุกคู่จึงไม่มีอัตราบวกลวงให้ประมาณ
- **ตรวจมือ** สำหรับ L เวลาย้อนทุกค่าตกในช่วงรับแสงเมื่อ (t−r)+e เท่ากับ 1 หรือ 2 มี 18 จาก 36 ตัวเลือกต่อเฟรม จึงระงับ 4×(36²−18²)=3,888 คู่ สำหรับ D เวลาย้อนทุกค่าหลุดช่วงเมื่อ T−r ≥5 มี 6,3,1 ตัวเลือกที่ระดับ 2,3,6 ตามลำดับ จึงเตือนผิด 4×10²=400 คู่
- **outside** เปิดเป้าหมาย มีแสงอื่นอยู่นอกช่วงที่ t−r ใน {−2,−1,4,5} วิธี L ระงับผิดศูนย์คู่ แต่เตือนถูกเพียง 1,296/5,184 หรือ 25% งดอีก 75% การไม่เตือนผิดใน flash จึงยังไม่พอสำหรับกล่าวว่าระบบใช้งานจริงได้
- **swap** เหมือน flash แต่สลับป้าย 2 กับ 6 โดยคงเวลาวัดเดิม L ยังเตือนผิด 144 คู่ พัลส์ตรวจระดับกลางทั้งสองครั้งไม่พบข้อผิดพลาดนี้
- **shift, after, brief** เหมือน flash เพิ่ม δ=2 ms ตลอดชุดภาพ ความต่างอยู่ที่ช่วงเวลาที่พัลส์ตรวจเจอความผิดปกติ โดย shift หน่วงทั้งก่อนและหลัง, after เริ่มหน่วงหลังตรวจแรกและคงอยู่ถึงการตรวจหลัง, brief หน่วงเฉพาะระหว่างการตรวจสองครั้ง ใน brief วิธี B จึงยังเตือนผิด 324/5,184 คู่ (6.25% ของทั้งหมด หรือ 12.5% ของ 2,592 คู่ที่ตัดสินได้) ใน after วิธี B งดทั้งชุด การงดทั้งหมดไม่ใช่การยืนยันว่าแยกแสงรบกวนได้

### ตัวควบคุมและผลลบเพิ่มเติม

- dark ใช้พิกเซล x,y จาก 0…19 ครบทุกคู่ต่อแถว ช่องอ้างอิงว่าง ทุกวิธีเตือนผิด 4/1,600 คู่ ชุดบวก lamp เพิ่ม 15 ทั้งสองค่า เตือน 1,024/1,600 คู่ ตรงกับ 4×16²
- blind แสงสะท้อนที่ช่องอ้างอิงมองไม่เห็น กับ steady ไฟเป้าหมายให้ข้อมูลเหมือนกันทุกค่า ทั้งสองเตือน 4/4 คู่ ส่วน glint แสงสะท้อนซ้ำที่ r+1 ทั้งสองเฟรมและ leak แสงเป้าหมายรั่วเข้าช่องอ้างอิงที่เวลาเดียวกัน ใช้ a=3 และ e=0 ทั้งคู่ L ระงับทั้งหมด รวมถึงไฟเป้าหมายด้วย missing ไม่มีบันทึกจึงงดทั้งหมด
- ผลเป็นการแจกแจงครบตามเงื่อนไข 13 ฉาก 5 วิธี ไม่มีการเลือกค่า p หรือประมาณช่วงความเชื่อมั่นของกล้องจากชุดจำลอง สัดส่วนข้างต้นขึ้นกับกริดที่เลือก ไม่มีรูปคลื่นจริง ฝุ่น ความร้อน ความอิ่มตัว หรือข้อมูลจากบุคคล

## ทำซ้ำ

ใช้ Python 3.12.16 มาตรฐานที่รากคลัง เปิด assertions โปรแกรมตรวจการตัดสิน D,P,L ซ้ำด้วยการแจกแจงคู่เวลาโดยตรง และตรวจคู่ฉากที่แยกไม่ได้

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2027-01-01-scm2-light-level-reference-delay.md | sed '1d;$d' | python3 -
```

```python
from collections import Counter
from itertools import product

levels = (2,3,6)
jitter = (-1,0,1)
# Reference-channel ramp in arbitrary units. The optical flash is instantaneous.
def stamp(t,a,e,drift=0):
    delay = next(k for k in range(1,8) if a*k >= 6)
    return t+delay+e+drift

# Separate tagged calibration pulses, no scene data.
cal = {a:tuple(stamp(20,a,e)-20 for e in jitter) for a in levels}
assert cal == {2:(2,3,4),3:(1,2,3),6:(0,1,2)}
pool = tuple(sorted(set().union(*cal.values())))
rules = ('D','P','L','Q','B')

def score(pixels,r,ref,rule,check):
    if min(pixels)<19:
        return 'N'
    if ref is None or (rule=='Q' and not check[0]) or (rule=='B' and not all(check)):
        return 'H'
    if not ref:
        return 'A'
    windows = []
    for t,a in ref:
        delays = jitter if rule=='D' else pool if rule=='P' else cal.get(a)
        if delays is None:
            return 'H'
        windows.append([r<=t-d<r+4 for d in delays])
    # One overlap in either frame vetoes the pair.
    if any(all(w) for w in windows):
        return 'V'
    if not any(any(w) for w in windows):
        return 'A'
    return 'H'

def trials(name):
    drift = 2 if name in ('shift','after','brief') else 0
    # A separate post-calibration check at one level, before test frames.
    before = stamp(40,3,0,drift if name=='shift' else 0)-40 in cal[3]
    end = stamp(100,3,0,drift if name!='brief' else 0)-100 in cal[3]
    check = (before,end)
    for r in range(4):
        if name in ('dark','lamp'):
            for x,y in product(range(20),repeat=2):
                b = 15 if name=='lamp' else 0
                yield (x+b,y+b),r,(),check
        elif name in ('blind','steady','missing','glint','leak'):
            ref = None if name=='missing' else ()
            if name in ('glint','leak'):
                ref = ((stamp(r+1,3,0),3),)*2
            yield (19,19),r,ref,check
        else:
            offsets = (-2,-1,4,5) if name=='outside' else range(4)
            events = []
            for j,a,e in product(offsets,levels,jitter):
                label = 8-a if name=='swap' and a!=3 else a
                events.append((stamp(r+j,a,e,drift),label))
            for ref in product(events,repeat=2):
                yield (19,19),r,ref,check

def run(name):
    tally = [Counter() for rule in rules]
    n = 0
    for pixels,r,ref,check in trials(name):
        n += 1
        for rule,c in zip(rules,tally):
            s = score(pixels,r,ref,rule,check)
            c[s] += 1
            # Cross-check by explicitly enumerating possible true time pairs.
            if ref and rule in ('D','P','L'):
                opts = [jitter if rule=='D' else pool if rule=='P' else cal[a]
                        for t,a in ref]
                outcomes = {any(0<=t-r-d<=3 for (t,a),d in zip(ref,ds))
                            for ds in product(*opts)}
                assert s==('H' if len(outcomes)>1 else 'V' if True in outcomes else 'A')
    assert all(sum(c.values())==n for c in tally)
    print(name,n,*('/'.join(str(c[d]) for d in 'AVHN') for c in tally))
    return tally

results = {s:run(s) for s in
           'dark lamp blind steady missing glint leak flash outside swap shift after brief'.split()}
assert all(c['A']==4 for c in results['dark'])
assert all(c['A']==1024 for c in results['lamp'])
assert list(trials('blind'))==list(trials('steady'))
assert list(trials('glint'))==list(trials('leak'))
assert all(c['H']==4 for c in results['missing'])
assert results['flash'][2]['A']==0 and results['outside'][2]['V']==0
assert results['shift'][3]['H']==5184 and results['after'][3]['A']>0
assert results['swap'][2]['A']>0
assert score((19,19),0,((1,9),(2,3)),'L',(True,True))=='H'
assert results['after'][4]['H']==5184 and results['brief'][4]['A']==324
assert results['flash'][2]['V']==4*(36**2-18**2)
assert results['flash'][0]['A']==4*10**2
assert results['outside'][2]['A']==4*18**2
assert results['swap'][2]['A']==4*6**2
```

ผลดิบเรียงตามชื่อฉาก จำนวนคู่ แล้วตามด้วย D P L Q B แต่ละช่องเป็น A/V/H/N

```text
dark 1600 4/0/0/1596 4/0/0/1596 4/0/0/1596 4/0/0/1596 4/0/0/1596
lamp 1600 1024/0/0/576 1024/0/0/576 1024/0/0/576 1024/0/0/576 1024/0/0/576
blind 4 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0
steady 4 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0
missing 4 0/0/4/0 0/0/4/0 0/0/4/0 0/0/4/0 0/0/4/0
glint 4 0/0/4/0 0/0/4/0 0/4/0/0 0/4/0/0 0/4/0/0
leak 4 0/0/4/0 0/0/4/0 0/4/0/0 0/4/0/0 0/4/0/0
flash 5184 400/2268/2516/0 0/0/5184/0 0/3888/1296/0 0/3888/1296/0 0/3888/1296/0
outside 5184 1296/2048/1840/0 256/0/4928/0 1296/0/3888/0 1296/0/3888/0 1296/0/3888/0
swap 5184 400/2268/2516/0 0/0/5184/0 144/2880/2160/0 144/2880/2160/0 144/2880/2160/0
shift 5184 2704/284/2196/0 64/0/5120/0 324/2268/2592/0 0/0/5184/0 0/0/5184/0
after 5184 2704/284/2196/0 64/0/5120/0 324/2268/2592/0 324/2268/2592/0 0/0/5184/0
brief 5184 2704/284/2196/0 64/0/5120/0 324/2268/2592/0 324/2268/2592/0 324/2268/2592/0
```

## Handoff

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนการกู้ธงที่ขาดด้วยตัวนับคู่คี่และปัญหาป้ายสลับ ขั้นต่อไปทดสอบเมื่อขาดยาวเกินจำนวนตัวนับพร้อมการเหลื่อมขอบบล็อกและแหล่งกระตุ้นอิสระ
- **SCM-2 กล้องหรือเครื่องส่องผี** ผลใหม่เฉพาะแบบจำลอง ขั้นต่อไปแทรกพัลส์ตรวจหลายระดับระหว่างชุดโดยแยกจากเฟรมให้คะแนน เปลี่ยนระยะห่างพัลส์กับความยาวเหตุหน่วงชั่วคราว วัดทั้งเหตุที่หลุดตรวจและจำนวนภาพที่ต้องพัก ห้ามเลือกช่วงจากชุดให้คะแนน
- **SCM-3 การสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ทบทวนการคัดทิ้งหลังเห็นคะแนน ให้ทำก่อนถ้ายังไม่มีผลใหม่เฉพาะสาย ทดสอบการกู้ป้ายที่หายหนึ่งตำแหน่งจากบันทึกแยกที่อาจผิดหนึ่งจุด เทียบกับการรั่วของเฉลย

ยังไม่มีผลวัดจากอุปกรณ์จริงหรือการทำซ้ำโดยห้องปฏิบัติการอิสระ ไม่มีหลักฐานยืนยันการตรวจพบ การถ่ายภาพ หรือการสื่อสารข้ามภพภูมิ
