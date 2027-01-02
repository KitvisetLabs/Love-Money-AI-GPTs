import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads(Path('research/integration/scm/2027-01-02-r311-general-offset-breakpoints.json').read_text());assert len(x['rows'])==125
for r in x['rows']:
 d,k,w=map(F,(r['delta'],r['kappa'],r['width']));p=sorted(set(z for z in [F(0),d,5-w,F(5),F(15),15+w,w-5] if 0<=z<=d));q=sorted(set(y for z in p for y in [z-k,z,z+k] if 0<=y<=d))
 assert p==list(map(F,r['breakpoints'])) and q==list(map(F,r['candidates']))
 f=lambda v:max(F(0),F(1)-max(F(0),45-v,v-55)/w);g=lambda z:(f(40+z)+f(60+z))/F(2)
 v=max(g(b)-g(a) for a in q for b in q if abs(a-b)<=k);a,b=map(F,r['witness'])
 assert 0<=a<=d and 0<=b<=d and abs(a-b)<=k and v==g(b)-g(a)==F(r['contrast'])<=F(r['global_lipschitz_bound'])==min(F(1),k/w)
 if d==6:
  L=max(F(0),min(d,F(5))-abs(5-w)) if w<=10 else max(F(0),min(d,w-5)-5)
  assert v==min(k,L)/(2*w)
assert x['actual_response'] is x['actual_effect'] is None
print('125 exact general offset profiles and narrow overlap verified')
