# SCM-1 | ข้อมูลขาดเท่ากัน แต่ผลเตือนผิดต่างกันได้เมื่อใด

31 ธันวาคม 2569 · Kanutsanan Pongpanna · E0/E1 · คำนวณครบทุกกรณีในแบบจำลอง ไม่มีการวัดจากอุปกรณ์หรือข้อมูลบุคคล

**ข้อเสนอสำหรับการสอบเทียบ** ให้เก็บธงช่อง A แม้แพ็กเก็ตช่อง B หาย และลองบันทึกยอดข้ามเกณฑ์ของ B ก่อนส่งผ่านสายสื่อสาร แยกตามชุดควบคุม ยอดดังกล่าวอาจช่วยจำกัดช่วงผลที่หาย แต่บางกรณีไม่ช่วยเลย การเห็นศูนย์ครั้งในคู่ที่เหลือจึงยังรับรองความปลอดจากการเตือนผิดไม่ได้

## แหล่งที่ตรวจและเหตุผลที่เลือก

- Love-Money-AI-GPTs revision `878b6c02a9c2961d05fd123ea5418b1bb107b905` อ่าน [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/878b6c02a9c2961d05fd123ea5418b1bb107b905/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) และ [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/878b6c02a9c2961d05fd123ea5418b1bb107b905/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) ตรวจ [CURRENT_RESEARCH_HANDOFF.json R121](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/878b6c02a9c2961d05fd123ea5418b1bb107b905/CURRENT_RESEARCH_HANDOFF.json) blob `58fb889449dda6cdedde3d6feac600c6a976a314` เทียบ [ผลเดิม](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/878b6c02a9c2961d05fd123ea5418b1bb107b905/research/integration/scm/2026-12-31-fixed-margins-paired-records.md) กับ [งานส่งต่อล่าสุด](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/878b6c02a9c2961d05fd123ea5418b1bb107b905/research/integration/scm/2026-12-31-replay-vs-shared-noise-and-partial-duplicates.md) ทั้งสามสายมีงานใน commit เดียวกันที่คลังนี้ จึงเลือกข้อแรกที่ค้างร่วมกันคือข้อมูลขาดตามความแรงใน SCM-1
- UQPU revision `1920f2b544378d2dfd4a20f3699618f8b1675879` ตรวจ [CAL-001 §§2–9](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/docs/SCM_P2_CAL_001_KNOWN_INTERFERENCE_BENCHMARK_SPEC_2026-09-28.md), [R121 ผล CPU สังเคราะห์](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/benchmarks/results/scm-gate002-selection-holdout-null-2026-12-31.json) และ [R122](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/docs/SCM_GATE002_SELECTED_HOLDOUT_OVERLAP_COUNT_2026-12-31.md) กับ [โค้ด](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/benchmarks/experiments/scm_gate002_selected_holdout_overlap_count.py) ซึ่งเปลี่ยนจำนวนบิตที่ใช้ซ้ำในชุดทดสอบ รายงาน R122 ยังระบุรอ CI
- ตรวจความซ้ำกับ [R97 การขาดข้อมูลขึ้นกับคะแนน](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/docs/SCM_GATE002_UNEQUAL_MISSINGNESS_SCOPE_2026-12-30.md) และ [R98 ขอบเขตเมื่อป้ายไม่แน่นอน](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/1920f2b544378d2dfd4a20f3699618f8b1675879/docs/SCM_GATE002_PARTIAL_IDENTIFICATION_SCOPE_2026-12-30.md) ส่วนเพิ่มที่นี่คือคู่ช่องวัดแบบ AND เก็บ A ครบ ตรึงสัดส่วนขาดเท่ากัน ทดสอบทั้งพื้นหลังและสัญญาณบวก และหาขอบเขตจากตัวนับก่อนส่ง B โดยไม่มีคู่รายเวลา

## พระอภิธรรมและการตีความ

ตรวจ [พระอภิธรรมปิฎก ธรรมสังคณีปกรณ์ เล่ม 34 อกุศลวิบากอัพยากฤต ข้อ 472–473 ฉบับไทยออนไลน์ 84000](https://84000.org/tipitaka/pitaka_item/sutta_item.php?book=34&item=472) วันที่ 31 ธ.ค. 2569 ในบริบทที่กล่าวถึงอารมณ์ของวิญญาณแต่ละทาง เช่น เสียงกับโสตวิญญาณ และกล่าวถึงผัสสะกับสัญญา [โครงโลกาธิบดี เล่ม 2 บท 11–14](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/ce634a933eb18da6c896a194310bbfae7cb27d08/BOOKS/BOOK-02/OUTLINE.md) วางเรื่องวิญญาณในบริบทความเชื่อ

คำถามที่ผู้วิจัยตีความต่อคือ เมื่อไม่มีรายงานการรับสัญญาณ เราแยกการไม่มีสิ่งเร้าออกจากการสูญเสียระหว่างบันทึกได้หรือไม่ คัมภีร์ไม่ได้กำหนดกลไกเซนเซอร์หรือค่าความน่าจะเป็นนี้

## แบบจำลองและตัวควบคุม

หนึ่งหน้าต่างวิเคราะห์มีสองช่องพร้อมกัน A และ B เช่น เสียงและการสั่นสะเทือน ใช้คะแนนไร้หน่วย x+s และ y+s ข้ามเกณฑ์เมื่อ ≥19 ทั้งคู่จึงเตือน x,y อิสระสม่ำเสมอ 0…19 และ z อิสระ 0…4 รวม 2,000 กรณีน้ำหนักเท่ากันต่อแถว ชุดลบปิดแหล่ง s=0 ให้ p=0.05 ต่อช่อง ชุดบวกสมมติให้แหล่งธรรมดาเพิ่มคะแนนทั้งคู่ s=15 จึงได้ p=0.80 ค่าทั้งคู่ต่อจากงานก่อน ไม่มีหน่วยโวลต์หรือเดซิเบล

สมมติฐานตรวจอคติ H0 ภายในแต่ละชุดคือการเลือกคู่ครบไม่เปลี่ยนโอกาสเตือนจาก p² ใช้ข้อมูลครบเป็นฐานและขาดสุ่ม z=0 เป็นตัวควบคุม เปรียบเทียบกับ B หายเฉพาะคะแนนสูงสุด 20% (y≥16) หรือต่ำสุด 20% (y<4) เป็นการทดสอบความไวภายในแต่ละชุด การเลือกตามอันดับนี้ไม่ใช่เกณฑ์ฮาร์ดแวร์ร่วมกันระหว่างชุด และไม่ใช่การทดสอบ H0 หลักของ CAL-001

| ชุด | B หาย | เตือน/คู่ครบ | อัตราในคู่ครบ | ขอบเขตเมื่อเก็บ A เท่านั้นในคู่ขาด | เมื่อเพิ่มตัวนับ B |
|---|---|---:|---:|---:|---:|
| ลบ | ไม่หาย | 5/2000 | 0.25% | 5–5 | 5–5 |
| ลบ | สุ่ม | 4/1600 | 0.25% | 4–24 | 4–24 |
| ลบ | แรง | 0/1600 | 0% | 0–20 | 0–20 |
| ลบ | อ่อน | 5/1600 | 0.3125% | 5–25 | 5–5 |
| บวก | ไม่หาย | 1280/2000 | 64% | 1280–1280 | 1280–1280 |
| บวก | สุ่ม | 1024/1600 | 64% | 1024–1344 | 1264–1344 |
| บวก | แรง | 960/1600 | 60% | 960–1280 | 1280–1280 |
| บวก | อ่อน | 1280/1600 | 80% | 1280–1600 | 1280–1280 |

สองคอลัมน์ท้ายเป็นจำนวนเตือนที่เป็นไปได้ต่อ 2,000 หากได้ข้อมูลครบ ไม่ใช่ช่วงความเชื่อมั่น ไม่อาศัยความเป็นอิสระหรือรู้กฎการหายในการอนุมานขอบเขต ใช้เพียงยอดที่สังเกตได้จริงตามเงื่อนไขของแต่ละคอลัมน์

ให้ c เป็นจำนวนเตือนที่เห็น m จำนวนคู่ขาด a จำนวน A บวกในคู่ขาด และ b จำนวน B บวกในคู่ขาด (ยอดจากตัวนับก่อนส่งลบยอด B บวกที่ได้รับภายในบล็อกเดียวกัน) เมื่อไม่ทราบ b ช่วงคือ [c,c+a] เมื่อทราบ b ช่วงคือ **[c+max(0,a+b−m), c+min(a,b)]** เพราะค่าต่ำสุดเกิดเมื่อแยกบวกสองช่องได้มากที่สุด ค่าสูงสุดเกิดเมื่อซ้อนกันมากที่สุด หากยอดขัดกันให้หยุดตรวจ ไม่บีบค่าให้อยู่ในช่วง

**ผลลบที่ต้องเก็บ** ชุดลบหายช่วงแรงมี m=400, a=20, b=100 บวกของ B ทั้งหมดอาจอยู่ใน 380 ช่องที่ A ไม่บวก หรือซ้อนกับ A บวกครบ 20 ช่องก็ได้ ตัวนับรวมจึงไม่ช่วยลดช่วง 0–20 แม้รู้ว่าข้อมูลครบในแบบจำลองจะเตือนผิด 5 ครั้ง ในชุดบวกที่หายช่วงอ่อน ความไวในคู่ครบสูงเกินฐาน 16 จุดร้อยละ แม้สัดส่วนข้อมูลที่ได้ยังเป็น 80% เท่าเดิม ห้ามนับคู่ขาดเป็นผลลบที่วัดได้

## ทำซ้ำ

ใช้ Python 3.12.16 มาตรฐานในรากคลัง ไม่ใช้ -O หรือเลขสุ่ม รันทดสอบ 2 ชุด × 4 เงื่อนไขแบบแจกแจงครบ ไม่มีการเลือกผลดีที่สุด ทดสอบตารางไขว้ทุกค่าที่เป็นไปได้ เทียบกับการไล่บิตทั้งหมดเมื่อ m≤6 และตรวจการปฏิเสธตัวนับเกินขนาด ไม่มีการสุ่มตัวอย่างเพื่อประมาณพารามิเตอร์ จึงไม่มี sampling CI หรือการทดสอบนัยสำคัญ

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2026-12-31-scm1-paired-dropout-counter-bounds.md | sed '1d;$d' | python3 -
```

```python
from itertools import product
from fractions import Fraction as F

def bounds(m, a, b):
    if not 0 <= a <= m or not 0 <= b <= m:
        raise ValueError("inconsistent counters")
    # Enumerate every possible 2x2 table with fixed margins
    possible = [j for j in range(m+1)
                if min(a-j, b-j, m-a-b+j) >= 0]
    lo, hi = max(0, a+b-m), min(a, b)
    assert possible == list(range(lo, hi+1))
    return lo, hi

for m in range(7):
    bits = list(product((0, 1), repeat=m))
    for a, b in product(range(m+1), repeat=2):
        js = {sum(i*j for i,j in zip(x,y)) for x in bits for y in bits
              if sum(x)==a and sum(y)==b}
        assert bounds(m,a,b) == (min(js), max(js))
try:
    bounds(400, 20, 401)
except ValueError:
    pass
else:
    raise AssertionError("counter check failed")

for shift in (0,15):
    p = F(1+shift,20)
    for mode in ('intact','random','strong','weak'):
        n = c = m = a = b = truth = 0
        for x,y,z in product(range(20), range(20), range(5)):
            A, B = x+shift >= 19, y+shift >= 19
            lost = {'intact':False,'random':z==0,
                    'strong':y>=16,'weak':y<4}[mode]
            n += 1
            truth += A*B
            if lost:
                m += 1
                a += A
                b += B  # hypothetical separate comparator before packet loss
            else:
                c += A*B
        l,h = bounds(m,a,b)
        assert n == 2000 and m == (0 if mode=='intact' else 400)
        assert F(truth,n) == p*p and a == p*m
        assert c+l <= truth <= c+h <= c+a
        expected = dict(intact=p, random=p, strong=max(0,(5*p-1)/4),
                        weak=min(1,5*p/4))[mode]
        assert F(c,n-m) == p*expected
        print(shift,mode,n-m,c,a,b,truth,c+a,c+l,c+h)
```

ผลที่ได้ตามลำดับ s, โหมด, คู่ครบ, c, a, b, จำนวนเตือนก่อนข้อมูลหาย, ขอบบนเมื่อมี A, ขอบล่างและบนเมื่อเพิ่มตัวนับ B

```text
0 intact 2000 5 0 0 5 5 5 5
0 random 1600 4 20 20 5 24 4 24
0 strong 1600 0 20 100 5 20 0 20
0 weak 1600 5 20 0 5 25 5 5
15 intact 2000 1280 0 0 1280 1280 1280 1280
15 random 1600 1024 320 320 1280 1344 1264 1344
15 strong 1600 960 320 400 1280 1280 1280 1280
15 weak 1600 1280 320 0 1280 1600 1280 1280
```

## Handoff

- **SCM-1 เครื่องตรวจวัดผี** ผลใหม่เฉพาะการคำนวณข้างต้น ยังไม่มีคลื่นดิบ นาฬิกาจริง หรือระยะเวลาสำหรับรายงานครั้งต่อชั่วโมง ขั้นถัดไปจำลองตัวนับ B เหลื่อมขอบบล็อก ±1 หน้าต่างและทดสอบการคลิปก่อนตัวนับ เทียบกับแพ็กเก็ตหายหลังตัวนับ ก่อนวัดจริงให้ล็อกเวลา เกณฑ์ และสุ่มปิดบังรอบเปิดปิดแหล่งเสียงกับการสั่นสะเทือน เก็บสภาพแวดล้อมและการสอบเทียบ
- **SCM-2 กล้องส่องผี** ทบทวนเท่านั้น ให้ทำต่อก่อนหากยังไม่มีงานใหม่ กรองรหัสซ้ำยังไม่ตัดแสงสะท้อนค้าง ทดสอบเฟรมเดิมรหัสใหม่และเฟรมต่างกันรหัสซ้ำเทียบเวลาเปิดรับแสง พร้อมภาพมืดและฉากอ้างอิง ยังไม่มีภาพยืนยัน
- **SCM-3 การสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ทบทวนเท่านั้น R121 ใช้ข้อมูลที่คัดแล้วซ้ำได้ 1 เทียบกับชุดอิสระ 5/16 ภายใต้เงื่อนไขสังเคราะห์ R122 เปลี่ยนจำนวนบิตซ้ำ 0–4 ขั้นถัดไปตรึงจำนวนบิตซ้ำแล้วเปรียบเทียบการเลือกตำแหน่งล่วงหน้ากับการเลือกหลังเห็นค่า และสลับป้ายระดับเป้าหมายอิสระ ยังไม่มีผลการสื่อสารจริง

ทั้งสามสายยังไม่ยืนยันการตรวจพบ การบันทึกภาพ หรือการสื่อสารข้ามภพภูมิ ไม่มีผลวัดจริงหรือการทำซ้ำจากห้องปฏิบัติการอิสระในบันทึกนี้
