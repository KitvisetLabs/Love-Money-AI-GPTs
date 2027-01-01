import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r221-asymmetric-marginal-identification.json').read_text());t=x['toy'];assert F(t['independence_first_cell'])==F(8*7,16)==F(7,2)
for i,r in enumerate(t['scenarios']):
 out=[]
 for u in range(4):
  a,b,c,d=[v+w for v,w in zip(r['retained'],[u,4-u,3-u,1+u])];assert [a+b,c+d,a+c,b+d]==[8,8,7,9]
  out.append((u,[a,b,c,d],F(a+d,16),F(a*d,b*c)))
 assert [(v['u'],v['full'],F(v['agreement']),F(v['odds_ratio'])) for v in r['completions']]==out
 odds=[v[3] for v in out];assert min(odds)<1<max(odds) and F(1) not in odds
 assert (min(odds),max(odds))==((F(3,5),F(21)) if i==0 else (F(1,21),F(5,3)))
assert all(v is None for v in x['limits'].values());print('R221 eight asymmetric finite tables, no causal finding')
