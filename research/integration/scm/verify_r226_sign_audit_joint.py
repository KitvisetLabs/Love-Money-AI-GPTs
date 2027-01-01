import json,math
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
x=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text()); old=json.loads((p/'2027-01-01-r225-weight-sensitivity.json').read_text());out=[]
def rat(n,d):
 f=F(n,d);return f'{f.numerator}/{f.denominator}'
for maxc in [4,6]:
 for i,r in enumerate(x['toy']['retained']):
  for prob,a,b in [('1/4',1,3),('1/2',1,1),('3/4',3,1)]:
   tab=[[0]*3 for _ in range(2)]
   for c in range(2,maxc+1):
    for u in range(max(0,c-4),min(c,4)+1):
     A,B,D,E=[v+t for v,t in zip(r,[u,4-u,c-u,4-c+u])];det=A*E-B*D;si=(det>0)-(det<0)+1
     h=int(u<=1 if i else u>=(2 if maxc==4 else 3))
     tab[h][si]+=math.comb(4,u)*math.comb(4,c-u)*a**c*b**(8-c)
   na,au=map(sum,tab);out.append(dict(max=maxc,i=i,p=prob,t=tab,nonAuditPositive=rat(tab[0][2],na),auditPositive=rat(tab[1][2],au),audited=au,total=na+au))
   prev=old['toy']['cases'][len(out)-1];assert [sum(k) for k in zip(*tab)]==prev['w'] and au==prev['audit'] and na+au==prev['total']
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values())
print('R226 exact stipulated sign audit joint; no field outcomes')
