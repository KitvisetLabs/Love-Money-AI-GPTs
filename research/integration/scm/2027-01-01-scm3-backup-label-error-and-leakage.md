# SCM-3 | บันทึกสำรองสามรายการอาจมีต้นทางเพียงสองแห่ง

1 มกราคม 2570 · Kanutsanan Pongpanna · ผลคำนวณสังเคราะห์ E0/E1

**ข้อเสนอ** ก่อนเปิดเฉลยให้เก็บผังรหัสเป้าหมาย คำทายที่ล็อกไว้ และที่มาของบันทึกสำรองแต่ละรายการ หากสองรายการมาจากจุดบันทึกเดียวกัน ให้ตรวจทั้งความผิดพลาดร่วมก่อนคัดลอกและความผิดพลาดระหว่างส่งแยกกัน ถ้าหลักฐานที่เหลือรองรับทั้งผลผ่านและไม่ผ่าน ให้งดตัดสินและเก็บสาเหตุ

## ต้นทางและลำดับงาน

- Love-Money-AI-GPTs `975ea5d0273a87114558d25d23bd30c23ff34c70` ตรวจ [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) และ [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) กับ [handoff R185](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/CURRENT_RESEARCH_HANDOFF.json) blob `26a6082dcec298f4c2593878a55f8266f3cd79ab` ตรวจประวัติและไฟล์รายสายเพิ่มเติมเพราะบันทึกกลางไม่ได้ชี้ไปที่งานใหม่ที่สุดทุกสาย
- ผลเฉพาะสายจากเก่าไปใหม่ [SCM-3 การเลือกตัดข้อมูล](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/research/integration/scm/2026-12-31-scm3-unequal-copies-selective-loss.md) 75b88dbb → [SCM-1 ขาดเป็นช่วง](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/research/integration/scm/2026-12-31-scm1-burst-loss-common-interference.md) 110e8701 → [SCM-2 เวลาหน่วงตามระดับแสง](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/975ea5d0273a87114558d25d23bd30c23ff34c70/research/integration/scm/2027-01-01-scm2-light-level-reference-delay.md) 8673e4dd จึงต่อ SCM-3 ก่อน รอบเดิมคำนวณขอบเขตเมื่อไม่มีบันทึกสำรอง รอบนี้เพิ่มบันทึกหนึ่งถึงสามรายการและแยกเหตุผิดร่วมออกจากการพลิกเพียงรายการเดียว
- UQPU `c4db7f807b264cabba33247b42ea7048baf90593` อ่าน [GATE-002](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/c4db7f807b264cabba33247b42ea7048baf90593/docs/SCM_GATE_002_BLINDED_DECODER_PAREIDOLIA_BENCHMARK_2026-09-28.md), [R185](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/c4db7f807b264cabba33247b42ea7048baf90593/docs/SCM_GATE002_GROUP_COUNT_ANCESTRY_CHAIN_2026-12-31.md) และ [ผลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/c4db7f807b264cabba33247b42ea7048baf90593/benchmarks/results/scm-gate002-group-count-ancestry-chain-2026-12-31.json) สองรายการหลังตรงกับ blob ใน handoff ตรวจนับได้ 928 กรณี ผ่าน 64 พัก 864 รวม ancestry-chain-hold 64 เป็นงานตรวจที่มาของยอดกลุ่มสังเคราะห์ แยกจากผลทายด้านล่าง ใช้แนวคิดปิดเส้นทางข้อมูลสู่ผู้ทายจาก GATE-002 แต่คงการสุ่มป้ายแบบตรึงยอดของบันทึก SCM-3 เดิม

## ฐานพระอภิธรรมและการตีความ

[ธรรมสังคณีปกรณ์ พระอภิธรรมปิฎก เล่ม 34 ฉบับไทยออนไลน์ 84000 ตอนวิญญาณ ๕ ที่เป็นกุศลวิบาก](https://84000.org/tipitaka/read/v.php?A=3023&B=34&Z=3314) กล่าวถึงจักขุวิญญาณที่มีรูปเป็นอารมณ์และสัญญา [ข้อ 341](https://84000.org/tipitaka/read/byitem.php?book=34&item=341&items=1&pagebreak=0&preline=0) กล่าวถึงการจำที่สัมพันธ์กับสัมผัสทางตา ตรวจส่วนข้อความที่ดัชนีแสดง 1 ม.ค. 2570 ยังไม่ได้ตรวจหน้าเต็มในรอบนี้ [กรอบโลกาธิบดีเล่ม 2](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) ให้บริบทคำถามเรื่องภพภูมิ

**การตีความของผู้วิจัย** เมื่อจำสัญลักษณ์จากสำเนาได้ตรงกัน เรามีหลักฐานต้นทางกี่ชิ้นที่ยืนยันสิ่งที่เห็น คำถามนี้นำไปสู่การทดสอบความผิดพลาดก่อนและหลังทำสำเนา เกณฑ์ทางสถิติเป็นข้อเสนอในการออกแบบการทดลอง คัมภีร์ไม่ได้กำหนดกฎกู้ข้อมูลหรือรับรองกลไกสื่อสาร

## แบบจำลองและตัวควบคุม

1. H0 ผู้ทายไม่มีข้อมูลจากเป้าหมาย ล็อกคำทาย G=1111100000 รหัส 0–9 เป้าหมาย Y มีป้ายหนึ่งห้าตัว ศูนย์ห้าตัว ให้น้ำหนักเท่ากันทุก C(10,5)=252 แบบ ป้ายจึงไม่อิสระต่อกัน คะแนนเต็มใช้จำนวน k ที่ G และ Y เป็นหนึ่งร่วมกัน ค่า p ทางเดียวรวมผลเสมอเท่ากับผลรวม C(5,j)² จาก j=k ถึง 5 หาร 252 ที่เกณฑ์ p≤0.05 ต้องตรงครบสิบจึงผ่าน เพราะ k=5 ให้ 1/252 แต่ k=4 ให้ 26/252
2. ทำซ้ำเงื่อนไขเดิมหลังรวมสำเนาตามรหัส ลบเฉลยสองตำแหน่ง i,j เก็บคำทายครบ จับคู่จาก {0,1,2,3} × {5,6,7,8} เรียงตาม i แล้ว j ใช้ m คู่แรก เลือกคู่ที่ทายถูกน้อยที่สุด ถ้าเสมอเลือกคู่แรก m=1 จึงเป็นคู่ตายตัว (0,5) และ m=16 จงใจเลือกจากทุกคู่เมื่อทราบคะแนน ทดสอบ m=1…16 ทั้งหมด ตัวให้คะแนนไม่ใช้กฎเลือกคู่นี้ย้อนหาเฉลย
3. ลองเติมป้ายที่หายทั้งสองครบสี่แบบ เก็บเฉพาะชุดที่ตรงกับแปดป้ายที่เหลือ ยอดเดิม 5 ต่อ 5 และข้อจำกัดข้อผิดพลาดของบันทึกสำรอง ไม่ใช้คำทายในการเติม ถ้าเหลือแต่ชุดที่ผ่านให้ P ถ้าทุกชุดไม่ผ่านให้ N ถ้าไม่มีชุดที่เป็นไปได้ ผลคร่อมเกณฑ์ หรือทราบว่าเฉลยรั่ว ให้ H งดตัดสิน เก็บจำนวนชุดขัดกันแยกไว้
4. ใช้รายการตามลำดับ [i], [i,j] หรือ [i,j,i] เงื่อนไขปกติอนุญาตให้ผิดไม่เกิน b รายการ ส่วนวิธีตรวจต้นทางร่วมกำหนดว่าความผิดเกิดก่อนคัดลอกได้ไม่เกินหนึ่งต้นทาง จึงยอมให้ผิดพร้อมกันที่รายการแรกและสาม หรือผิดเฉพาะรายการกลาง หรือไม่ผิดเลย กฎหลังไม่ครอบคลุมการเสียหายหลังแยกสำเนา
5. ตัวควบคุมบวกคัดลอกเป้าหมายทั้งหมดเป็นคำทายแล้วทำตำแหน่ง 0,5 หาย การรั่วของเฉลยที่ไม่รายงานสร้างข้อมูลเหมือนกันทุกค่า เมื่อรายงานว่ารั่วให้พักทั้งชุด การจำลองไม่ได้ใช้คนหรือสัญญาณจริง

## ผลจากการแจกแจงครบ

แต่ละช่องแสดง **ผ่าน / งด / ไม่ผ่าน** สองคอลัมน์แรกเป็นชุด H0 ผลผ่านทั้งหมดจึงเป็นบวกลวง คอลัมน์สุดท้ายเป็นชุดบวก ใช้ตัวส่วน 252 ต่อเงื่อนไข ยกเว้น two_bad และ three_bad ที่ลองผิดทีละรายการจนครบทุกตำแหน่ง จึงมี 504 และ 756 ตามลำดับ ไม่ใช่การทดลองอิสระเพิ่ม

| ฉาก | คู่ตายตัว | เลือกจาก 16 คู่ | คัดลอกคำตอบ |
|---|---:|---:|---:|
| none | 0/2/250 | 0/17/235 | 112/140/0 |
| one_ok | 1/0/251 | 1/0/251 | 252/0/0 |
| one_bad | 1/112/139 | 16/8/228 | 0/112/140 |
| one_guard | 0/2/250 | 0/17/235 | 112/140/0 |
| two_ok | 1/0/251 | 1/0/251 | 252/0/0 |
| two_bad | 0/4/500 | 0/34/470 | 224/280/0 |
| three_bad | 3/0/753 | 3/0/753 | 756/0/0 |
| shared | 1/112/139 | 16/8/228 | 0/112/140 |
| shared_guard | 0/2/250 | 0/17/235 | 112/140/0 |
| shared_clean | 1/0/251 | 1/0/251 | 252/0/0 |
| source_guard | 0/2/250 | 0/17/235 | 112/140/0 |
| source_clean | 1/0/251 | 1/0/251 | 252/0/0 |
| source_conflict | 0/252/0 | 0/252/0 | 0/252/0 |

- **none** ไม่มีสำรองให้ผลตรงรอบเดิม **one_ok** เชื่อรายการ i ที่ถูกต้องเพียงรายการเดียวก็พอ เพราะยอดป้ายกำหนด j แล้ว หาก i พลิกแต่ยังเชื่อสนิท (one_bad, b=0) จะให้ผลเหมือน shared การเผื่อ b=1 (one_guard) ทำให้ข้อมูลเดี่ยวไม่ช่วยจำกัดตัวเลือก
- **two_ok / two_bad** ใช้สองรายการ b=1 เมื่อพลิกหนึ่งรายการ ทั้งสองคำตอบที่เติมได้ในกรณีป้ายต่างกันอาจยังสอดคล้องกับข้อมูล **three_bad** ใช้สามรายการ b=1 เมื่อป้ายที่หายต้องต่างกัน มีคำตอบได้สองชุดซึ่งทำนายค่าของทั้งสามรายการต่างกันทุกจุด จึงเลือกชุดจริงได้เมื่อผิดเพียงหนึ่งรายการ หากสองป้ายเหมือนกัน ยอดที่เหลือก็กำหนดทั้งคู่ ทดสอบแล้วกู้ตรงทุกกรณี อัตราบวกลวงกลับมาเท่าชุดเต็ม 3/756 หรือ 0.397%
- **shared** พลิกป้าย i ก่อนคัดลอกจึงผิดสองรายการ แต่ยังใช้ b=1 เมื่อ m=16 ผ่านผิด 16/252 (6.35% ของทั้งหมด หรือ 16/244 ของชุดที่ตัดสินได้) งด 8 เพราะข้อมูลขัดกัน และทำให้ชุดเต็มที่เดิมผ่านหนึ่งชุดกลับไม่ผ่าน กรณีผ่านผิดทุกชุดเดิมทายผิดเพียงคู่ที่ถูกลบ พอ i ถูกพลิกให้ตรงคำทายสองรายการ วิธีนี้จะยอมให้ j ต่างจากบันทึกที่ถูกต้องหนึ่งรายการแล้วสรุปว่าตรงครบสิบ จึงผ่านผิด m ชุดสำหรับตัวเลือก m คู่ ตรวจครบทั้ง 16 ค่า
- **shared_guard / shared_clean** เผื่อ b=2 เมื่อผิดร่วม / เมื่อข้อมูลครบถูกต้อง **source_guard / source_clean** ใช้ผังต้นทางกับสองเงื่อนไขเดียวกัน เมื่อผิดร่วมทั้งสองวิธีงด 17/252 ที่ m=16 ไม่มีผลผ่าน แต่ชุดบวกคัดลอกตรงทั้งหมดก็ต้องงด 140/252 เพราะป้ายตำแหน่ง 0,5 ต่างกันได้ 2×C(8,4)=140 แบบ จึงห้ามสรุปว่าการไม่มีผลผ่านแปลว่าตรวจได้สมบูรณ์
- **source_conflict** เปลี่ยนเฉพาะสำเนาแรกหลังคัดลอก สองสำเนาขัดกันจึงงดทั้งหมดตามกฎต้นทางร่วม เป็นผลลบต่อความทนทานของกฎนี้ หากทราบว่าเฉลยรั่วใน three_bad ชุดบวกจะเปลี่ยนจากผ่าน 756 เป็นงด 756 นี่เป็นการใช้ธงจากภายนอก ตัวให้คะแนนตรวจการรั่วที่ไม่มีการรายงานเองไม่ได้

## ทำซ้ำ

Python 3.12.16 มาตรฐาน เปิด assertions ไม่สุ่ม ตรวจชุดเติมกลับก่อนใช้สำรองเทียบการไล่ครบ 252 แบบ และตรวจหาง Fisher เทียบการนับโดยตรง ทดสอบ 13 เงื่อนไขที่ 16 ระดับการเลือกคู่โดยใช้ป้ายชุดเดียวกัน ไม่มีการเลือกผลดีที่สุดเพื่ออ้างนัยสำคัญ ไม่มีช่วงความเชื่อมั่นจากเครื่องจริง อัตราขึ้นกับแบบจำลองและการจงใจใส่ข้อผิดพลาด ไม่ได้วัดโอกาสที่บันทึกจริงจะผิด

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2027-01-01-scm3-backup-label-error-and-leakage.md | sed '1d;$d' | python3 -
```

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

I = range(10)
G = (1,)*5+(0,)*5
Y = [tuple(int(i in s) for i in I) for s in combinations(I,5)]
pairs = list(product(range(4),range(5,9)))
alpha = F(1,20)

def p(g,y):
    k = sum(a*b for a,b in zip(g,y))
    return F(sum(comb(5,j)**2 for j in range(k,6)),252)

def feasible(bits,ij,records,budget):
    # Only retained labels and the locked 5:5 total enter reconstruction.
    for a,b in product((0,1),repeat=2):
        z = list(bits)
        z[ij[0]],z[ij[1]] = a,b
        if sum(z)!=5:
            continue
        errors = {j for j,(i,v) in enumerate(records) if z[i]!=v}
        if budget=='source':
            valid = errors in (set(),{0,2},{1})
        else:
            valid = len(errors)<=budget
        if valid:
            yield tuple(z)

def decide(g,states,isolated):
    if not isolated or not states:
        return 'H'
    votes = {p(g,z)<=alpha for z in states}
    return 'H' if len(votes)>1 else ('P' if True in votes else 'N')

# Pattern, record slots (0=first lost ID, 1=second), assumed max errors,
# actual flips at record indices. None = enumerate every single flip.
tests = [
 ('none',(),0,()),
 ('one_ok',(0,),0,()),
 ('one_bad',(0,),0,(0,)),
 ('one_guard',(0,),1,(0,)),
 ('two_ok',(0,1),1,()),
 ('two_bad',(0,1),1,None),
 ('three_bad',(0,1,0),1,None),
 ('shared',(0,1,0),1,(0,2)),
 ('shared_guard',(0,1,0),2,(0,2)),
 ('shared_clean',(0,1,0),2,()),
 ('source_guard',(0,1,0),'source',(0,2)),
 ('source_clean',(0,1,0),'source',()),
 ('source_conflict',(0,1,0),'source',(0,))]

def run(data,name,slots,budget,flips,isolated=True):
    c = Counter()
    for g,y,ij in data:
        bits = tuple(None if i in ij else y[i] for i in I)
        for flip in ([(j,) for j in range(len(slots))] if flips is None else [flips]):
            records = [(ij[s],y[ij[s]] ^ int(j in flip)) for j,s in enumerate(slots)]
            zs = list(feasible(bits,ij,records,budget))
            if (budget=='source' and name!='source_conflict') or (budget!='source' and len(flip)<=budget):
                assert y in zs
            if name in ('three_bad','one_ok','two_ok'):
                assert zs==[y]
            d = decide(g,zs,isolated)
            c[d]+=1
            c['wrong']+=int(d=='P' and p(g,y)>alpha)
            c['lost']+=int(d=='N' and p(g,y)<=alpha)
            c['empty']+=int(not zs)
    assert c['P']+c['H']+c['N']==len(data)*(len(slots) if flips is None else 1)
    return tuple(c[k] for k in ('P','H','N','wrong','lost','empty'))

# Cross-check partial states directly against the complete candidate list.
for y in Y:
    for ij in pairs:
        bits = tuple(None if i in ij else y[i] for i in I)
        assert set(feasible(bits,ij,[],0))=={z for z in Y if all(
            bits[i]==z[i] for i in I if i not in ij)}
assert len(Y)==252 and sum(p(G,y)<=alpha for y in Y)==1
for y in Y:
    k = sum(y[:5])
    assert p(G,y)==F(sum(sum(z[:5])>=k for z in Y),252)
for m in range(1,17):
    data = [(G,y,min(pairs[:m],key=lambda ij:sum(G[i]==y[i] for i in ij))) for y in Y]
    for test in tests:
        row = run(data,*test)
        if m in (1,16):
            print(m,test[0],*row)
        if test[0]=='source_guard':
            assert row==(0,m+1,251-m,0,0,0)
        if test[0]=='source_conflict':
            assert row==(0,252,0,0,0,252)
        if test[0]=='one_bad':
            assert row[0]==row[3]==m
        if test[0]=='three_bad':
            assert row==(3,0,753,0,0,0)
        if test[0]=='shared':
            assert row[0]==row[3]==m
        if test[0]=='two_bad':
            assert row[1]==2*(m+1)
# Perfect copy and an unreported answer leak have identical observations.
copy = [(y,y,(0,5)) for y in Y]
for test in tests:
    print('copy',test[0],*run(copy,*test))
assert run(copy,*tests[6])==(756,0,0,0,0,0)
assert run(copy,*tests[6],isolated=False)==(0,756,0,0,0,0)
print('reported_leak',*run(copy,*tests[6],isolated=False))
```

ผลดิบแสดง m=1 และ 16 กับตัวควบคุม ตามด้วยจำนวน P H N ผ่านทั้งที่ผลเต็มไม่ผ่าน ไม่ผ่านทั้งที่ผลเต็มผ่าน และไม่มีชุดเติมที่สอดคล้อง (ส่วนหนึ่งของ H)

```text
1 none 0 2 250 0 0 0
1 one_ok 1 0 251 0 0 0
1 one_bad 1 112 139 1 1 112
1 one_guard 0 2 250 0 0 0
1 two_ok 1 0 251 0 0 0
1 two_bad 0 4 500 0 0 0
1 three_bad 3 0 753 0 0 0
1 shared 1 112 139 1 1 112
1 shared_guard 0 2 250 0 0 0
1 shared_clean 1 0 251 0 0 0
1 source_guard 0 2 250 0 0 0
1 source_clean 1 0 251 0 0 0
1 source_conflict 0 252 0 0 0 252
16 none 0 17 235 0 0 0
16 one_ok 1 0 251 0 0 0
16 one_bad 16 8 228 16 1 8
16 one_guard 0 17 235 0 0 0
16 two_ok 1 0 251 0 0 0
16 two_bad 0 34 470 0 0 0
16 three_bad 3 0 753 0 0 0
16 shared 16 8 228 16 1 8
16 shared_guard 0 17 235 0 0 0
16 shared_clean 1 0 251 0 0 0
16 source_guard 0 17 235 0 0 0
16 source_clean 1 0 251 0 0 0
16 source_conflict 0 252 0 0 0 252
copy none 112 140 0 0 0 0
copy one_ok 252 0 0 0 0 0
copy one_bad 0 112 140 0 140 112
copy one_guard 112 140 0 0 0 0
copy two_ok 252 0 0 0 0 0
copy two_bad 224 280 0 0 0 0
copy three_bad 756 0 0 0 0 0
copy shared 0 112 140 0 140 112
copy shared_guard 112 140 0 0 0 0
copy shared_clean 252 0 0 0 0 0
copy source_guard 112 140 0 0 0 0
copy source_clean 252 0 0 0 0 0
copy source_conflict 0 252 0 0 0 252
reported_leak 0 756 0 0 0 0
```

## Handoff สามสาย

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนข้อจำกัดตัวนับแยกคู่คี่ ให้ทำก่อนหากยังไม่มีผลใหม่ ทดสอบข้อมูลหายเกินจำนวนตัวนับร่วมกับการเหลื่อมข้ามขอบบล็อกและสัญญาณรบกวนร่วม
- **SCM-2 กล้องส่องผี** ทบทวนเวลาหน่วงเปลี่ยนชั่วคราวที่พัลส์ก่อนและหลังชุดตรวจไม่พบ ทดสอบพัลส์หลายระดับระหว่างชุดและวัดจำนวนเฟรมที่ต้องพัก
- **SCM-3 เครื่องมือสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ผลใหม่ด้านบน ขั้นต่อไปแยกกรณีไม่รู้ว่าความผิดเกิดก่อนหรือหลังทำสำเนา เพิ่มบันทึกจากแหล่งที่สามที่ไม่ได้คัดมาจากสองแหล่งเดิม ตรวจการรั่วผ่านเวลา ชื่อไฟล์ แสงและเสียงด้วยชุดปิดช่องก่อนเปิดเฉลย

ไม่มีการทดสอบบุคคลหรือใช้ข้อมูลส่วนตัว ยังไม่มีการวัดจากเครื่องหรือการทำซ้ำอิสระ และยังไม่มีหลักฐานยืนยันการตรวจพบ ถ่ายภาพ หรือสื่อสารข้ามภพภูมิ
