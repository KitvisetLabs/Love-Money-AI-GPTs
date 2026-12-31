# SCM-2 | ความหน่วงที่เริ่มกลางคู่ภาพและแสงรั่วจากพัลส์ตรวจ

1 มกราคม 2570 · Kanutsanan Pongpanna · คำนวณจากข้อมูลสังเคราะห์ E0/E1

**ข้อเสนอให้ทดสอบต่อ** ลองวางพัลส์ตรวจสามระดับไว้ระหว่างเฟรมที่นำมาตัดสินร่วมกัน พร้อมวัดระยะที่แสงยังตกค้างหลังจบพัลส์ ในกรณีหน่วงต่อเนื่อง 16 ms วิธีนี้ลดบวกลวงจากแสงวาบจาก 84 เหลือ 0 ใน 120,528 กรณี และยังเก็บคู่ภาพเป้าหมายสว่างได้ 45/93 คู่ แต่ถ้าเกิดความหน่วงสองครั้งสั้น ๆ ตรงกับช่วงรับแสง พัลส์ทุกแบบที่ทดสอบพลาดได้

## ที่มาและลำดับงาน

- ก่อนเริ่มตรวจ [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) และ [handoff R204](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/CURRENT_RESEARCH_HANDOFF.json) ใน Love-Money-AI-GPTs ที่ `f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e` ตรวจประวัติและไฟล์เฉพาะสาย เรียงเก่าไปใหม่ [SCM-2 8259ce79](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/research/integration/scm/2027-01-01-scm2-interleaved-reference-pulses.md) → [SCM-3 816e857e](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/research/integration/scm/2027-01-01-scm3-third-source-and-hidden-leakage.md) → [SCM-1 f8fd4f7f](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/f8fd4f7fc8a6256f3abf61cf6cf10d903b9d1f4e/research/integration/scm/2027-01-01-scm1-sensor-lag-and-coincident-interference.md) จึงทำ SCM-2 ก่อน ตรวจชื่อไฟล์และเนื้อหาเรื่องความหน่วงภายในคู่ภาพและแสงรั่วก่อนทำและก่อน commit
- รันโค้ด SCM-2 เดิมซ้ำได้ผล one 4 rotate หลุด 132 คู่ และบวกลวง 1,188/2,138,400 เดิมวางจุดตรวจระหว่างคู่และให้ความหน่วงครอบคลุมคู่เต็ม รอบนี้เลื่อนเวลาเป็นราย ms และทดสอบการวางพัลส์ภายในคู่ ตัวหารต่างกันจึงแยกผลสองรอบ
- ตรวจ UQPU-GPU-Replacement-Research ที่ `48963989498d519cdfce4e373e2222011381bcf2` ตรงกับ [บันทึก R204](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/48963989498d519cdfce4e373e2222011381bcf2/docs/SCM_GATE002_R204_NEXT_LINEAGE_DECLARATION.md) และ [ผลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/48963989498d519cdfce4e373e2222011381bcf2/benchmarks/results/scm-gate002-r204-next-lineage-declaration.json) ทั้งสอง blob ตาม handoff นับได้ 1,120 รายการ ผ่าน 64 พัก 1,056 รวม 32 รายการขาดจำนวน เป็นการตรวจที่มาของข้อมูลสังเคราะห์ ไม่มีผลวัดทางแสง

## จากพระอภิธรรมสู่คำถามทดสอบ

**ตัวบท** [พระอภิธรรมปิฎก ธรรมสังคณีปกรณ์ เล่ม 34 ฉบับมหาจุฬาฯ อุปาทาภาชนีย์ ข้อ 599](https://84000.org/tipitaka/read/m_siri.php?B=34&siri=50) กล่าวถึงจักขายตนะและจักขุวิญญาณที่มีรูปเป็นอารมณ์ รอบนี้ตรวจข้อความจากดัชนีวันที่ 1 ม.ค. 2570 และเทียบกับบริบทข้อ 598–599 ที่บันทึกใน SCM-2 ก่อนหน้า การเปิดหน้าเต็มซ้ำรอบนี้ไม่สำเร็จ

**การตีความของผู้วิจัย** ใช้ [กรอบโลกาธิบดี](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) ตั้งคำถามเรื่องการแปลความสิ่งที่ปรากฏทางตา ก่อนตีความจุดสว่างซ้ำเป็นสิ่งที่มาจากต่างภพภูมิ เราจะแยกแสงจากระบบตรวจเองและความคลาดในการจับเวลาออกได้อย่างไร สมการต่อไปนี้อธิบายข้อจำกัดของเครื่องมือที่สมมติขึ้น

## แบบจำลองและเกณฑ์

**H0** ปิดไฟเป้าหมาย การเตือนทุกครั้งเป็นบวกลวง ทดสอบสมมติฐานว่าย้ายพัลส์มาตรวจระหว่างสองเฟรมแล้วจะกันผลบวกลวงจากความหน่วงได้ครบ ตรวจข้อจำกัดด้วยเหตุขาดช่วงและพัลส์ที่ลงเวลาผิด ทดสอบแสงรั่วแยกต่างหาก

1. พิจารณาแถวเดียวในคู่ภาพที่เกิดซ้ำทุก 24 ms ช่วงรับแสง [0,4) และ [12,16) ms จุดเริ่มเฟรม f = 0,12 เกณฑ์พิกเซลทั้งสองอย่างน้อย 19 หน่วยดิจิทัล ในฉากแสงวาบให้ (19,19) ทุกคู่ แสงวาบธรรมดาเกิดที่ f+t โดย t = 0,1,2,3 ms ระดับ a = 2,3,6 หน่วยต่อ ms และคลาด e = −1,0,1 ms ครบ 36 แบบต่อเฟรม รวม 1,296 แบบต่อคู่
2. คงชุดสอบเทียบเดิม ให้ d = ceil(6/a) และเวลาบันทึกเทียบต้นเฟรม T = t+d+e+δ ถ้าเวลาเริ่มวาบอยู่ในช่วงที่ระดับนั้นหน่วงให้ δ = 2 ms นอกนั้น 0 ย้อนเวลาเป็น T−d−j สำหรับ j = −1,0,1 ทุกคู่เวลา หากมีแสงทับช่วงรับแสงอย่างน้อยหนึ่งเฟรมแน่ให้ V ระงับ หากไม่มีทางทับให้ A เตือน ที่เหลือให้ H งดตัดสิน
3. พัลส์ทดสอบสามระดับเรียง 2,3,6 กินเวลา 3,2,1 ms ตามลำดับ เรียงชิดกันจบก่อนขอบ b เป็นระยะ g = 2 ms เว้นแต่ระบุอื่น เวลาเริ่มคือ b−g−6, b−g−3, b−g−1 ตรวจส่วนต่างจากเวลาสอบเทียบที่ขอบนำของแต่ละพัลส์ สมมติอ่านแยกกันได้และ δ เป็นความหน่วงทางอิเล็กทรอนิกส์ที่ขึ้นกับเวลาเริ่ม เมื่อ |δ+err| > 1 ms ให้พักทั้งคู่ก่อนให้คะแนน โดย err ปกติเป็นศูนย์ ไม่ใช้เวลาเริ่มเหตุจริงเป็นข้อมูลตัดสิน
4. edge ตรวจที่ b = 0 และ 24 ซึ่งใช้ร่วมกับคู่ข้างเคียง ต้องรอจุดหลังคู่ก่อนตัดสิน mid ตรวจที่ b = 12 เท่านั้น และ both ใช้ทั้งสามจุด เมื่อเดินต่อเนื่อง edge และ mid ใช้เฉลี่ย 3 พัลส์ต่อคู่ ส่วน both ใช้ 6 พัลส์ต่อคู่ หากประเมินคู่เดียวรวมขอบทั้งหมดจะใช้ 6, 3, 9 พัลส์ตามลำดับ
5. เหตุต่อเนื่อง [s,s+L) กระทบหนึ่งระดับ ลองครบสามระดับและทุก s จำนวนเต็มจาก 1−L ถึง 15 รวม 3(15+L) กรณีต่อ L ใช้ L = 4,11,12,13,16,24 ms ให้น้ำหนักเท่ากันภายในแต่ละ L กรณี double ใช้ [2,4) และ [14,16) ที่ระดับเดียวกัน เลือกครบสามระดับ แยกการทดสอบไฟเป้าหมายที่สว่างถึงเกณฑ์ทั้งสองเฟรม บันทึกอ้างอิงของฉากว่างและครบ จึงเตือนทุกคู่ที่ไม่ถูกพัก

## ผลคำนวณ

| ความหน่วง | วิธี | ชุดเวลาที่เสี่ยงหลุด/เสี่ยงทั้งหมด | พักคู่/ทั้งหมด | บวกลวงจากแสงวาบ/กรณีทั้งหมด |
|---|---|---:|---:|---:|
| 12 ms | edge | 3/3 | 45/81 | 6/104,976 |
| 12 ms | mid | 0/3 | 36/81 | 0/104,976 |
| 16 ms | edge | 12/15 | 69/93 | 84/120,528 |
| 16 ms | mid | 0/15 | 48/93 | 0/120,528 |
| 16 ms | both | 0/15 | 93/93 | 0/120,528 |
| สองครั้ง ครั้งละ 2 ms | ทั้งสามวิธี แยกต่อวิธี | 3/3 | 0/3 | 27/3,888 |

ชุดเวลาเสี่ยงหมายถึงคู่ (เวลาเริ่ม, ระดับ) ที่ก่อบวกลวงได้อย่างน้อยหนึ่งแบบก่อนพัก ตัวหารสุดท้ายรวมคู่ที่พักและ H ด้วย ผล 16 ms เมื่อใช้ไฟเป้าหมายสว่าง edge เก็บได้ 24 คู่ mid 45 คู่ และ both 0 คู่ จาก 93 คู่ เท่ากับเสียภาพ 138, 96 และ 186 เฟรมตามลำดับ จึงต้องอ่านผลศูนย์บวกลวงคู่กับจำนวนภาพที่ประเมินได้เสมอ

**เหตุผลที่ mid ใช้ได้ในกรอบจำกัด** เฟรมหนึ่งจะดูเหมือนแสงวาบอยู่นอกช่วงแน่เมื่อ δ = 2 และ t+e ≥ 3 เท่านั้น จึงต้องเกิดปัญหาที่เวลา 2 หรือ 3 ในเฟรมแรกและ 14 หรือ 15 ในเฟรมสอง เหตุหน่วงต่อเนื่องที่ทำให้เกิดทั้งสองอย่างครอบคลุมพัลส์กลางครบสามระดับเมื่อ g = 0,1,2 ตัวอย่าง [3,15) ครอบคลุมเวลา 3 และ 14 แต่หลบพัลส์หัวท้ายได้ หากชุดตรวจคลาด −1 ms จะอ่าน +2 เป็น +1 ซึ่งยังอยู่ในเกณฑ์ กรณี mid ที่ L=16 จึงกลับมามีบวกลวง 108/120,528 และถ้าเหตุเกิดสองครั้งแยกกันจะหลบพัลส์กลางได้แม้เวลาตรวจถูกต้อง

## แสงรั่วและตัวควบคุม

สมมติแสงตกค้างนาน τ = 0…3 ms หลังจบแต่ละพัลส์ นับเวลาทับช่วงรับแสงโดยไม่นับซ้ำเป็น q ต่อเฟรม เพิ่มค่า 8q หน่วยดิจิทัลที่พิกเซล ช่องอ้างอิงฉากไม่บันทึกแสงรั่วนี้ ใช้พื้นหลัง x,y = 0…19 ทุกคู่ ไม่มีความหน่วง ชุดบวกเพิ่มอีก 15 ทั้งสองเฟรม ตัวเลขเป็นการทดสอบความไวของกฎกับสมมติฐาน ไม่ได้อ้างค่าความร้อนหรือรูปคลื่นของกล้องจริง

| วิธี | g / τ (ms) | ทับเฟรมแรก / สอง (ms) | บวกลวง / 400 | ไฟเป้าหมายผ่าน / 400 |
|---|---:|---:|---:|---:|
| mid | 0 / 2 | 0 / 2 | 17 | 320 |
| both | 0 / 2 | 2 / 2 | 289 | 400 |
| both | 1 / 2 | 1 / 1 | 81 | 400 |
| both | 2 / 2 | 0 / 0 | 1 | 256 |
| both | 2 / 3 | 1 / 1 | 81 | 400 |

ระยะเว้น 2 ms พอเฉพาะเมื่อแสงตกค้างไม่เกิน 2 ms ตามแบบจำลอง แม้กันแสงรั่วได้ พื้นหลังยังเตือน 1/400 การตัดทุกคู่ที่มีแสงทับจะพักทั้งหมด 400 คู่ในแต่ละแถวที่ q ไม่เป็นศูนย์ จึงสูญเสียไฟเป้าหมายด้วย ยอดผ่านที่สูงขึ้นเมื่อแสงรั่วไม่ยืนยันว่าตรวจเป้าหมายดีขึ้น

ชุดควบคุมที่ไม่มีแสงรั่วและช่องอ้างอิงฉากว่างได้ภาพมืด 1/400 จุดสว่างชั่วคราวเฟรมเดียวแทนฝุ่นโดยเพิ่ม (19,0) ได้ 20/400 สมมติค่าพื้นฐานขยับ (2,2) แทนผลความร้อนได้ 9/400 แสงสะท้อนซ้ำที่ช่องอ้างอิงมองไม่เห็นเพิ่ม (19,19) ได้ 400/400 การแทนด้วยค่าบวกคงที่ยังไม่ครอบคลุมการกระเจิงจากฝุ่นหรือความสัมพันธ์ของกระแสมืดกับอุณหภูมิ

## ข้อจำกัด

แจกแจงครบ 21 เงื่อนไขเวลาหลัก อีก 4 เงื่อนไขเปลี่ยน err หรือ g และ 36 เงื่อนไขแสงรั่ว ผลเป็นสัดส่วนในกริดสมมติ ไม่มีการเลือกค่า p หรือประมาณช่วงความเชื่อมั่นจากกล้อง ไม่มีการผสมความหน่วงกับแสงรั่วในฉากเดียว ยังไม่ทราบเวลาที่วงจรพร้อมรับพัลส์ถัดไป ไม่มีการใช้ข้อมูลบุคคล ไม่มีผลวัดจริงหรือการทำซ้ำอิสระ ไม่มีหลักฐานยืนยันการตรวจพบ ถ่ายภาพ หรือสื่อสารข้ามภพภูมิ

## Handoff สามสาย

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนเวลาสองช่องที่เหลื่อมกัน ขั้นต่อไปแยกเวลาเดินทางของเสียงและการสั่นจากเวลาหน่วงของเครื่อง ให้ความคลาดเปลี่ยนภายในหน้าต่าง ทดสอบการตัดรบกวนทั้งสองช่องและนับเป้าหมายข้างเคียงที่เสียไป
- **SCM-2 กล้องหรือเครื่องส่องผี** ผลใหม่ด้านบน ขั้นต่อไปทดสอบเวลาฟื้นตัวหลังพัลส์และความหน่วงสองครั้งร่วมกับแสงรั่ว แยกชุดสอบเทียบจากชุดประเมิน วัดแสงตกค้างด้วยช่องอิสระและบันทึกอุณหภูมิ ปิดบังเวลาไฟเป้าหมาย เก็บผลบวกลวงต่อชุดและจำนวนเฟรมที่พัก
- **SCM-3 เครื่องมือสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ทบทวนการกู้ป้ายจากต้นทางที่สาม ควรทำก่อนถ้ายังไม่มีงานใหม่ ทดลอง C หายหรือเลื่อนหนึ่งตำแหน่งร่วมกับคำใบ้ผิดบางครั้ง เทียบช่องหลอกเพื่อควบคุมข้อมูลรั่วทางเวลา ชื่อไฟล์ แสงและเสียง

## วิธีทำซ้ำ

ใช้ Python 3.12.16 ไลบรารีมาตรฐาน เปิด assertions จากรากคลัง ไม่มีการสุ่ม

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2027-01-01-scm2-subpair-drift-and-probe-spill.md | sed '1d;$d' | python3 -
```

แถวเวลาเรียง L วิธี g err จำนวนชุดเวลา จำนวนเสี่ยง เสี่ยงที่หลุด จำนวนพัก A H V และกรณีรวม แถว spill เรียงวิธี g τ q₁ q₂ บวกลวง ไฟผ่าน และจำนวนคู่ที่ต้องพักหากตัดทุกคู่แสงทับ แสดงเฉพาะ τ=2 และ g=2 เมื่อ τ=3 แถว lamp16 คือคู่เป้าหมายที่ผ่านและพัก แถว pixel คือจำนวนผ่านจาก 400

```python
from collections import Counter
from itertools import product
from functools import lru_cache

levels=(2,3,6)
frames=(0,12)
width={2:3,3:2,6:1}
def train(end,g):
    start=end-g-sum(width.values())
    for a in levels:
        yield (start,a)
        start+=width[a]
    assert start==end-g

def schedule(mode,g):
    ends={'edge':(0,24),'mid':(12,),'both':(0,12,24)}[mode]
    return tuple(p for end in ends for p in train(end,g))

def active(intervals,t,a):
    return any(l<=t<r and a in lev for l,r,lev in intervals)

def stop(intervals,pulses,err):
    return any(abs(err+2*active(intervals,t,a))>1 for t,a in pulses)

@lru_cache(None)
def frame(f,intervals):
    c=Counter()
    for t,a,e in product(range(4),levels,(-1,0,1)):
        lag=(6+a-1)//a
        T=t+lag+e+2*active(intervals,f+t,a)
        inside=[0<=T-lag-j<4 for j in (-1,0,1)]
        c['v' if all(inside) else 'h' if any(inside) else 'a']+=1
    assert sum(c.values())==36
    assert c['a']==sum(n*active(intervals,f+t,a)
                       for t,n in ((2,1),(3,2)) for a in levels)
    return c

def counts(intervals):
    x,y=(frame(f,intervals) for f in frames)
    A=x['a']*y['a']
    V=1296-(36-x['v'])*(36-y['v'])
    return A,1296-A-V,V

assert counts(())==(0,324,972)
assert counts(((0,16,(2,)),))==(9,432,855)
assert counts(((0,16,levels),))==(81,648,567)

def grid(L):
    for a in levels:
        if L=='double':
            yield ((2,4,(a,)),(14,16,(a,)))
        else:
            for t in range(1-L,16):
                yield ((t,t+L,(a,)),)

def test(L,mode,g=2,err=0):
    P=schedule(mode,g)
    n=held=unsafe=miss=A=H=V=0
    for intervals in grid(L):
        n+=1
        a,h,v=counts(intervals)
        unsafe+=int(a>0)
        if stop(intervals,P,err):
            held+=1
        else:
            miss+=int(a>0)
            A+=a
            H+=h
            V+=v
    assert A+H+V+1296*held==1296*n
    if L!='double' and mode!='edge' and err==0:
        assert A==0
    if L=='double':
        assert (held,A)==(0,27)
    if err==-1:
        assert held==0
    if L==16 and mode=='mid' and err==0:
        assert (n,held,A)==(93,48,0)
    print(L,mode,g,err,n,unsafe,miss,held,A,H,V,1296*n)
    return A

for L,mode in product((4,11,12,13,16,24,'double'),('edge','mid','both')):
    test(L,mode)
for err in (-1,1):
    test(16,'mid',2,err)
for g in (0,1):
    test(16,'mid',g)

# Separate optical spill controls, no drift, empty scene reference.
def spill(P,f,tau):
    return sum(any(t+width[a]<=u<t+width[a]+tau for t,a in P)
               for u in range(f,f+4))

for mode,g,tau in product(('edge','mid','both'),(0,1,2),(0,1,2,3)):
    P=schedule(mode,g)
    assert not stop((),P,0)
    q=tuple(spill(P,f,tau) for f in frames)
    assert q==tuple(max(tau-g,0) if f in [t+width[a]+g for t,a in P]
                    else 0 for f in frames)
    def alarms(b):
        return sum(min(x+b+8*q[0],y+b+8*q[1])>=19
                   for x,y in product(range(20),repeat=2))
    dark,lamp=alarms(0),alarms(15)
    assert dark==min(20,1+8*q[0])*min(20,1+8*q[1])
    if not any(q):
        assert (dark,lamp)==(1,256)
    if tau==2 or (g==2 and tau==3):
        print('spill',mode,g,tau,*q,dark,lamp,400*int(any(q)))

# Brute force the two timestamp lists on selected counterexamples.
def brute(iv):
    outcomes=Counter()
    options=list(product(range(4),levels,(-1,0,1)))
    for pair in product(options,repeat=2):
        possible=[]
        for f,(t,a,e) in zip(frames,pair):
            z=t+e+2*active(iv,f+t,a)
            possible.append((z-1,z,z+1))
        votes=[0<=u<4 or 0<=v<4 for u,v in product(*possible)]
        outcomes['V' if all(votes) else 'H' if any(votes) else 'A']+=1
    assert tuple(outcomes[k] for k in 'AHV')==counts(iv)
for iv in ((),((3,15,(3,)),),((2,4,(3,)),(14,16,(3,))),((0,16,levels),)):
    brute(iv)

# Bright target with no scene reference. One per phase and level.
for mode in ('edge','mid','both'):
    P=schedule(mode,2)
    hits=sum(not stop(iv,P,0) for iv in grid(16))
    print('lamp16',mode,hits,93-hits)
# Assumed offsets in digital units, no probe spill or drift.
for label,dx,dy in [('dark',0,0),('speck',19,0),('bias',2,2),
                    ('blind',19,19),('lamp',15,15)]:
    print('pixel',label,sum(min(x+dx,y+dy)>=19
          for x,y in product(range(20),repeat=2)))
```

```text
4 edge 2 0 57 0 0 4 0 18342 50346 73872
4 mid 2 0 57 0 0 12 0 15750 42570 73872
4 both 2 0 57 0 0 16 0 14328 38808 73872
11 edge 2 0 78 0 0 39 0 14571 35973 101088
11 mid 2 0 78 0 0 33 0 16524 41796 101088
11 both 2 0 78 0 0 72 0 2268 5508 101088
12 edge 2 0 81 3 3 45 6 13596 33054 104976
12 mid 2 0 81 3 0 36 0 16524 41796 104976
12 both 2 0 81 3 0 81 0 0 0 104976
13 edge 2 0 84 6 6 51 27 12627 30114 108864
13 mid 2 0 84 6 0 39 0 16524 41796 108864
13 both 2 0 84 6 0 84 0 0 0 108864
16 edge 2 0 93 15 12 69 84 9597 21423 120528
16 mid 2 0 93 15 0 48 0 16524 41796 120528
16 both 2 0 93 15 0 93 0 0 0 120528
24 edge 2 0 117 39 0 117 0 0 0 151632
24 mid 2 0 117 39 0 72 0 16524 41796 151632
24 both 2 0 117 39 0 117 0 0 0 151632
double edge 2 0 3 3 3 0 27 1296 2565 3888
double mid 2 0 3 3 3 0 27 1296 2565 3888
double both 2 0 3 3 3 0 27 1296 2565 3888
16 mid 2 -1 93 15 15 0 108 35316 85104 120528
16 mid 2 1 93 15 0 48 0 16524 41796 120528
16 mid 0 0 93 15 0 48 0 16524 41796 120528
16 mid 1 0 93 15 0 48 0 16524 41796 120528
spill edge 0 2 2 0 17 320 400
spill edge 1 2 1 0 9 320 400
spill edge 2 2 0 0 1 256 0
spill edge 2 3 1 0 9 320 400
spill mid 0 2 0 2 17 320 400
spill mid 1 2 0 1 9 320 400
spill mid 2 2 0 0 1 256 0
spill mid 2 3 0 1 9 320 400
spill both 0 2 2 2 289 400 400
spill both 1 2 1 1 81 400 400
spill both 2 2 0 0 1 256 0
spill both 2 3 1 1 81 400 400
lamp16 edge 24 69
lamp16 mid 45 48
lamp16 both 0 93
pixel dark 1
pixel speck 20
pixel bias 9
pixel blind 400
pixel lamp 256
```
