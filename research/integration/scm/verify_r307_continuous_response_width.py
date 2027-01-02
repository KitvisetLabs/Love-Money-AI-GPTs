import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads(Path('research/integration/scm/2027-01-02-r307-continuous-response-width.json').read_text());assert len(x['rows'])==64
for r in x['rows']:
 d,k,w=map(F,(r['delta'],r['kappa'],r['width']));L=max(0,min(40+d,45)-max(40-d,45-w));z=min(k,L)/w
 assert F(r['rising_overlap'])==L and F(r['contrast'])==z and F(r['global_lipschitz_bound'])==min(1,k/w)
 a,b=map(lambda q:list(map(F,q)),(r['witness_A'],r['witness_B']));f=lambda y:max(0,1-max(0,45-y,y-55)/w)
 for t,aa,bb in zip(x['reported'],a,b):
  assert abs(t-aa)<=d and abs(t-bb)<=d and abs(aa-bb)<=k
 assert sum(f(bb)-f(aa) for aa,bb in zip(a,b))/4==z
 assert r['binary_closed_contrast']==int(k>0 and d>=5)
assert x['actual_measurements'] is x['actual_lipschitz_constant'] is None
print('64 exact continuous widths/witnesses passed')
