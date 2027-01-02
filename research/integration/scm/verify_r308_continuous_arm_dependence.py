import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads(Path('research/integration/scm/2027-01-02-r308-continuous-arm-dependence.json').read_text());assert len(x['rows'])==80
for r in x['rows']:
 d,k,w=map(F,(r['delta'],r['kappa'],r['width']));p=sorted(set(z for z in [0,d,5-w,5,w-5] if 0<=z<=d));q=sorted(set(y for z in p for y in [z-k,z,z+k] if 0<=y<=d))
 assert p==list(map(F,r['breakpoints'])) and q==list(map(F,r['candidate_offsets']))
 g=lambda z:(min(F(1),max(F(0),(w-5+z)/w))+max(F(0),(w-5-z)/w))/F(2)
 v=max(g(b)-g(a) for a in q for b in q if abs(a-b)<=k);a,b=map(F,r['witness'])
 assert 0<=a<=d and 0<=b<=d and abs(a-b)<=k and g(b)-g(a)==v==F(r['arm_contrast'])
 L=max(0,min(40+d,45)-max(40-d,45-w));assert F(r['row_contrast'])==min(k,L)/w and v<=F(r['row_contrast']) and F(r['common_contrast'])==0
assert x['actual_error_dependence'] is x['actual_response_width'] is x['actual_sensing'] is None
print('80 continuous dependence profiles and exact witnesses pass')
