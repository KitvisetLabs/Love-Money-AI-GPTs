# SCM-2 | ช่องวัดแสงอ้างอิงกับเวลาเปิดรับแสงรายแถว

31 ธันวาคม 2569 · Kanutsanan Pongpanna · การคำนวณครบทุกกรณีตามแบบจำลอง E0/E1

**ข้อเสนอสำหรับการสอบเทียบ** บันทึกเวลาเริ่มรับแสงของแถวที่ใช้ตัดสิน พร้อมค่าคลาดเคลื่อนระหว่างนาฬิกากล้องกับช่องอ้างอิง หากไม่รู้ว่าค่าคลาดคงเดิมข้ามเฟรมหรือไม่ ให้เผื่อแยกต่อเฟรมแล้วรายงานจำนวนที่งดตัดสิน วิธีนี้ยังพลาดได้ถ้าช่องอ้างอิงมองไม่เห็นแหล่งรบกวน

## เหตุผลที่เลือกและแหล่งข้อมูล

- ตรวจ [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) และ [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) ที่ main ของ Love-Money-AI-GPTs ณ `961fd87e0dba42f7b093ccfbee7de82001f5a616` พร้อม [handoff R157](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/CURRENT_RESEARCH_HANDOFF.json) ตรวจบันทึกเฉพาะสายทั้งหกไฟล์ในโฟลเดอร์นี้ก่อนทำ [SCM-2 รอบก่อน](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/research/integration/scm/2026-12-31-scm2-frame-replay-exposure-clock.md) ใช้เวลาเปิดรับพร้อมกันและได้พิกเซลเดียวกันจากแสงสะท้อนค้างกับไฟเป้าหมาย หลังจากนั้นมีผล [SCM-3](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/research/integration/scm/2026-12-31-scm3-target-vs-record-permutation.md) และ [SCM-1](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/961fd87e0dba42f7b093ccfbee7de82001f5a616/research/integration/scm/2026-12-31-scm1-counter-skew-clipping.md) จึงกลับมาที่งานค้างเก่าสุดในลำดับนี้ เพิ่มช่องแสงแยกและเวลาเริ่มรับแสงต่างแถว
- UQPU `223d743e9d7a513f4e3ef951482aa4e5dd7435f5` [เอกสาร R157](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/223d743e9d7a513f4e3ef951482aa4e5dd7435f5/docs/SCM_GATE002_DECLARATION_PAYLOAD_IDENTITY_2026-12-31.md) และ [ผลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/223d743e9d7a513f4e3ef951482aa4e5dd7435f5/benchmarks/results/scm-gate002-declaration-payload-identity-2026-12-31.json) นับซ้ำ 244 แถว พบ accepted 64, origin-hold 32, declaration-hold 32, missing-key 32 และ payload-pin 84 เป็นการตรวจความครบถ้วนของข้อมูลสังเคราะห์ นำหลักการแยกข้อมูลหายจากค่าศูนย์มาใช้ที่นี่ ไม่ได้นำแถวเหล่านั้นมานับเป็นภาพ
- **คัมภีร์** [ธัมมสังคณี พระอภิธรรมปิฎก เล่ม 34 ข้อ 338 ฉบับไทยบน 84000](https://84000.org/tipitaka/pitaka_item/sutta_item.php?book=34&item=338) และ [บาลี ข้อ 338](https://84000.org/tipitaka/pitaka_item/pali_read.php?A=2572&B=34) ตรวจจากข้อความที่ดัชนีแสดง 31 ธ.ค. 2569 ในบริบทจักขุวิญญาณที่เป็นวิบาก มีรูปเป็นอารมณ์และกล่าวถึงผัสสะกับสัญญา [โลกาธิบดี กรอบเล่ม 2](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) ให้บริบทเรื่องภพภูมิ
- **การตีความของผู้วิจัย** แยกสิ่งที่ปรากฏออกจากการระบุความหมายและต้นเหตุ หากภาพเหมือนกัน ข้อมูลจากช่องอื่นช่วยแยกแหล่งกำเนิดได้ภายใต้เงื่อนไขใด สมการและเกณฑ์ต่อไปนี้เป็นข้อเสนอของผู้วิจัย ไม่มีการเทียบจิตกับเซนเซอร์หรืออ้างว่าคัมภีร์ระบุกลไกทางแสง
- **หลักการทางกายภาพ** [Basler Data Chunks, Timestamp Chunk](https://docs.baslerweb.com/data-chunks#timestamp-chunk) AW001406 รุ่น 140 วันที่ 17 ธ.ค. 2026 ระบุว่า ExposureStart ในกล้อง rolling shutter ที่รองรับตัวเลือกนี้อ้างถึงแถวแรก เวลาและระดับแสงที่ใช้ด้านล่างสมมติขึ้นทั้งหมด

## แบบจำลองและการควบคุม

H0 คือไม่มีไฟเป้าหมายทั้งสองเฟรม ชุดบวกเปิดไฟเป้าหมายทั้งสองเฟรม ใช้พิกเซลที่กำหนดล่วงหน้าหนึ่งจุดในแถวเดียวกันของแต่ละคู่ เฟรมเริ่มห่างกัน 12 ms ใช้เวลาท้องถิ่นเทียบกับจุดเริ่มของแต่ละเฟรม แถว r = 0…3 เปิดรับใน [r,r+4) ms ใช้ช่องเวลาเต็ม 1 ms พิกเซลทั้งคู่ต้องได้อย่างน้อย 19 หน่วยดิจิทัล ฟังก์ชันตัดสินรับเฉพาะพิกเซล แถว และข้อมูลอ้างอิง ไม่มีป้ายฉาก ผู้สร้างรู้แบบจำลอง จึงไม่ได้ปิดบังโดยคณะอิสระ

ช่องอ้างอิงสมมติเป็นตัวรับแสงอีกตัวที่หันไปทางแหล่งรบกวน บันทึกเวลาที่สว่างเป็นรายการแยกรายเฟรม เวลาที่บันทึก t เท่ากับเวลาจริงบวกความคลาด e ถ้ามีอย่างน้อยหนึ่งเหตุในเฟรมใดที่ r ≤ t−e < r+4 ให้ระงับการเตือนของคู่นั้น เป็นเกณฑ์ระวังการปนเปื้อน การซ้อนเวลาอย่างเดียวบอกสาเหตุไม่ได้

| วิธี | วิธีตรวจช่องอ้างอิง |
|---|---|
| I | ใช้เฉพาะภาพ |
| F | ใช้เวลาของแถวแรกทุกแถวและถือว่านาฬิกาตรงกัน |
| R | ใช้แถวจริงและถือว่านาฬิกาตรงกัน |
| C | ใช้แถวจริงและลอง e ร่วมกันทั้งคู่ที่ −1, 0, +1 ms |
| D | ใช้แถวจริงและลองค่าคลาดแยกเฟรมครบ 3 × 3 คู่ โดยไม่กำหนดความน่าจะเป็น |

ผลลัพธ์ A เตือน, V ระงับเพราะอ้างอิงทับช่วง, H งดตัดสิน, N ภาพไม่ถึงเกณฑ์ วิธี C และ D ให้ A หรือ V เมื่อทุกค่าคลาดที่ลองให้คำตอบตรงกัน นอกนั้นให้ H ถ้าภาพถึงเกณฑ์แต่ข้อมูลอ้างอิงหาย ให้ H สำหรับ F ถึง D รายการว่างหมายถึงมีข้อมูลและไม่พบแสงในช่องอ้างอิง

### ชุดทดสอบ

- dark และ dim ใช้ค่า x,y จาก 0…19 ครบทุกคู่ต่อแถว ชุดมืดใช้ค่าตรง ชุดบวก dim เพิ่ม 15 ทั้งสองค่า ช่องอ้างอิงว่าง ที่เหลือทุกฉากตั้งพิกเซล (19,19) เพื่อบังคับให้ภาพอย่างเดียวแยกสาเหตุไม่ได้
- steady ไฟเป้าหมายคงที่ ช่องอ้างอิงว่าง ส่วน glint แสงสะท้อนค้าง ช่องอ้างอิงสว่างตลอด −1 ถึง 8 ms รวมปลายทั้งสอง เปรียบเทียบ blind ที่แสงสะท้อนไปไม่ถึงช่องอ้างอิง และ leak ที่ไฟเป้าหมายรั่วเข้าช่องอ้างอิงตลอดช่วงเดียวกัน ชุด missing จำลองแสงสะท้อนที่ระเบียนอ้างอิงหาย
- sync, skew, over เป็นแสงรบกวนวาบเฟรมละครั้งที่ r+x และ r+y โดย x,y เลือกจาก 0…3 ครบทุกคู่ ความคลาดร่วมตามลำดับคือ 0, {−1,0,1}, {−2,+2} ms ชุด over จงใจหลุดขอบที่วิธี C และ D ยอมรับ
- adjacent และ drift มีไฟเป้าหมายและมีแสงอื่นอยู่นอกช่วงจริง ใช้ x,y จาก {−1,4} ชุดแรกใช้ค่าคลาดร่วมใน ±1 ms ชุดหลังใช้ค่าคลาดแยกครบเก้าคู่

## ผลคำนวณและผลลบ

| ฉาก | จำนวนคู่ | I เตือน | F เตือน | R เตือน | C เตือน / งด | D เตือน / งด |
|---|---:|---:|---:|---:|---:|---:|
| มืด | 1600 | 4 | 4 | 4 | 4 / 0 | 4 / 0 |
| ไฟบวก dim | 1600 | 1024 | 1024 | 1024 | 1024 / 0 | 1024 / 0 |
| ไฟเป้าหมายคงที่ | 4 | 4 | 4 | 4 | 4 / 0 | 4 / 0 |
| สะท้อนค้าง | 4 | 4 | 0 | 0 | 0 / 0 | 0 / 0 |
| วาบ sync | 64 | 64 | 14 | 0 | 0 / 8 | 0 / 16 |
| วาบ skew | 192 | 192 | 50 | 8 | 0 / 40 | 0 / 48 |
| ไฟบวก adjacent | 48 | 48 | 18 | 24 | 8 / 40 | 8 / 40 |
| สะท้อน blind | 4 | 4 | 4 | 4 | 4 / 0 | 4 / 0 |
| ไฟบวก leak | 4 | 4 | 0 | 0 | 0 / 0 | 0 / 0 |
| สะท้อน missing | 4 | 4 | 0 | 0 | 0 / 4 | 0 / 4 |
| วาบ over | 128 | 128 | 51 | 32 | 8 / 64 | 8 / 64 |
| ไฟบวก drift | 144 | 144 | 50 | 64 | 16 / 104 | 16 / 128 |

1. เมื่อเวลาตรง แถว r มีตำแหน่งวาบที่หลุดหน้าต่างแถวแรก r ตำแหน่งต่อเฟรม F จึงเตือนผิดรวม 0²+1²+2²+3² = 14 คู่ ใน skew วิธี R พลาดเมื่อทั้งสองวาบอยู่ขอบเดียวกันที่เลื่อนหลุด รวม 2 × 4 = 8 คู่ ส่วน D ระงับได้ 144 และงด 48 จึงมีบวกลวง 0 จาก 144 คู่ที่ตัดสินได้ ครอบคลุม 75% ของ 192 คู่
2. เมื่อความคลาดเปลี่ยนระหว่างเฟรมใน drift วิธี C ระงับไฟเป้าหมายผิด 24 คู่ D เปลี่ยนทั้ง 24 เป็นงดตัดสิน จำนวนที่เตือนถูกยังอยู่ที่ 16 จาก 144 คู่ การเผื่อเวลาที่กว้างขึ้นจึงไม่ได้เพิ่มจำนวนเป้าหมายที่พบ
3. แม้ D ยังเตือนผิด 8 จาก 64 คู่ที่ตัดสินได้ใน over และผลมืดยังคง 4/1600 เมื่ออ้างอิงไม่เห็นแสงสะท้อน ข้อมูล blind เหมือน steady ทุกค่า เมื่อไฟเป้าหมายรั่ว ข้อมูล leak เหมือน glint ทุกค่า ไม่มีเกณฑ์จากข้อมูลเพียงเท่านี้ที่แยกคู่ดังกล่าวได้เสมอ กรณี missing มีคู่ที่ตัดสินได้ด้วย D เป็นศูนย์ จึงไม่มีตัวหารสำหรับอัตราบวกลวงแบบมีเงื่อนไข
4. เป็นจำนวนกรณีแบบแจกแจงครบให้น้ำหนักเท่ากันภายในฉาก มีกรณีซ้ำตามแถว ไม่ใช่ตัวอย่างอิสระจากกล้องจริง จึงไม่ประมาณช่วงความเชื่อมั่นของกล้อง ไม่ทดสอบนัยสำคัญหรือเลือกวิธีจากค่า p เปรียบเทียบ 5 วิธีใน 12 ฉาก รวมวิธี D ที่เพิ่มเพื่อตรวจข้อเสียของ C ไม่มีการวัดจริงหรือการทำซ้ำอิสระ

## ทำซ้ำและตรวจผล

Python 3.12.16 มาตรฐาน ที่รากคลัง ใช้ assertions ตามปกติ ไม่สุ่ม โปรแกรมตรวจจำนวนกรณี ตรวจเกณฑ์ C ซ้ำด้วยเซตค่าคลาดที่เป็นไปได้ และตรวจว่า D ไม่กลับผลตัดสินของ C เป็นขั้วตรงข้าม

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2026-12-31-scm2-row-timing-reference-light.md | sed '1d;$d' | python3 -
```

```python
from itertools import product
from collections import Counter

# Local time relative to the first row of each frame, in integer ms.
def score(pixels, row, ref):
    if min(pixels) < 19:
        return 'NNNNN'
    if ref is None:
        return 'AHHHH'
    def veto(start, shift):
        return any(start <= t-shift < start+4 for channel in ref for t in channel)
    def decision(v):
        return 'V' if v else 'A'
    votes = {decision(veto(row, e)) for e in (-1, 0, 1)}
    robust = votes.pop() if len(votes) == 1 else 'H'
    free = {decision(any(row <= t-d < row+4 for ch,d in zip(ref,pair) for t in ch))
            for pair in product((-1,0,1), repeat=2)}
    independent = free.pop() if len(free) == 1 else 'H'
    return 'A'+decision(veto(0, 0))+decision(veto(row, 0))+robust+independent

def cases(name):
    for r in range(4):
        if name in ('dark','dim'):
            for x,y in product(range(20), repeat=2):
                b = 15 if name == 'dim' else 0
                yield (x+b,y+b),r,((),())
            continue
        if name in ('steady','leak','glint','blind','missing'):
            ref = ((),())
            if name in ('glint','leak'):
                ref = (tuple(range(-1,9)),)*2
            if name == 'missing':
                ref = None
            yield (19,19),r,ref
            continue
        offsets = (-1,4) if name in ('adjacent','drift') else range(4)
        errors = {'sync':(0,), 'over':(-2,2)}.get(name,(-1,0,1))
        shifts = list(product(errors,repeat=2)) if name=='drift' else [(e,e) for e in errors]
        for x,y,(e,f) in product(offsets,offsets,shifts):
            yield (19,19),r,((r+x+e,),(r+y+f,))

def run(name):
    rows = list(cases(name))
    counts = [Counter() for _ in range(5)]
    for p,r,ref in rows:
        out = score(p,r,ref)
        assert len(out) == 5
        assert out[4] in (out[3],'H')
        for col,decision in zip(counts,out):
            col[decision] += 1
        if ref is not None and min(p) >= 19:
            # Independent set construction of all compatible common shifts.
            bad = {t-r-k for ch in ref for t in ch for k in range(4)}
            possible = bad & {-1,0,1}
            assert out[3] == ('A' if not possible else 'V' if len(possible)==3 else 'H')
    assert all(sum(c.values()) == len(rows) for c in counts)
    print(name,len(rows),*('/'.join(str(c[d]) for d in 'AVHN') for c in counts))
    return counts

assert list(cases('steady')) == list(cases('blind'))
assert list(cases('glint')) == list(cases('leak'))
result = {k:run(k) for k in
          'dark dim steady glint sync skew adjacent blind leak missing over drift'.split()}
assert result['sync'][1]['A'] == sum(r*r for r in range(4))
assert result['skew'][2]['A'] == 2*4
assert result['skew'][3]['A'] == 0 and result['over'][3]['A'] > 0
assert result['adjacent'][3]['V'] == 0
assert result['missing'][3]['H'] == 4
assert all(c['A']==1*4 for c in result['dark'])
assert all(c['A']==16**2*4 for c in result['dim'])
assert result['drift'][3]['V']==24 and result['drift'][4]['V']==0
assert result['skew'][4]['A']==0 and result['over'][4]['A']==8
```

ผลดิบแต่ละบรรทัดเป็นชื่อฉาก จำนวนคู่ และจำนวน A/V/H/N ของ I F R C D ตามลำดับ

```text
dark 1600 4/0/0/1596 4/0/0/1596 4/0/0/1596 4/0/0/1596 4/0/0/1596
dim 1600 1024/0/0/576 1024/0/0/576 1024/0/0/576 1024/0/0/576 1024/0/0/576
steady 4 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0
glint 4 4/0/0/0 0/4/0/0 0/4/0/0 0/4/0/0 0/4/0/0
sync 64 64/0/0/0 14/50/0/0 0/64/0/0 0/56/8/0 0/48/16/0
skew 192 192/0/0/0 50/142/0/0 8/184/0/0 0/152/40/0 0/144/48/0
adjacent 48 48/0/0/0 18/30/0/0 24/24/0/0 8/0/40/0 8/0/40/0
blind 4 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0 4/0/0/0
leak 4 4/0/0/0 0/4/0/0 0/4/0/0 0/4/0/0 0/4/0/0
missing 4 4/0/0/0 0/0/4/0 0/0/4/0 0/0/4/0 0/0/4/0
over 128 128/0/0/0 51/77/0/0 32/96/0/0 8/56/64/0 8/56/64/0
drift 144 144/0/0/0 50/94/0/0 64/80/0/0 16/24/104/0 16/0/128/0
```

## Handoff สำหรับรอบถัดไป

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนข้อจำกัดของตัวนับที่เวลาเหลื่อมและสัญญาณถูกตัดยอด ยังไม่มีอัตราเตือนผิดต่อชั่วโมงจากอุปกรณ์จริง ทดสอบข้อมูลขาดเป็นช่วงติดต่อกันและเหตุรบกวนร่วมสองช่อง ใช้ตัวนับอ้างอิงแยก
- **SCM-2 กล้องส่องผี** ผลใหม่ด้านบน ยังไม่ได้จำลองฝุ่น ความร้อน การอิ่มตัวหรือการตอบสนองช้าของช่องอ้างอิง ขั้นต่อไปทดสอบความล่าช้าตามความแรงของแสง กำหนดเกณฑ์และช่วงคลาดจากชุดสอบเทียบแยกก่อนทดสอบ เปิดปิดไฟเป้าหมายและไฟรบกวนแยกกันแบบปิดบัง เก็บภาพมืด เวลาแต่ละแถว อุณหภูมิและจำนวนที่งดแยกฉาก
- **SCM-3 เครื่องมือสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ทบทวนการสลับป้ายระดับเป้าหมายและการตรวจระเบียน R157 ให้ทำต่อก่อนหากยังไม่มีผลใหม่เฉพาะสายในโฟลเดอร์นี้ ตรวจจำนวนสำเนาไม่เท่ากันและการหายตามคะแนนโดยตรึงผังจับคู่ก่อนเปิดเฉลย แยกข้อมูลหายจากคำตอบผิดและตรวจการรั่วของเฉลย

ไม่ใช้ข้อมูลบุคคล ไม่มีหลักฐานยืนยันการตรวจพบ การถ่ายภาพ หรือการสื่อสารข้ามภพภูมิจากงานนี้
