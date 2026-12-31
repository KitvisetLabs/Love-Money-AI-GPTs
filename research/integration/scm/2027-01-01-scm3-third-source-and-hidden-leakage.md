# SCM-3 | แหล่งบันทึกที่สามช่วยกู้ป้ายได้เมื่อใด และเหตุใดคะแนนจึงยังลวงได้

1 มกราคม 2570 · Kanutsanan Pongpanna · การคำนวณแบบแจกแจงครบด้วยข้อมูลสังเคราะห์

**ข้อสรุปสำหรับออกแบบการทดลอง** ควรตรวจแยกสองเรื่อง คือที่มาของป้ายเฉลยและช่องทางที่ผู้ทายอาจเห็นเฉลย ในแบบจำลองนี้ทั้งการใช้บันทึกที่ผิดร่วมกันและการรั่วสี่ตำแหน่งให้ผลผ่าน 16/252 เท่ากัน แม้กลไกต่างกัน จึงวินิจฉัยสาเหตุจากยอดผ่านอย่างเดียวไม่ได้

## ลำดับงานและแหล่งที่มา

- ตรวจ Love-Money-AI-GPTs `a40e8b712fa2bb7cf74cf4c0deb9f670763160b5` ก่อนเริ่ม อ่าน [ข้อกำกับ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/research/integration/SCM_EVERY_CYCLE_2026-12-31.md) [แนวทางเจ้าของ](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/research/integration/SCM_OWNER_REACTIVATION_2026-12-30.md) และ [handoff R202](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/CURRENT_RESEARCH_HANDOFF.json) ตรวจโฟลเดอร์และประวัติแยกสายจากเก่าไปใหม่ [SCM-3 5840eb79](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/research/integration/scm/2027-01-01-scm3-backup-label-error-and-leakage.md) → [SCM-1 53692088](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/research/integration/scm/2027-01-01-scm1-cross-block-burst-and-boundary-offset.md) → [SCM-2 8259ce79](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/a40e8b712fa2bb7cf74cf4c0deb9f670763160b5/research/integration/scm/2027-01-01-scm2-interleaved-reference-pulses.md) เลือก SCM-3 ตามข้อค้างจากงานแรก ตรวจชื่อไฟล์และค้นเรื่องแหล่งที่สามก่อนทำและก่อน commit รันโค้ดเดิมซ้ำได้ shared ผ่าน 16 พัก 8 ไม่ผ่าน 228 เมื่อเลือกจาก 16 คู่
- ตรวจ UQPU-GPU-Replacement-Research [บันทึก R202](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/32a33c7ef03cf41ec9539e9c46efcb0a980ae63f/docs/SCM_GATE002_R202_NEXT_ANCESTRY_SCOPE.md) และ [ผลดิบ](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/32a33c7ef03cf41ec9539e9c46efcb0a980ae63f/benchmarks/results/scm-gate002-r202-next-ancestry-scope.json) ที่ `32a33c7ef03cf41ec9539e9c46efcb0a980ae63f` ตรงกับ blob ใน handoff นับได้ 992 รายการ ผ่าน 64 พัก 928 ระหว่างทำตรวจ [โค้ดและแผน R203](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/d110c5ba196ea74de155a0a5439fe97fe13b5d9a) ตามด้วย [บันทึกผล](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/54d4c847a2a918eeab6d57d80953be599e509e7e/docs/SCM_GATE002_R203_NEXT_ANCESTRY_SCOPE_LINEAGE.md) และ [ข้อมูล R203](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/54d4c847a2a918eeab6d57d80953be599e509e7e/benchmarks/results/scm-gate002-r203-next-ancestry-scope-lineage.json) ที่ `54d4c847a2a918eeab6d57d80953be599e509e7e` นับได้ 1,056 รายการ ผ่าน 64 พัก 992 ทั้งสองชุดนับ payload-count-missing 32 รายการรวมในยอดพักแต่ละชุด แยกยอดคนละ revision เป็นการตรวจที่มาของกลุ่มข้อมูลสังเคราะห์ ไม่มีผลการรับสาร

## จากตัวบทสู่คำถาม

**พระอภิธรรม** [ธรรมสังคณีปกรณ์ เล่ม 34 ฉบับมหาจุฬาฯ อุปาทาภาชนีย์ ตอนโสตายตนะ](https://84000.org/tipitaka/read/m_siri.php?B=34&siri=50) กล่าวถึงโสตสัมผัส สัญญาและโสตวิญญาณที่มีเสียงเป็นอารมณ์ ตรวจข้อความตอนนี้จากดัชนีวันที่ 1 ม.ค. 2570 การเปิดตรวจหน้าเต็มซ้ำยังไม่สำเร็จ จึงจำกัดการอ้างเพียงข้อความที่อ่านได้

**การตีความของผู้วิจัย** ใช้ [กรอบโลกาธิบดี](https://github.com/KitvisetLabs/Lokathibodi-Scriptural-Research/blob/8c3b1890fdda6da3bff5cd6fccd85fee248a639f/RESEARCH_METHOD/GHOST_CAMERA_COMMUNICATION_RESEARCH_CROSSWALK_2026-12-30.md) ตั้งคำถามเรื่องการสื่อสารข้ามภพภูมิ เมื่อผู้ทายจำสัญลักษณ์ได้ตรงเป้าหมาย เสียงบอกจังหวะหรือสิ่งเร้าอื่นส่งข้อมูลให้ผู้ทายได้เพียงใด จำเป็นต้องแยกการรับสิ่งเร้าทางกายภาพ การลงบันทึก และการระบุแหล่งสาร กฎคำนวณต่อไปนี้เป็นข้อเสนอทางการทดลอง

## แบบจำลองและเกณฑ์

**H0** ตรึงคำทาย G = 1111100000 ก่อนเห็นเป้าหมาย Y ซึ่งมีหนึ่งห้าตัวและศูนย์ห้าตัว แจกแจงน้ำหนักเท่ากันครบ C(10,5) = 252 แบบ ให้ h เป็นจำนวนตำแหน่งที่เป็นหนึ่งทั้งคู่ ค่า p ด้านเดียวรวมเสมอ = Σ C(5,j)² / 252 เมื่อ j จาก h ถึง 5 ที่ระดับ 0.05 ต้องตรงทั้งสิบจึงผ่าน เพราะหางที่ h=4 เท่ากับ 26/252 ส่วน h=5 เท่ากับ 1/252 นับ P ผ่าน N ไม่ผ่าน H พัก โดยคง H ในตัวหาร

**การหายของป้าย** ใช้คู่ (i,j) จาก {0,1,2,3} × {5,6,7,8} เรียง i แล้ว j แบบเดิม ลบคู่ที่ทายถูกน้อยที่สุดใน m คู่แรก หากเสมอเลือกคู่แรก m=1 เป็นคู่ตายตัว m=16 จงใจเลือกหลังเห็นผลเพื่อทดสอบอคติ ลอง m=1…16 โดยไม่รวมเป็นชุดอิสระ ตัวกู้เห็นแค่แปดป้าย ตำแหน่งที่หาย ยอด 5:5 และบันทึกสำรอง ไม่รับคำทาย กฎเลือกคู่ หรือจุดที่ฉีดความผิด ลองเติมสี่แบบ เก็บเฉพาะแบบตรงยอดและรูปแบบความผิดที่อนุญาต ถ้าทุกแบบผ่านให้ P ถ้าทุกแบบไม่ผ่านให้ N ถ้าขัดกัน เหลือศูนย์แบบ หรือมีธงรั่วให้ H ชุดบวกใช้ G=Y และคู่ตายตัว

**สมมติฐานเรื่องต้นทาง** บันทึกเดิม 3 รายการ [Aᵢ,Bⱼ,Aᵢ] มีสำเนา A สองชุด เพิ่มรายการที่สี่ Cᵢ จากแหล่งแยกก่อนเกิดความผิดของ A สมมติให้แหล่ง C อ่านป้ายเดียวกันได้และแยกเส้นทางจริง ความเป็นอิสระนี้ยังไม่ได้วัด

- กำหนดหมายเลขรายการ 0–3 แทนชุดตำแหน่งพลิกด้วยผลรวม 2 ยกกำลังหมายเลขรายการ กฎ one ยอมรับ {0,1,2,4,5,8} คือสะอาด ผิดหลังทำสำเนาหนึ่งรายการ หรือ A ผิดก่อนทำสำเนาแล้วกระทบรายการ 0 กับ 2 พร้อมกัน (5) ความผิดต้นทาง B หรือ C มีรูปเดียวกับการพลิกรายการนั้น กฎนี้จึงกู้ป้ายได้โดยไม่จำเป็นต้องรู้ขั้นที่ผิด และไม่ได้ชี้ขั้นที่ผิดอย่างจำเพาะ
- ถ้าป้ายหายสองตัวต้องเหมือนกัน ยอดที่เหลือกำหนดทั้งคู่ ถ้าต่างกัน การสลับคำตอบพลิกทั้งสี่รายการ ชุดความผิดที่เข้ากันได้จึงต้องมีคู่ที่รวมตำแหน่งแล้วครบทั้งสี่โดยไม่ซ้อนกันจึงจะกำกวม ไม่มีคู่ดังกล่าวใน one ส่วนบันทึกสามรายการเดิมมี 5 กับ 2 ที่เติมกันครบ จึงแยก A ผิดร่วมจาก B ผิดเดี่ยวไม่ได้ในบางชุด
- ทดลองนอกสมมติฐานด้วย A ผิดร่วมกับ C (13) หรือ A ผิดก่อนคัดลอกตามด้วย B ผิด (7) กฎ two เพิ่ม 7 และ 13 จาก one เพื่อรองรับการพลิก A ร่วมตามด้วยอีกหนึ่งรายการใดก็ได้ ไม่ครอบคลุมความผิดสองรายการทั่วไป 13 จับคู่กับ 2 และ 7 จับคู่กับ 8 ได้ ความกำกวมจึงกลับมา

## ผลการกู้ป้าย

ตารางใช้ m=16 ค่าต่อ 252 แบบ คอลัมน์กู้ตรงนับเมื่อเหลือเฉพาะ Y จริง คอลัมน์สุดท้ายเป็นการคัดลอกคำตอบสมบูรณ์ที่คู่ตายตัว แสดง P/H/N

| สภาวะ | P/H/N เมื่อไม่มีสาร | กู้ตรงชุดเดียว | ชุดบวก P/H/N |
|---|---:|---:|---:|
| เดิม 3 รายการ เผื่อผิดก่อนหรือหลัง A ผิดร่วม | 0/17/235 | 8 | 112/140/0 |
| เดิม 3 รายการ เผื่อผิดเฉพาะรายการเดียว A ผิดร่วม | 16/8/228 | 0 | 0/112/140 |
| เพิ่ม C กฎ one แต่ละรูปแบบที่อนุญาต | 1/0/251 | 252 | 252/0/0 |
| C ผิดร่วมกับ A หรือ A และ B ผิด กฎ one | 16/8/228 | 0 | 0/112/140 |
| สองกรณีข้างต้น กฎ two | 0/17/235 | 8 | 112/140/0 |

- กฎ one กู้ตรง 252 × 6 × 16 = **24,192 กรณี** ในกรอบที่กำหนด ทุกชุดย่อยมีผลผ่านโดยบังเอิญ 1/252 หรือ 0.397% ไม่ควรตีความจำนวนกรณีเป็นจำนวนการทดลองอิสระ
- ถ้า C ผิดร่วมกับ A แต่ใช้ one ที่ m=16 ทั้ง 16 ผลผ่านมาจากชุดที่เดิมไม่ผ่าน ชุดที่เคยผ่านกลับไม่ผ่าน อีก 8 ชุดไม่มีคำตอบที่สอดคล้องกัน ใน m=1 ยอดผ่านยังเป็น 1/252 แต่เป็นคนละชุดกับที่ควรผ่าน ผลรวมที่เท่ากันจึงซ่อนการให้คะแนนผิดได้
- การขยายกฎลดผลผ่านผิดในฉากนี้ แต่ต้องพักชุดบวก 140/252 กรณี ตรงกับจำนวนที่สองป้ายต่างกัน 2 × C(8,4) การพักไม่ได้แปลว่าคำทายผิด

## ตรวจการรั่วโดยแยกจากการกู้ป้าย

ใช้ป้ายครบถูกต้องทุกตำแหน่ง ให้ช่องเวลา ชื่อไฟล์ แสง และเสียง จำลองการเผยป้ายตำแหน่ง 0,1,2,3 ตามลำดับ ช่องละหนึ่งป้าย ทดลองเปิดปิดครบ 16 แบบ ผู้ทายคงป้ายที่ทราบ แล้วเติมหนึ่งตามลำดับตำแหน่งว่างจนได้ห้าตัว ที่เหลือเติมศูนย์ เทียบกับช่องหลอกที่อ่านเป้าหมายอื่นซึ่งสุ่มอิสระจากชุดเดียวกัน รวมกรณีตรงกันโดยบังเอิญ แจกแจงครบ 252² คู่ต่อรูปแบบ

| จำนวนช่องที่รั่ว | จำนวนรูปแบบ | ผ่านต่อรูปแบบจาก 252 | ผ่านเมื่อใช้ข้อมูลหลอกต่อรูปแบบ |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 252/63,504 |
| 1 | 4 | 2 | 252/63,504 |
| 2 | 6 | 4 | 252/63,504 |
| 3 | 4 | 8 | 252/63,504 |
| 4 | 1 | 16 | 252/63,504 |

ถ้ารู้ k ตำแหน่ง รูปแบบป้ายที่เห็นแต่ละแบบตรงกับคำทายที่เติมตายตัวเพียงชุดเดียว จึงผ่าน Σ C(k,t) ชุด สำหรับ t จาก max(0,k−5) ถึง min(5,k) ตรวจซ้ำ k=0…10 เมื่อรู้ 9 ตำแหน่ง ยอดบังคับตำแหน่งสุดท้าย จึงผ่าน 252/252 เหมือนชุดบวก แม้ไม่มีสารจากช่องทางที่เสนอ เมื่อมีธงรายงานการรั่วให้ H ทั้ง 252 ทุกค่า k ตัวให้คะแนนไม่สามารถรู้เองว่ามีการรั่ว

**ขอบเขต** เงื่อนไขรั่วทำให้สมมติฐานความเป็นอิสระของ H0 ใช้ไม่ได้ 16/252 หรือ 6.35% เป็นการผ่านเกณฑ์ลวงต่อข้ออ้างเรื่องแหล่งสาร มิใช่ค่าความผิดชนิดที่หนึ่งภายใต้ H0 ที่สมบูรณ์ การเปิดปิดเป็นตัวแปรจำลอง ยังไม่ได้วัดเสียง แสง ความละเอียดเวลา หรือความน่าจะเป็นของความผิดจริง ตรวจทุกเงื่อนไขแยก ไม่เลือกผลดีที่สุดเพื่อทดสอบหลายครั้ง ไม่มีช่วงความเชื่อมั่นจากการทดลองจริง

## Handoff สามสาย

- **SCM-1 เครื่องตรวจวัดผี** ทบทวนการกู้ข้อมูลคร่อมขอบบล็อก ควรทำก่อนหากยังไม่มีผลใหม่ ทดสอบการเลื่อนเวลาธงช่อง B แยกจากรอยต่อตัวนับและการรบกวนพร้อมเป้าหมาย ใช้แหล่งเวลาภายนอก บันทึกเหตุที่พลาดและช่วงที่พัก
- **SCM-2 กล้องหรือเครื่องส่องผี** ทบทวนความหน่วงที่หลุดระหว่างพัลส์ ทดสอบเวลาเริ่มและสิ้นสุดภายในคู่ภาพ ความยาวพัลส์แยกระดับและแสงรั่ว เทียบภาพมืด แสงสะท้อน ฝุ่นและความร้อน เก็บทั้งภาพบวกลวงและเป้าหมายที่พัก
- **SCM-3 เครื่องมือสื่อสารกับวิญญาณหรือสิ่งมีชีวิตต่างภพภูมิ** ผลใหม่ข้างต้น ขั้นถัดไปทดสอบ C หายหรือบันทึกเหลื่อมหนึ่งตำแหน่งพร้อมสัญญาณบอกใบ้ที่ผิดบางครั้ง ก่อนทดลองจริงให้ล็อกคำทายก่อนเปิดเฉลย แยกทางบันทึก A/B/C ตั้งแต่จุดกำเนิด ตรวจเวลาและชื่อไฟล์ ใช้ช่องหลอกพร้อมบันทึกแสงและเสียงด้วยเครื่องมือแยก สุ่มปิดบังชนิดเหตุ ตรึงเกณฑ์และจำนวนครั้งก่อนเริ่ม

**ผลวัดจริง** ไม่มีการทดลองกับบุคคล ไม่ใช้ข้อมูลส่วนตัว ไม่มีผลวัดจากอุปกรณ์หรือการทำซ้ำอิสระ และไม่มีหลักฐานยืนยันการตรวจพบ ถ่ายภาพ หรือสื่อสารข้ามภพภูมิ

## วิธีทำซ้ำ

Python 3.12.16 ใช้ไลบรารีมาตรฐาน ไม่สุ่ม เปิด assertions จากรากคลัง

```sh
sed -n '/^```python$/,/^```$/p' research/integration/scm/2027-01-01-scm3-third-source-and-hidden-leakage.md | sed '1d;$d' | python3 -
```

แถว m และ copy เรียงชื่อฉาก P H N กู้ตรงเฉพาะชุดจริง ไม่มีชุดสอดคล้อง มีชุดแต่ไม่มีคำตอบจริง ผลผ่านใหม่ที่ควรไม่ผ่าน และผลไม่ผ่านที่ควรผ่าน แถว cue เรียงจำนวนป้ายที่รั่ว จำนวนผ่าน จำนวนผ่านจากช่องหลอก และจำนวนพักเมื่อรายงานการรั่ว แถว channels คือจำนวนช่อง จำนวนรูปแบบ และยอดผ่านต่อรูปแบบ

```python
from itertools import combinations, product
from collections import Counter
from math import comb

I=range(10)
Y=[tuple(int(i in s) for i in I) for s in combinations(I,5)]
G=(1,)*5+(0,)*5
pairs=list(product(range(4),range(5,9)))
assert len(Y)==252 and sum(comb(5,j)**2 for j in (4,5))==26

# Bit r is the flip of record r. A contributes records 0,2.
def faults(n):
    single={1<<r for r in range(n)}
    return {0,5}|single
one=faults(4)
two=one|{5^(1<<r) for r in range(4)}
assert one=={0,1,2,4,5,8}
assert two=={0,1,2,4,5,7,8,13}
assert {x^15 for x in one}.isdisjoint(one)
assert 2 in faults(3) and (2^7) in faults(3)

def encode(y,ij,n):
    return sum(y[ij[k]]<<r for r,k in enumerate((0,1,0,0)[:n]))

def restore(obs,ij,n,rec,allowed):
    out=[]
    for bits in product((0,1),repeat=2):
        z=list(obs)
        z[ij[0]],z[ij[1]]=bits
        if sum(z)==5 and (encode(z,ij,n)^rec) in allowed:
            out.append(tuple(z))
    return out

def score(g,out,flag=False):
    if flag or not out:
        return 'H'
    return 'N' if g not in out else ('P' if len(out)==1 else 'H')

def select(y,m):
    return min(pairs[:m],key=lambda ij:sum(G[i]==y[i] for i in ij))

def test(m,n,mask,allowed,copy=False):
    c=Counter()
    for y in Y:
        g,ij=(y,(0,5)) if copy else (G,select(y,m))
        obs=tuple(None if i in ij else y[i] for i in I)
        rec=encode(y,ij,n)^mask
        out=restore(obs,ij,n,rec,allowed)
        s=score(g,out)
        c[s]+=1
        c['unique']+=out==[y]
        c['empty']+=not out
        c['wrong']+=bool(out) and y not in out
        c['new']+=s=='P' and g!=y
        c['lost']+=s=='N' and g==y
        if mask in allowed:
            assert y in out and c['new']==c['lost']==0
        if n==4 and allowed==one and mask in one:
            assert out==[y]
    return tuple(c[k] for k in ('P','H','N','unique','empty','wrong','new','lost'))

cases=[('old',3,5,faults(3)),('old_naive',3,5,{0,1,2,4}),
       ('clean',4,0,one),('preA',4,5,one),('postB',4,2,one),
       ('commonAC',4,13,one),('preA_postB',4,7,one),
       ('broadAC',4,13,two),('broadAB',4,7,two),('broadB',4,2,two)]
for m in range(1,17):
    for mask in sorted(one):
        assert test(m,4,mask,one)==(1,0,251,252,0,0,0,0)
        assert test(m,4,mask,one,True)==(252,0,0,252,0,0,0,0)
    for mask in sorted(two):
        test(m,4,mask,two)
    for name,n,mask,allow in cases:
        r=test(m,n,mask,allow)
        if name in ('old_naive','commonAC','preA_postB'):
            assert r[0]==r[6]==m
        if m in (1,16):
            print(m,name,*r)
            if m==1:
                print('copy',name,*test(m,n,mask,allow,True))

# A separate, balanced guess built from k ordinary cues.
def guess(cues):
    n=5-sum(cues)
    return cues+(1,)*n+(0,)*(10-len(cues)-n)

for k in range(11):
    g=[guess(y[:k]) for y in Y]
    assert all(sum(x)==5 for x in g)
    actual=sum(score(x,[y])=='P' for x,y in zip(g,Y))
    expected=sum(comb(k,t) for t in range(max(0,k-5),min(5,k)+1))
    sham=sum(score(x,[y])=='P' for x,y in product(g,Y))
    flagged=sum(score(x,[y],True)=='H' for x,y in zip(g,Y))
    assert actual==expected and sham==flagged==252
    print('cue',k,actual,sham,flagged)

# Four synthetic cues, one target position each. Tests of all 16 subsets.
channels=('timing','filename','light','sound')
def readout(y,mask):
    known={i:y[i] for i in range(len(channels)) if mask>>i&1}
    n=5-sum(known.values())
    fill=iter([1]*n+[0]*(10-len(known)-n))
    return tuple(known[i] if i in known else next(fill) for i in I)

for k in range(5):
    masks=[m for m in range(16) if m.bit_count()==k]
    for m in masks:
        guesses=[readout(y,m) for y in Y]
        assert all(sum(x)==5 for x in guesses)
        positives=sum(score(x,[y])=='P' for x,y in zip(guesses,Y))
        assert positives==2**k
        assert sum(score(x,[y])=='P' for x,y in product(guesses,Y))==252
    print('channels',k,len(masks),positives)
```

```text
1 old 0 2 250 112 0 0 0 0
copy old 112 140 0 112 0 0 0 0
1 old_naive 1 112 139 0 112 140 1 1
copy old_naive 0 112 140 0 112 140 0 140
1 clean 1 0 251 252 0 0 0 0
copy clean 252 0 0 252 0 0 0 0
1 preA 1 0 251 252 0 0 0 0
copy preA 252 0 0 252 0 0 0 0
1 postB 1 0 251 252 0 0 0 0
copy postB 252 0 0 252 0 0 0 0
1 commonAC 1 112 139 0 112 140 1 1
copy commonAC 0 112 140 0 112 140 0 140
1 preA_postB 1 112 139 0 112 140 1 1
copy preA_postB 0 112 140 0 112 140 0 140
1 broadAC 0 2 250 112 0 0 0 0
copy broadAC 112 140 0 112 0 0 0 0
1 broadAB 0 2 250 112 0 0 0 0
copy broadAB 112 140 0 112 0 0 0 0
1 broadB 0 2 250 112 0 0 0 0
copy broadB 112 140 0 112 0 0 0 0
16 old 0 17 235 8 0 0 0 0
16 old_naive 16 8 228 0 8 244 16 1
16 clean 1 0 251 252 0 0 0 0
16 preA 1 0 251 252 0 0 0 0
16 postB 1 0 251 252 0 0 0 0
16 commonAC 16 8 228 0 8 244 16 1
16 preA_postB 16 8 228 0 8 244 16 1
16 broadAC 0 17 235 8 0 0 0 0
16 broadAB 0 17 235 8 0 0 0 0
16 broadB 0 17 235 8 0 0 0 0
cue 0 1 252 252
cue 1 2 252 252
cue 2 4 252 252
cue 3 8 252 252
cue 4 16 252 252
cue 5 32 252 252
cue 6 62 252 252
cue 7 112 252 252
cue 8 182 252 252
cue 9 252 252 252
cue 10 252 252 252
channels 0 1 1
channels 1 4 2
channels 2 6 4
channels 3 4 8
channels 4 1 16
```
