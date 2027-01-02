import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads(Path('research/integration/scm/2027-01-02-r306-paired-error-discontinuity.json').read_text(),parse_float=F)
assert len(x['rows'])==32
for r in x['rows']:
 d,k=r['delta'],r['kappa']; a,b=r['witness_positive']['A'],r['witness_positive']['B']; c=r['mode']=='closed'
 m=4 if k>0 and (d>=5 if c else d>5) else 0
 assert r['min']==-m and r['max']==m
 for q,aa,bb in zip(x['reported'],a,b):
  assert abs(aa-q)<=d and abs(bb-q)<=d and abs(aa-bb)<=k
 f=lambda y: 45<=y<=55 if c else 45<y<55
 assert sum(map(f,a))-sum(map(f,b))==m
assert x['actual_measurements'] is None
print('32 paired-error profiles and witnesses verified')
