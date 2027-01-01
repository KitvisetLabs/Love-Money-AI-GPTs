import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r224-table-versus-assignment-weighting.json').read_text());out=[]
for maxc in [4,6]:
 for i,r in enumerate(x['toy']['retained']):
  n=[0,0,0];w=[0,0,0];auditN=auditW=0
  for c in range(2,maxc+1):
   for u in range(max(0,c-4),min(c,4)+1):
    a,b,d,e=[v+t for v,t in zip(r,[u,4-u,c-u,4-c+u])];det=a*e-b*d;sgn=(det>0)-(det<0)+1;weight=math.comb(4,u)*math.comb(4,c-u)
    n[sgn]+=1;w[sgn]+=weight
    if (u<=1 if i else u>=(2 if maxc==4 else 3)):auditN+=1;auditW+=weight
  assert sum(w)==sum(math.comb(8,c) for c in range(2,maxc+1))
  out.append(dict(max=maxc,i=i,n=n,w=w,total=sum(w),auditN=auditN,auditW=auditW))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values());print('R224 toy table weight vs assignment multiplicity; no observed distribution')
