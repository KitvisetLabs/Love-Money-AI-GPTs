import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R309.json').read_text());o=json.loads((p/'LM-HIST-REL-R307.json').read_text());rr=o['rows']
for z,rows in zip(x['rows'],[rr[1:],rr]):
 n=len(rows);assert n==z['n'] and sum(r['residual'] for r in rows)==1
 A=[sum(r['displayed'][k] for r in rows) for k in range(4)];assert A==z['displayed']
 for i,v in enumerate(z['range']):
  # component/total ratio below one; ratio monotone on t=x edge for residual=1.
  assert 0<A[i]<A[3]
  lo=F(2*A[i]-n,2*A[3]+n);hi=F(2*A[i]+n,2*A[3]-n+2)
  assert (lo,hi)==(F(v['min']),F(v['max'])) and all(abs(100*float(g)-h)<1e-9 for g,h in zip([lo,hi],v['percent']))
  for r in rows:
   for e,t in [(F(-1,2),F(1,2)),(F(1,2),F(1,2) if r['residual'] else F(-1,2))]:
    other=(t-r['residual']-e)/2;assert abs(other)<=F(1,2)
assert all(v is None for v in x['limits'].values());print('R309 conditional component ratio bounds only')
