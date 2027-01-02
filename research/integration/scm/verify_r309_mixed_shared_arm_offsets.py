import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads(Path('research/integration/scm/2027-01-02-r309-mixed-shared-arm-offsets.json').read_text());assert len(x['rows'])==144
def opt(d,k,w):
 p={z for z in [F(0),d,5-w,F(5),w-5] if 0<=z<=d};q={y for z in p for y in [z-k,z,z+k] if 0<=y<=d}
 g=lambda z:(min(F(1),max(F(0),(w-5+z)/w))+max(F(0),(w-5-z)/w))/F(2)
 return max(g(b)-g(a) for a in q for b in q if abs(a-b)<=k),g
for r in x['rows']:
 s,e,k,w=map(F,(r['sigma'],r['eta'],r['kappa'],r['width']));d=s+e;ke=min(2*e,k);v,g=opt(d,ke,w);v0,_=opt(e,ke,w);z=r['witness'];sh,a,b,da,db=map(F,(z['shared'],z['arm_A'],z['arm_B'],z['offset_A'],z['offset_B']))
 assert abs(sh)<=s and abs(a)<=e and abs(b)<=e and abs(a-b)<=k and da==sh+a and db==sh+b
 assert F(r['projected_delta'])==d and F(r['projected_kappa'])==ke and F(r['mixed_contrast'])==v==g(db)-g(da) and F(r['differential_only_contrast'])==v0<=v and F(r['shared_only'])==0
assert x['actual_calibration'] is x['actual_effect'] is None
print('144 exact mixed offset projection witnesses pass')
