import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads(Path('research/integration/scm/2027-01-02-r312-general-independent-row-bounds.json').read_text());assert len(x['rows'])==125
for r in x['rows']:
 d,k,w=map(F,(r['delta'],r['kappa'],r['width']));lo,hi=40-d,40+d
 lr=max(F(0),min(hi,F(45))-max(lo,45-w));lf=max(F(0),min(hi,55+w)-max(lo,F(55)));v=min(k,max(lr,lf))/w
 p={z for z in [lo,hi,45-w,F(45),F(55),55+w] if lo<=z<=hi};q={y for z in p for y in [z-k,z,z+k] if lo<=y<=hi}
 f=lambda y:max(F(0),F(1)-max(F(0),45-y,y-55)/w);assert max(f(b)-f(a) for a in q for b in q if abs(a-b)<=k)==v
 a,b=map(lambda z:list(map(F,z)),(r['row_witness_A'],r['row_witness_B']));assert all(abs(q-aa)<=d and abs(q-bb)<=d and abs(aa-bb)<=k for q,aa,bb in zip([40,40,60,60],a,b))
 assert sum(f(bb)-f(aa) for aa,bb in zip(a,b))/F(4)==v==F(r['row_contrast']) and F(r['rise_length'])==lr and F(r['fall_length'])==lf
 assert 0==F(r['shared_contrast'])<=F(r['arm_contrast'])<=v
assert x['actual_response'] is x['actual_error_dependence'] is x['actual_effect'] is None
print('125 exact row envelopes and nested arm constraints verified')
