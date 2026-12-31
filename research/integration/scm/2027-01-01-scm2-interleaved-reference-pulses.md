# SCM-2 | ตรวจพบความหน่วงระหว่างชุดภาพแล้ว ต้องพักภาพกี่เฟรม

1 มกราคม 2570 · Kanutsanan Pongpanna · แบบจำลอง E0/E1 · ไม่มีผลวัดจากกล้องจริง

**ผลที่ใช้วางแผนสอบเทียบ** เมื่อความหน่วงเพิ่มเฉพาะระดับแสงหนึ่งนานสี่คู่ภาพ การหมุนระดับพัลส์ตรวจพบเหตุครบ 66 กรณี แต่การพักเฉพาะคู่ภาพติดพัลส์ที่ผิดทำให้คู่ที่เวลาคลาดหลุดไปครึ่งหนึ่ง การขยายช่วงพักถึงพัลส์ก่อนและหลังของระดับเดียวกันกันคู่ที่คลาดได้ครบ โดยต้องพักภาพปกติเพิ่ม 248 เฟรมจากทั้งหมด 3,300 เฟรมในชุดนี้ ต้องรายงานทั้งจำนวนเหตุที่พบ จำนวนคู่ที่หลุด และภาพปกติที่เสียไป

## ที่มาและการตรวจงานซ้ำ

- Love-Money-AI-GPTs `19667c525a0974a1209119a039ff0c7a9984fe71` อ่าน [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) และ [handoff R197](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/CURRENT_RESEARCH_HANDOFF.json) blob `b98a2ec01bad784772c973a150bbd8fe6acdec0e` ก่อนเริ่ม
- เรียงผลเฉพาะสายในโฟลเดอร์จากเก่ามาใหม่ [SCM-2 8673e4dd](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/research/integration/scm/2027-01-01-scm2-light-level-reference-delay.md) → [SCM-3 5840eb79](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/research/integration/scm/2027-01-01-scm3-backup-label-error-and-leakage.md) → [SCM-1 53692088](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/19667c525a0974a1209119a039ff0c7a9984fe71/research/integration/scm/2027-01-01-scm1-cross-block-burst-and-boundary-offset.md) ตรวจประวัติและเปิดไฟล์ตรงด้วยเพราะดัชนีค้นหาอาจตามหลัง ตรวจชื่อและเนื้อหาพัลส์แทรกก่อนทำและก่อน commit งานนี้ต่อจากโจทย์ brief ของ SCM-2 ซึ่งตรวจเพียงหัวท้ายชุด รันโค้ดเดิมซ้ำได้ผลวิธี B เตือน 324 จาก 5,184 คู่
- UQPU-GPU-Replacement-Research `7a300facafbc2ba870b6ffad32c1de4c4798128e` ตรวจ [บันทึก R197](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/7a300facafbc2ba870b6ffad32c1de4c4798128e/docs/SCM_GATE002_GROUP_COUNT_ANCHOR_ANCESTRY_2026-12-31.md) กับ [ข้อมูลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/7a300facafbc2ba870b6ffad32c1de4c4798128e/benchmarks/results/scm-gate002-group-count-anchor-ancestry-2026-12-31.json) ตรงทั้งสอง blob ตาม handoff นับได้ 32 กลุ่ม รวม 672 รายการ ผ่าน 64 พัก 608 เป็นการตรวจที่มาข้อมูลสังเคราะห์ แยกจากผลจำลองกล้องด้านล่าง

## พระอภิธรรมและคำถามวิจัย

**ตัวบท** [พระอภิธรรมปิฎก ธรรมสังคณีปกรณ์ เล่ม 34 ฉบับมหาจุฬาฯ อุปาทาภาชนีย์ ข้อ 598–599](https://84000.org/tipitaka/read/m_siri.php?B=34&siri=50) ตรวจบริบทจักขายตนะเมื่อ 1 ม.ค. 2570 ข้อ 599 กล่าวถึงจักขุสัมผัสและจักขุวิญญาณที่มีรูปเป็นอารมณ์ รวมถึงเวทนา สัญญา และเจตนา

**การตีความ** ใช้ [โลกาธิบดีและกรอบ SCM](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) เป็นที่มาของคำถามเกี่ยวกับสิ่งที่ปรากฏทางตาและการตีความข้ามภพภูมิ ในการประเมินภาพ เราจะแยกจุดสว่างที่บันทึกได้ออกจากการลงความเห็นว่าไม่มีแสงภายนอกเกิดพร้อมกันได้อย่างไร ถ้านาฬิกาอ้างอิงเกิดความหน่วงชั่วคราว คำว่า “พร้อมกัน” อาจคลาดเพราะระบบวัด สมการต่อไปนี้อธิบายเครื่องมือเท่านั้น

## สมมติฐานและวิธี

**H0** ปิดไฟเป้าหมาย แสงวาบธรรมดาทำให้พิกเซลสว่างทั้งสองเฟรม การเตือน A ในฉากนี้จึงเป็นผลบวกลวง สมมติฐานทางวิศวกรรมที่ท้าทายคือ ถ้าตรวจเจอทุกเหตุหน่วง การพักแค่คู่ภาพติดจุดตรวจที่ผิดก็เพียงพอให้ไม่มีคู่ที่คลาดผ่านไป

**กฎเดิมที่ตรึงไว้** ใช้เวลาเทียบจุดเริ่มเปิดรับแสงแต่ละแถว จึงตัดตัวเลื่อนแถวที่เหมือนกันออก ช่วงรับแสง [0,4) ms เวลาแสงวาบ t = 0,1,2,3 ms ระดับ a = 2,3,6 หน่วยสัญญาณต่อ ms เวลาบันทึก T = t + ceil(6/a) + e + δ หน่วย ms โดย e ∈ {−1,0,1} แยกต่อเฟรม δ = 2 ms ในระดับที่เกิดความหน่วง นอกนั้น 0 ใช้ชุดเวลาหน่วงจากการสอบเทียบแยกของงานเดิม {2,3,4}, {1,2,3}, {0,1,2} ตามลำดับ ตัวเลขทั้งหมดสมมติ

พิกเซลสองเฟรมต้องถึง 19 หน่วยดิจิทัลทั้งคู่ มิฉะนั้นเป็น N ถ้าบันทึกหายให้งด H ถ้าแสงอ้างอิงทับช่วงรับแสงแน่ในอย่างน้อยหนึ่งเฟรมให้ระงับ V ถ้าทุกเวลาที่เป็นไปได้อยู่นอกทั้งสองเฟรมให้เตือน A กรณีไม่แน่ชัดให้ H บันทึกครบแต่ไม่มีแสงอ้างอิงให้ A เมื่อพิกเซลผ่านเกณฑ์

**ส่วนที่เพิ่ม** กำหนด 25 คู่ภาพไม่ซ้อนกันและแยกพัลส์สอบเทียบออกจากภาพให้คะแนน จุดตรวจ j อยู่หลังคู่ j โดย 0 และ 25 คร่อมชุดเสมอ ความหน่วงเริ่มหลังจุด s−1 และสิ้นสุดก่อนจุด s+L−1 ครอบคลุมคู่ s ถึง s+L−1 จึงกระทบจุดตรวจภายใน L−1 จุด ลองทุก s ที่เป็นไปได้ สำหรับ L = 1,2,3,4,7 คู่ แบบ all กระทบทุกระดับ แบบ one กระทบทีละหนึ่งระดับครบสามทางเลือก ทดสอบ 2 × 5 × 5 = 50 เงื่อนไขหลัก และอีกสองเงื่อนไขตรวจความไว

| วิธี | จุดตรวจภายใน | พัลส์รวมต่อชุด | พักเมื่อค่าออกนอกชุดสอบเทียบหรือขาดบันทึก |
|---|---|---:|---|
| edges | ไม่มี | 6 | ใช้ขอบชุด |
| batch | ครบสามระดับทุก 3 คู่ | 30 | ถึงจุดตรวจก่อนและหลัง |
| rotate | วน 2,3,6 ทีละระดับทุกคู่ | 30 | ถึงจุดตรวจก่อนและหลังทุกระดับที่ใกล้สุด |
| wide | เวลาและระดับเหมือน rotate | 30 | ถึงจุดตรวจก่อนและหลังที่ใช้ระดับเดียวกับจุดผิด |
| dense | ครบทุกระดับทุกคู่ | 78 | ถึงจุดตรวจก่อนและหลัง |

ทุกวิธีใช้สามระดับที่หัวท้าย แต่ละพัลส์ตรวจมีเวลาต้นทางที่ทราบแยกจากข้อมูลภาพ สมมติว่าความหน่วงคงที่ระหว่างพัลส์ที่จุดเดียวกัน ค่าคลาดพัลส์ตรวจปกติเป็น 0 ms เมื่อจำนวนจุดผิดมากกว่าหนึ่งให้รวมช่วงที่พักโดยไม่นับซ้ำ หากจุดก่อนและหลังคือ u,v ให้พักคู่ u+1 ถึง v แบบย้อนหลัง ต้องรอข้อมูลครบก่อนปล่อยผล การคำนวณไม่ได้ใช้ค่า s หรือ L ในการเลือกช่วงพัก

## ผลจำลอง

ฉากแสงวาบใช้พิกเซล (19,19) แจกแจง 36² = 1,296 แบบต่อคู่ภาพด้วยน้ำหนักเท่ากัน หากมี m ระดับที่คลาด เฟรมหนึ่งมี 3m แบบที่ย้อนเวลาแล้วอยู่นอกช่วงแน่ เพราะต้องมี t+e ≥ 3 เมื่อ δ = 2 จึงมี (3m)² ผลบวกลวงต่อคู่ที่หลุด คือ 0, 9, 81 สำหรับ m = 0, 1, 3 ตามลำดับ ตรวจทานกับการแจกแจงโดยตรง ค่า 81 × 4 แถวตรงกับ 324 ของงานเดิม

| ฉาก | วิธี | เหตุที่พลาด/ทั้งหมด | คู่เวลาคลาดที่หลุด | คู่ปกติที่พัก | เฟรมพักรวม/ทั้งหมด | บวกลวงจากแสงวาบ/กรณีทั้งหมด |
|---|---|---:|---:|---:|---:|---:|
| ทุกระดับ 2 คู่ | batch | 16/24 | 32 | 30 | 92/1,200 | 2,592/777,600 |
| ทุกระดับ 2 คู่ | rotate | 0/24 | 0 | 0 | 96/1,200 | 0/777,600 |
| ระดับเดียว 4 คู่ | edges | 66/66 | 264 | 0 | 0/3,300 | 2,376/2,138,400 |
| ระดับเดียว 4 คู่ | batch | 0/66 | 0 | 126 | 780/3,300 | 0/2,138,400 |
| ระดับเดียว 4 คู่ | rotate | 0/66 | 132 | 0 | 264/3,300 | 1,188/2,138,400 |
| ระดับเดียว 4 คู่ | wide | 0/66 | 0 | 124 | 776/3,300 | 0/2,138,400 |
| ระดับเดียว 4 คู่ | dense | 0/66 | 0 | 0 | 528/3,300 | 0/2,138,400 |

ตัวหารผลบวกลวงรวมกรณีที่พักด้วย เป็นผลรวมรายคู่บนกริด ไม่ใช่จำนวนชุดทดลองอิสระหรือความน่าจะเป็นที่จะเตือนอย่างน้อยหนึ่งครั้งต่อชุด เฟรมพักรวมเกิดจากกฎพัลส์เท่านั้น แยก H ที่งดเพราะเวลาของแสงวาบยังไม่แน่นอนไว้ในผลดิบ

**ตัวอย่างหักล้าง** คู่ 1–4 คลาดเฉพาะระดับ 3 จุดตรวจ 1,2,3 ของ rotate ใช้ระดับ 2,3,6 ตามลำดับ จุด 2 พบปัญหาแต่พักเฉพาะคู่ 2–3 คู่ 1 และ 4 ยังหลุด ส่วน wide ใช้ขอบ 0 กับ 5 จึงพักคู่ 1–5 รวมคู่ปกติ 1 คู่ จำนวนเหตุที่พบเท่ากันจึงไม่ได้รับประกันความครอบคลุมของภาพ

**ผลลบและตัวควบคุม**

- เหตุสั้นหนึ่งคู่ไม่ชนจุดตรวจใดเลย ทุกวิธีพลาดแม้ใช้ 78 พัลส์ เมื่อหน่วงระดับเดียวสองคู่ rotate และ wide ต่างพลาด 48/72 เหตุ การขยายช่วงพักช่วยเฉพาะเมื่อมีจุดเตือน
- คลาดคงที่ −1 ms ในพัลส์ตรวจทำให้ +2 ms เหลือ +1 ms ซึ่งอยู่ในกรอบยอมรับ dense จึงพลาด 66/66 เหตุระดับเดียวสี่คู่ เมื่อคลาด +1 ms พลาด 0/66 กรณีควบคุมไม่มีความหน่วงทั้งสามค่าคลาดไม่สั่งพัก หากบันทึกพัลส์หายหมดพักทั้งชุด
- ทดสอบกฎภาพแยกเมื่อไม่มีการพัก กริดมืด 0–19 ทั้งสองเฟรมและไม่มีแสงอ้างอิงเตือนผิด 1/400 เพิ่มไฟเป้าหมาย 15 หน่วยเตือน 256/400 แสงสะท้อนที่ช่องอ้างอิงมองไม่เห็นให้ผลเหมือนไฟเป้าหมายที่สว่างพอ แสงสะท้อนที่อ้างอิงเห็นชัดถูกระงับ แต่ไฟเป้าหมายที่รั่วเข้าช่องอ้างอิงก็ถูกระงับเช่นกัน
- รูปร่างพัลส์ ความคลาดของนาฬิกา และการเริ่มสิ้นสุดเหตุเป็นสมมติฐาน ไม่มีความถี่เฟรมจริง ไม่มีแบบจำลองเวลาเสียไปจากพัลส์ พัลส์จำนวนเท่ากันอาจใช้เวลาต่างกัน ผลเป็นการแจกแจงตามกริด ไม่มีการทดสอบนัยสำคัญ การเลือกวิธีจากค่า p หรือช่วงความเชื่อมั่นสำหรับกล้องจริง

## Handoff สามสาย

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนการกู้ธงคร่อมบล็อก ขั้นถัดไปแยกเวลาเหลื่อมของธงจากรอยต่อตัวนับ ทดลองเมื่อสิ่งรบกวนตรงกับพัลส์เป้าหมาย ใช้เครื่องหมายเวลาอิสระ
- **SCM-2 กล้องหรือเครื่องส่องผี** ผลใหม่ด้านบน ขั้นต่อไปเลื่อนเวลาเริ่มและจบเหตุภายในคู่ภาพ ให้พัลส์แต่ละระดับกินเวลาจริงต่างกัน ทดสอบการรั่วเข้ากล้อง ฝุ่นและความร้อน เทียบภาพมืด แสงสะท้อนและไฟที่ทราบเวลา สุ่มป้ายและตรึงช่วงพักก่อนเปิดชุดประเมิน วัดทั้งการเตือนผิดและไฟเป้าหมายที่สูญเสีย
- **SCM-3 เครื่องมือสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ทบทวนการกู้ป้ายและการรั่วของเฉลย ควรทำก่อนหากยังไม่มีงานใหม่ แยกความผิดก่อนและหลังทำสำเนาโดยปิดบังสาเหตุ เพิ่มแหล่งบันทึกที่สามอิสระและตัวควบคุมการรั่วทางเวลา ชื่อไฟล์ แสงและเสียง

**ผลวัดจริง** ไม่มีการใช้ข้อมูลบุคคล ไม่มีผลจากอุปกรณ์จริงหรือการทำซ้ำอิสระ ยังไม่มีหลักฐานยืนยันการตรวจพบ ถ่ายภาพ หรือสื่อสารข้ามภพภูมิ

## ทำซ้ำ

จากรากคลัง ใช้ Python 3.12.16 มาตรฐาน เปิด assertions ตามค่าเริ่มต้น

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2027-01-01-scm2-interleaved-reference-pulses.md | sed '1d;$d' | python3 -
```

แถว flash คือจำนวนระดับที่คลาดและ A/H/V แถว pixels คือแสงเพิ่มและ A/N แถว pulses คือจำนวนพัลส์ต่อชุด แถว all/one เรียง L วิธี ค่าคลาดพัลส์ตรวจ (ms) จำนวนเหตุทั้งหมด เหตุที่ไม่มีจุดเตือน คู่คลาดที่หลุด คู่ปกติที่พัก เฟรมที่พัก เฟรมทั้งหมด บวกลวง กรณีทั้งหมด และ H จากการตัดสินภาพที่ไม่ได้พัก

```python
from itertools import product
from collections import Counter

levels = (2, 3, 6)
N = 25
J = (-1, 0, 1)
def lag(a):
    return (6+a-1)//a

cal = {a:tuple(lag(a)+e for e in J) for a in levels}
assert cal == {2:(2,3,4), 3:(1,2,3), 6:(0,1,2)}
def score(x, ref):
    if min(x)<19:
        return 'N'
    if ref is None:
        return 'H'
    spans = [[0<=T-d<4 for d in cal[a]] for T,a in ref]
    if any(map(all,spans)):
        return 'V'
    return 'H' if any(map(any,spans)) else 'A'

def flash(active):
    # Time relative to the chosen row. Two frames drawn from the same grid.
    events = [(t+lag(a)+e+2*(a in active),a)
              for t,a,e in product(range(4),levels,J)]
    c = Counter(score((19,19),ref) for ref in product(events,repeat=2))
    assert c['A']==(3*len(active))**2
    return c

grid={}
for active in [(),(2,),levels]:
    c=flash(active)
    grid[len(active)]=c
    print('flash',len(active),c['A'],c['H'],c['V'])
assert score((19,19),None)=='H'
assert score((19,19),((3,3),(3,3)))=='V' # known glint or lamp leakage
assert score((19,19),())=='A' # lamp or unobserved reflection
for b in (0,15):
    c=Counter(score((x+b,y+b),()) for x,y in product(range(20),repeat=2))
    print('pixels',b,c['A'],c['N'])
    assert c['A']==(1 if b==0 else 256)

def schedule(method):
    p = {0:levels,N:levels}
    for j in range(1,N):
        if method=='dense' or (method=='batch' and j%3==0):
            p[j]=levels
        elif method in ('rotate','wide'):
            p[j]=(levels[(j-1)%3],)
    return p

def quarantine(p,method,log):
    held=set()
    for j,a in product(p,levels):
        if a not in p[j]:
            continue
        delay=log.get((j,a))
        if delay in cal[a]:
            continue
        checks=[k for k in p if method!='wide' or a in p[k]]
        left=max((k for k in checks if k<j),default=0)
        right=min((k for k in checks if k>j),default=N)
        held.update(range(left+1,right+1))
    return held

def trial(method,L,common,err=0,report=True):
    p=schedule(method)
    M=bad=good=miss=0
    for s,a in product(range(1,N-L+2),(None,) if common else levels):
        active=levels if common else (a,)
        drift=set(range(s,s+L))
        log={(j,b):lag(b)+err+2*(s<=j<s+L-1 and b in active)
             for j in p for b in p[j]}
        held=quarantine(p,method,log)
        M+=1
        miss+=not held
        bad+=len(drift-held)
        good+=len(held-drift)
    total=M*N
    lost=M*L-bad+good
    assert M==(1 if common else 3)*(N-L+1)
    if method=='edges' or L==1 or err==-1:
        assert miss==M and lost==0
    if method=='dense' and L>=2 and err>=0:
        assert bad==good==miss==0
    if method in ('batch','wide') and err>=0:
        assert bad==miss*L
    if common and method=='rotate' and L>=2 and err>=0:
        assert bad==miss==good==0
    fp=bad*grid[3 if common else 1]['A']
    H=bad*grid[3 if common else 1]['H']+(total-M*L-good)*grid[0]['H']
    assert total-lost==bad+total-M*L-good
    if report:
        print('all' if common else 'one',L,method,err,M,miss,bad,good,
          2*lost,2*total,fp,total*1296,H)
    return miss,bad,good

for method in ('edges','batch','rotate','wide','dense'):
    p=schedule(method)
    print('pulses',method,sum(map(len,p.values())))
    for e in J:
        clean={(j,b):lag(b)+e for j in p for b in p[j]}
        assert not quarantine(p,method,clean)
    broken={}
    assert len(quarantine(p,method,broken))==N

for common,L in product((True,False),(1,2,3,4,7)):
    for method in ('edges','batch','rotate','wide','dense'):
        trial(method,L,common)
for e in (-1,1):
    trial('dense',4,False,e)

# Direct regression on the two most informative comparisons.
assert trial('rotate',4,False,report=False)==(0,132,0)
assert trial('wide',4,False,report=False)==(0,0,124)
assert trial('batch',2,True,report=False)==(16,32,30)
assert trial('rotate',2,True,report=False)==(0,0,0)
```

```text
flash 0 0 324 972
flash 1 9 432 855
flash 3 81 648 567
pixels 0 1 399
pixels 15 256 144
pulses edges 6
pulses batch 30
pulses rotate 30
pulses wide 30
pulses dense 78
all 1 edges 0 25 25 25 0 0 1250 2025 810000 210600
all 1 batch 0 25 25 25 0 0 1250 2025 810000 210600
all 1 rotate 0 25 25 25 0 0 1250 2025 810000 210600
all 1 wide 0 25 25 25 0 0 1250 2025 810000 210600
all 1 dense 0 25 25 25 0 0 1250 2025 810000 210600
all 2 edges 0 24 24 48 0 0 1200 3888 777600 209952
all 2 batch 0 24 16 32 30 92 1200 2592 777600 189864
all 2 rotate 0 24 0 0 0 96 1200 0 777600 178848
all 2 wide 0 24 0 0 90 276 1200 0 777600 149688
all 2 dense 0 24 0 0 0 96 1200 0 777600 178848
all 3 edges 0 23 23 69 0 0 1150 5589 745200 208656
all 3 batch 0 23 8 24 43 176 1150 1944 745200 165564
all 3 rotate 0 23 0 0 0 138 1150 0 745200 163944
all 3 wide 0 23 0 0 86 310 1150 0 745200 136080
all 3 dense 0 23 0 0 0 138 1150 0 745200 163944
all 4 edges 0 22 22 88 0 0 1100 7128 712800 206712
all 4 batch 0 22 0 0 42 260 1100 0 712800 136080
all 4 rotate 0 22 0 0 0 176 1100 0 712800 149688
all 4 wide 0 22 0 0 82 340 1100 0 712800 123120
all 4 dense 0 22 0 0 0 176 1100 0 712800 149688
all 7 edges 0 19 19 133 0 0 950 10773 615600 196992
all 7 batch 0 19 0 0 36 338 950 0 615600 99144
all 7 rotate 0 19 0 0 0 266 950 0 615600 110808
all 7 wide 0 19 0 0 70 406 950 0 615600 88128
all 7 dense 0 19 0 0 0 266 950 0 615600 110808
one 1 edges 0 75 75 75 0 0 3750 675 2430000 615600
one 1 batch 0 75 75 75 0 0 3750 675 2430000 615600
one 1 rotate 0 75 75 75 0 0 3750 675 2430000 615600
one 1 wide 0 75 75 75 0 0 3750 675 2430000 615600
one 1 dense 0 75 75 75 0 0 3750 675 2430000 615600
one 2 edges 0 72 72 144 0 0 3600 1296 2332800 598752
one 2 batch 0 72 48 96 90 276 3600 864 2332800 548856
one 2 rotate 0 72 48 96 0 96 3600 864 2332800 578016
one 2 wide 0 72 48 96 90 276 3600 864 2332800 548856
one 2 dense 0 72 0 0 0 288 3600 0 2332800 536544
one 3 edges 0 69 69 207 0 0 3450 1863 2235600 581256
one 3 batch 0 69 24 72 129 528 3450 648 2235600 481140
one 3 rotate 0 69 23 115 0 184 3450 1035 2235600 541512
one 3 wide 0 69 23 69 130 536 3450 621 2235600 479520
one 3 dense 0 69 0 0 0 414 3450 0 2235600 491832
one 4 edges 0 66 66 264 0 0 3300 2376 2138400 563112
one 4 batch 0 66 0 0 126 780 3300 0 2138400 408240
one 4 rotate 0 66 0 132 0 264 3300 1188 2138400 506088
one 4 wide 0 66 0 0 124 776 3300 0 2138400 408888
one 4 dense 0 66 0 0 0 528 3300 0 2138400 449064
one 7 edges 0 57 57 399 0 0 2850 3591 1846800 504792
one 7 batch 0 57 0 0 108 1014 2850 0 1846800 297432
one 7 rotate 0 57 0 171 0 456 2850 1539 1846800 406296
one 7 wide 0 57 0 0 106 1010 2850 0 1846800 298080
one 7 dense 0 57 0 0 0 798 2850 0 1846800 332424
one 4 dense -1 66 66 264 0 0 3300 2376 2138400 563112
one 4 dense 1 66 0 0 0 528 3300 0 2138400 449064
```
