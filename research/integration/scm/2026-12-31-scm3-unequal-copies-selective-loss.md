# SCM-3 | เมื่อลบข้อมูลสี่แถวเท่ากัน แต่เลือกตำแหน่งหลังเห็นคะแนน

31 ธันวาคม 2569 · Kanutsanan Pongpanna · E0/E1 · ข้อมูลสังเคราะห์ทั้งหมด

**ข้อเสนอ** เก็บผังรหัสเป้าหมาย คำทายที่ล็อกแล้ว และจำนวนระเบียนที่คาดไว้ก่อนเปิดเฉลย ตรวจจำนวนเป้าหมายที่หายทั้งชุดแยกจากจำนวนสำเนาที่หาย ถ้ากู้หลักฐานต้นทางไม่ได้และค่าที่หายอาจเปลี่ยนข้อสรุป ให้งดตัดสินและบันทึกสาเหตุ อย่านับการงดเป็นผลลบ

## เหตุผลที่ทำรอบนี้

ตรวจ [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) กับ [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) และ [CURRENT_RESEARCH_HANDOFF R162](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/CURRENT_RESEARCH_HANDOFF.json) ที่ Love-Money-AI-GPTs `33b3d744a350b80cdedc335ed9275a0344a387c3` (handoff blob `d3cc4319ff2d9a6acd3ee04d85cb1b50a7b54470`) ก่อนเริ่ม ลำดับผลงานเฉพาะสายในโฟลเดอร์นี้จากเก่าไปใหม่คือ [SCM-3 สลับป้าย](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/research/integration/scm/2026-12-31-scm3-target-vs-record-permutation.md) 2041204c → [SCM-1 ตัวนับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/research/integration/scm/2026-12-31-scm1-counter-skew-clipping.md) 2164718e → [SCM-2 แสงอ้างอิง](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/33b3d744a350b80cdedc335ed9275a0344a387c3/research/integration/scm/2026-12-31-scm2-row-timing-reference-light.md) 34715441 ตรวจ blob ตรงทั้งสาม จึงต่อโจทย์ SCM-3 ที่ค้างเรื่องจำนวนสำเนาไม่เท่ากันและการหายตามคะแนน โดยตรึงการจับคู่ตลอด ห้ามเปลี่ยนตำแหน่งคำทาย

UQPU `5a5d0baf3234da6234370f5411ecbf244107452b` ตรวจ [GATE-002](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/5a5d0baf3234da6234370f5411ecbf244107452b/docs/SCM_GATE_002_BLINDED_DECODER_PAREIDOLIA_BENCHMARK_2026-09-28.md), [R162](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/5a5d0baf3234da6234370f5411ecbf244107452b/docs/SCM_GATE002_BOUNDARY_MARGIN_SCOPE_2026-12-31.md) และ [ข้อมูลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/5a5d0baf3234da6234370f5411ecbf244107452b/benchmarks/results/scm-gate002-boundary-margin-scope-2026-12-31.json) สองรายการหลังตรงกับ blob ใน handoff นับผลตรวจขอบเขตสังเคราะห์ได้ 352 กรณี ผ่าน 64 พัก 288 รวมถึง missing-margin-hold 32 และ missing-key-hold 32 นำหลักการแยกค่าที่หายจากค่าศูนย์มาใช้ การทดลองข้างล่างใช้ชุดป้ายสมดุลเดิมของ SCM-3 แยกจากชุดทดสอบ UQPU และไม่เปลี่ยนเกณฑ์ GATE-002

## ที่มาของคำถาม

- **พระอภิธรรม** ธรรมสังคณีปกรณ์ พระไตรปิฎกเล่ม 34 ฉบับไทยบน 84000 ตอน [วิญญาณ ๕ ที่เป็นกุศลวิบาก](https://84000.org/tipitaka/read/v.php?A=3023&B=34&Z=3314) กล่าวถึงจักขุวิญญาณที่มีรูปเป็นอารมณ์ และ [ข้อ 341 หน้า 123](https://84000.org/tipitaka/read/byitem.php?book=34&item=341&items=1&pagebreak=0&preline=0) อธิบายสัญญาในแง่การจำที่สัมพันธ์กับสัมผัสทางตา ตรวจข้อความสองส่วนจากดัชนี 31 ธ.ค. 2569 การเปิดหน้าเต็มซ้ำไม่สำเร็จ จึงจำกัดการอ้างถึงส่วนที่ตรวจได้ [กรอบโลกาธิบดีเล่ม 2](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) รักษาคำถามเรื่องการสื่อสารระหว่างภพภูมิไว้
- **การตีความของผู้วิจัย** ถ้าผู้ประเมินเห็นเฉพาะสัญลักษณ์ที่จำแนกได้ตรงกับเฉลย ความแม่นยำที่เห็นเกิดจากการรับข้อมูลหรือการเลือกสิ่งที่เก็บไว้ได้เพียงใด การจำแนกนี้เป็นแรงตั้งคำถามเท่านั้น กลไกการคัดทิ้งและการทดสอบทางสถิติเป็นสมมติฐานของผู้วิจัย

## การออกแบบและเกณฑ์

H0 ไม่มีทางส่งข้อมูลจากเป้าหมายสู่ผู้ทาย ตรึงคำทาย 1111100000 ที่รหัส 0–9 ก่อนเปิดเฉลย สุ่มป้ายหนึ่งห้าตัวและศูนย์ห้าตัวโดยให้ทุกการจัดวาง C(10,5)=252 แบบมีน้ำหนักเท่ากัน บิตจึงขึ้นต่อกันจากยอดรวมที่ตรึงไว้ ตัวเลือกที่จงใจเห็นคะแนนทำงานหลังคำทายถูกตรึง และใช้เพื่อทดสอบอคติเท่านั้น

- **full** จำนวนระเบียนต่อรหัสรวมต้นฉบับคือ (2,2,2,2,3) ซ้ำสองครั้ง รวม 22 แถว
- **partial** ลบสำเนาดัชนี 1 ของรหัส 0,1,5,6 เหลือ 18 แถวและครบ 10 รหัส
- **pairs m** ลบทุกแถวของสองรหัส เหลือ 18 แถวและ 8 รหัส เลือกจาก m คู่แรกของ {0,1,2,3} × {5,6,7,8} เรียงตามตัวหน้าแล้วตัวหลัง เลือกคู่ที่มีจำนวนคำตอบถูกน้อยที่สุด ถ้าเสมอใช้คู่แรก m=1 คือการลบตายตัว ส่วน m=2…16 จำลองการเลือกหลังเห็นคะแนน ทดสอบคู่ตายตัวอีกทุกตำแหน่งเพื่อตรวจความสมมาตร

ทดสอบทางเดียวที่ 0.05 รวมคะแนนเสมอ ใช้เศษส่วนตรง ไม่มีการสุ่มตัวอย่างหรือช่วงความเชื่อมั่นจากข้อมูลวัด เปรียบเทียบ 18 ฉากบนชุดป้ายเดียวกันเพื่อสอบเทียบวิธี ไม่มีการเลือกค่า p ต่ำสุดข้ามฉากเพื่ออ้างผลจริง

1. **นับแถว / รวมรหัส** ใช้หาง Fisher เมื่อมี n รายการ คำทายเป็นหนึ่ง u รายการ ป้ายเป็นหนึ่ง v รายการ และทั้งคู่เป็นหนึ่ง k รายการ คำนวณผลรวม C(u,j)C(n−u,v−j)/C(n,v) ตั้งแต่ j=k ถึง min(u,v) การนับทุกแถวแยกกันเป็นตัวควบคุมที่จงใจผิด การรวมรหัสที่เหลือยังตั้งสมมติฐานว่าป้ายที่เหลือสลับได้ภายใต้ยอดรวมย่อย ซึ่งอาจเสียไปเมื่อคัดตามคะแนน
2. **ทำซ้ำกฎคัด** เมื่อรู้กลไกการหายครบ ให้คำนวณจำนวนที่ทายถูก S หลังคัดใหม่ทุกครั้งใน 252 แบบ แล้วหารจำนวนแบบที่ S ไม่น้อยกว่าที่เห็นด้วย 252 วิธีนี้ใช้คะแนนถูกแบบไม่ตรึงยอดป้ายหลังคัด จึงอาจให้ผลต่างจาก Fisher แม้ลบตำแหน่งตายตัว เช่น pairs1 มี 2 แบบถูก 8 และ 8 แบบถูก 7 จึงผ่านรวม 10 แบบ ส่วน Fisher ผ่านเฉพาะถูก 8 ทั้งหมด ห้ามใช้กฎคัดที่เดาภายหลังแทนกลไกที่ไม่ทราบ
3. **ขอบเขตเมื่อไม่ทราบกฎคัด** ถ้ารหัสถูกต้องและป้ายเดิมสมดุล ลองเติมทุกชุดที่สอดคล้องกับป้ายที่เหลือ หาค่า p ต่ำสุดและสูงสุดของ Fisher เต็ม 10 รหัส ผ่านเมื่อทุกค่าผ่าน งดเมื่อค่าคร่อมเกณฑ์ และไม่ผ่านเมื่อทุกค่าเกินเกณฑ์ เป็นขอบเขตการตัดสินของชุดเต็ม ไม่ถือว่าค่าที่หายเป็นคำตอบผิด ใช้เพื่อวิเคราะห์ความไวเท่านั้น หากรหัสผิดหรือไม่สามารถยืนยันผังเดิมได้ให้พักทั้งชุดตามกติกาเดิม

## ผลคำนวณใหม่

จำนวนชุดที่ผ่านภายใต้ H0 หรือบวกลวงต่อ 252 แบบ คอลัมน์สุดท้ายแยกการงดตัดสินออกจากการไม่ผ่าน

| ฉาก | นับแถว | รวมรหัส | ทำซ้ำกฎคัด | ขอบเขต ผ่าน / งด / ไม่ผ่าน |
|---|---:|---:|---:|---:|
| full | 26 | 1 | 1 | 1 / 0 / 251 |
| partial | 22 | 1 | 1 | 1 / 0 / 251 |
| pairs1 | 28 | 2 | 10 | 0 / 2 / 250 |
| pairs11 | 60 | 12 | 12 | 0 / 12 / 240 |
| pairs12 | 60 | 13 | 0 | 0 / 13 / 239 |
| pairs16 | 61 | 17 | 0 | 0 / 17 / 235 |

**จุดที่อัตราบวกลวงเกิน 5%** สำหรับการรวมรหัสที่เหลือ ถูก 8/8 ได้ p=1/70 ส่วนถูก 7/8 ได้ 4/56 ซึ่งเกิน 0.05 การได้เต็มเกิดได้จากชุดที่ถูกทั้งสิบแต่แรกหนึ่งแบบ หรือชุดที่ผิดเพียงสองตำแหน่งตรงกับคู่ที่เลือกทิ้ง มีหนึ่งแบบต่อคู่ จึงผ่าน (m+1)/252 ของชุด H0 การลบตายตัวทุกคู่ให้ 2/252 (0.79%) ส่วนการเลือกจาก 16 คู่ให้ 17/252 (6.75%) จุดข้ามเกณฑ์เกิดที่ 12 ตัวเลือกในแบบจำลองนี้เท่านั้น ถ้าถือแต่ละแถวเป็นอิสระใน pairs16 จะผ่านถึง 61/252 (24.21%)

**ผลลบ** เมื่อทำซ้ำกฎคัดที่ m≥12 แม้คะแนนสูงสุดยังได้ p≥13/252 จึงไม่มีคะแนนใดผ่าน การไม่มีบวกลวงมาพร้อมกับการไม่มีโอกาสตรวจพบด้วยเกณฑ์นี้ ส่วนการเติมกลับเมื่อเห็น 8/8 ให้ค่าที่เป็นไปได้ 1/252 หรือ 13/126 จึงต้องงดตัดสินทั้ง 17 ชุดใน pairs16 ที่ดูเหมือนผ่าน

**ตัวควบคุมบวกและการรั่ว** จำลองการคัดลอกเฉลยเป็นคำทายเพื่อให้ตรงทุกตำแหน่ง เมื่อต้นทางครบผ่าน 252/252 แต่เมื่อลบหนึ่งรหัสของแต่ละป้ายครบ 25 คู่ต่อชุด ขอบเขตต้องงดทั้ง 6,300 กรณี เป็นการตรวจความไวต่อรหัสที่หายโดยไม่จำกัดจำนวนแถวในส่วนควบคุมนี้ การเห็นเฉลยรั่วให้คะแนนเดียวกับช่องส่งที่สมบูรณ์ วิธีทางสถิตินี้ระบุที่มาของข้อมูลไม่ได้

## ทำซ้ำ

ที่รากคลังใช้ Python 3.12.16 มาตรฐาน เปิด assertions โปรแกรมตรวจหาง Fisher เต็มเทียบกับการจัดป้ายโดยตรง ตรวจว่าผลเต็มอยู่ในขอบเขตที่เติมกลับ และตรวจทั้ง 16 ขนาดของชุดตัวเลือก

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2026-12-31-scm3-unequal-copies-selective-loss.md | sed '1d;$d' | python3 -
```

```python
from itertools import combinations, product
from math import comb
from fractions import Fraction as F
from collections import Counter

I = range(10)
G = (1,)*5 + (0,)*5
W = (2,2,2,2,3)*2
Y = [tuple(int(i in ones) for i in I) for ones in combinations(I,5)]
A = F(1,20)

def fisher(g,y):
    n,u,v = len(g),sum(g),sum(y)
    k = sum(a*b for a,b in zip(g,y))
    return F(sum(comb(u,j)*comb(n-u,v-j) for j in range(k,min(u,v)+1)),comb(n,v))

def observed(y,drop):
    rows = [(i,j,G[i],y[i]) for i in I for j in range(W[i]) if (i,j) not in drop]
    assert drop <= manifest
    assert {(i,j) for i,j,_,_ in rows} == manifest - drop
    grouped = {}
    for i,j,g,b in reversed(rows):
        previous = grouped.setdefault(i,(g,b))
        assert previous == (g,b)
    keys = sorted(grouped)
    g,t = zip(*(grouped[i] for i in keys))
    pr = fisher([a for _,_,a,_ in rows],[b for _,_,_,b in rows])
    pt = fisher(g,t)
    filled = [fisher(G,z) for z in Y if all(z[i]==grouped[i][1] for i in keys)]
    assert fisher(G,y) in filled
    return pr,pt,min(filled),max(filled),sum(a==b for a,b in zip(g,t))

manifest = {(i,j) for i in I for j in range(W[i])}
pairs = list(product(range(4),range(5,9)))
def drop_pair(pair):
    return {(i,j) for i in pair for j in range(W[i])}

def choose(y,options):
    # Deliberate selection bias. Ties go to first pair in list.
    return min(options,key=lambda pair:sum(G[i]==y[i] for i in pair))

def evaluate(name,drops):
    R = [observed(y,d) for y,d in zip(Y,drops)]
    assert len(R)==252
    if name!='full':
        assert all(len(d)==4 for d in drops)
    hist = Counter(x[-1] for x in R)
    p = {s:F(sum(n for t,n in hist.items() if t>=s),252) for s in hist}
    counts = [sum(x[j]<=A for x in R) for j in (0,1)]
    counts += [sum(p[x[-1]]<=A for x in R)]
    counts += [sum(hi<=A for _,_,lo,hi,s in R),
               sum(lo<=A<hi for _,_,lo,hi,s in R),
               sum(lo>A for _,_,lo,hi,s in R)]
    assert sum(counts[3:])==252 and counts[2]<=12
    print(name,*counts,sorted(hist.items()))
    return counts,p[max(hist)]

assert all(fisher(G,y)==F(sum(sum(a*b for a,b in zip(G,z))>=sum(a*b for a,b in zip(G,y))
                              for z in Y),252) for y in Y)
full = evaluate('full',[set()]*252)
partial = evaluate('partial',[{(i,1) for i in (0,1,5,6)}]*252)
for m in range(1,17):
    options = pairs[:m]
    result,pmin = evaluate('pairs'+str(m),[drop_pair(choose(y,options)) for y in Y])
    assert pmin==F(m+1,252)
    if m>=12:
        assert result[2]==0
    assert result[1]==result[4]==m+1 and result[3]==0


# Every single fixed pair, irrespective of its position in the list.
assert all(sum(observed(y,drop_pair(pair))[1]<=A for y in Y)==2 for pair in pairs)
assert full[0][1:]==partial[0][1:]==[1,1,1,0,251]
print('perfect retained',fisher(G[:4]+G[5:9],G[:4]+G[5:9]))
print('compatible',fisher(G,G),fisher(G,(0,1,1,1,1,1,0,0,0,0)))

# Positive control: copy all labels into guesses (also models an answer leak).
# Within either guess group any selected single omission leaves 4 correct.
for y in Y:
    assert fisher(y,y)==F(1,252)
    for pair in product([i for i in I if y[i]],[i for i in I if not y[i]]):
        kept = tuple(y[i] for i in I if i not in pair)
        assert fisher(kept,kept)==F(1,70)
        possible = [z for z in Y if all(z[i]==y[i] for i in I if i not in pair)]
        assert sorted(fisher(y,z) for z in possible)==[F(1,252),F(13,126)]
print('copy control',len(Y),'complete,',len(Y)*25,'ambiguous after pair loss')
```

ผลดิบเรียงตามชื่อฉาก จำนวนผ่านแบบนับแถว รวมรหัส ทำซ้ำกฎคัด ตามด้วยขอบเขตผ่าน งด ไม่ผ่าน และคู่ (จำนวนถูก, ความถี่) หลังคัด

```text
full 26 1 1 1 0 251 [(0, 1), (2, 25), (4, 100), (6, 100), (8, 25), (10, 1)]
partial 22 1 1 1 0 251 [(0, 1), (2, 25), (4, 100), (6, 100), (8, 25), (10, 1)]
pairs1 28 2 10 0 2 250 [(0, 2), (1, 8), (2, 32), (3, 48), (4, 72), (5, 48), (6, 32), (7, 8), (8, 2)]
pairs2 35 3 3 0 3 249 [(0, 1), (1, 5), (2, 24), (3, 42), (4, 72), (5, 54), (6, 40), (7, 11), (8, 3)]
pairs3 39 4 4 0 4 248 [(0, 1), (1, 5), (2, 20), (3, 40), (4, 66), (5, 58), (6, 44), (7, 14), (8, 4)]
pairs4 40 5 5 0 5 247 [(0, 1), (1, 5), (2, 20), (3, 40), (4, 60), (5, 60), (6, 44), (7, 17), (8, 5)]
pairs5 47 6 6 0 6 246 [(0, 1), (1, 1), (2, 24), (3, 22), (4, 78), (5, 48), (6, 55), (7, 17), (8, 6)]
pairs6 51 7 7 0 7 245 [(0, 1), (2, 25), (3, 13), (4, 87), (5, 39), (6, 64), (7, 16), (8, 7)]
pairs7 53 8 8 0 8 244 [(0, 1), (2, 25), (3, 10), (4, 90), (5, 33), (6, 70), (7, 15), (8, 8)]
pairs8 53 9 9 0 9 243 [(0, 1), (2, 25), (3, 10), (4, 90), (5, 30), (6, 73), (7, 14), (8, 9)]
pairs9 57 10 10 0 10 242 [(0, 1), (2, 25), (3, 4), (4, 96), (5, 22), (6, 80), (7, 14), (8, 10)]
pairs10 59 11 11 0 11 241 [(0, 1), (2, 25), (3, 1), (4, 99), (5, 16), (6, 86), (7, 13), (8, 11)]
pairs11 60 12 12 0 12 240 [(0, 1), (2, 25), (4, 100), (5, 12), (6, 90), (7, 12), (8, 12)]
pairs12 60 13 0 0 13 239 [(0, 1), (2, 25), (4, 100), (5, 10), (6, 92), (7, 11), (8, 13)]
pairs13 61 14 0 0 14 238 [(0, 1), (2, 25), (4, 100), (5, 6), (6, 95), (7, 11), (8, 14)]
pairs14 61 15 0 0 15 237 [(0, 1), (2, 25), (4, 100), (5, 3), (6, 98), (7, 10), (8, 15)]
pairs15 61 16 0 0 16 236 [(0, 1), (2, 25), (4, 100), (5, 1), (6, 100), (7, 9), (8, 16)]
pairs16 61 17 0 0 17 235 [(0, 1), (2, 25), (4, 100), (6, 101), (7, 8), (8, 17)]
perfect retained 1/70
compatible 1/252 13/126
copy control 252 complete, 6300 ambiguous after pair loss
```

## Handoff ทั้งสามสาย

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนงานตัวนับเหลื่อมและตัดยอด ให้ทำต่อก่อนหากยังไม่มีผลใหม่เฉพาะสาย จำลองการขาดเป็นช่วงติดต่อกันพร้อมสัญญาณรบกวนร่วมสองช่อง เปรียบเทียบกับตัวนับอิสระและการปิดแหล่งกำเนิด ยังไม่มีชั่วโมงวัดจริงสำหรับอัตราเตือนผิด
- **SCM-2 กล้องส่องผี** ทบทวนผลเวลาแต่ละแถวและช่องอ้างอิงที่อาจมองไม่เห็นแสงสะท้อน ขั้นต่อไปทดสอบการหน่วงตามความเข้มกับภาพมืด ไฟเป้าหมาย และแสงสะท้อนแบบปิดบัง
- **SCM-3 การสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ผลใหม่เฉพาะแบบจำลองข้างต้น ขั้นถัดไปตรวจกรณีที่กู้ป้ายหนึ่งตำแหน่งจากบันทึกต้นทางแยกได้ เทียบกับบันทึกที่มีความผิดพลาดหนึ่งตำแหน่ง ตรวจการรั่วผ่านเวลา ชื่อไฟล์ แสงและเสียงด้วยตัวควบคุมปิดช่องก่อนเปิดเฉลย

ยังไม่มีข้อมูลจากเครื่องจริง การทดลองกับบุคคล หรือการทำซ้ำจากห้องปฏิบัติการอิสระ ไม่ใช้ข้อมูลส่วนตัว ไม่มีผลยืนยันการตรวจพบ ถ่ายภาพ หรือสื่อสารข้ามภพภูมิ
