import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r225-weight-sensitivity.json').read_text());out=[]
for maxc in [4,6]:
 for i,r in enumerate(x['toy']['retained']):
  for p,a,b in [('1/4',1,3),('1/2',1,1),('3/4',3,1)]:
   w=[0,0,0];audit=0
   for c in range(2,maxc+1):
    for u in range(max(0,c-4),min(c,4)+1):
     A,B,D,E=[v+t for v,t in zip(r,[u,4-u,c-u,4-c+u])];det=A*E-B*D;sgn=(det>0)-(det<0)+1
     wt=math.comb(4,u)*math.comb(4,c-u)*a**c*b**(8-c);w[sgn]+=wt
     if (u<=1 if i else u>=(2 if maxc==4 else 3)):audit+=wt
   assert sum(w)==sum(math.comb(8,c)*a**c*b**(8-c) for c in range(2,maxc+1))
   out.append(dict(max=maxc,i=i,p=p,w=w,total=sum(w),audit=audit))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values());print('R225 stipulated weights only')
