from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
x=json.loads((Path(__file__).parent/'2027-01-01-r208-patthana-causal-identification.json').read_text())
P=lambda bit,p:p if bit else 1-p
j1=[Q(0)]*4;j2=[Q(0)]*4
for f,n in product((0,1),repeat=2): j1[2*f+(f^n)]+=Q(1,2)*P(n,Q(3,8))
for u,a,b in product((0,1),repeat=3): j2[2*(u^a)+(u^b)]+=Q(1,2)*P(a,Q(1,4))*P(b,Q(1,4))
assert j1==j2==[Q(*v) for v in x['observational_joint']]
int1=[sum(P(n,Q(3,8)) for n in (0,1) if f^n) for f in (0,1)]
int2=[sum(Q(1,2)*P(b,Q(1,4)) for u,b in product((0,1),repeat=2) if u^b) for f in (0,1)]
assert int1==[Q(*v) for v in x['interventions']['direct']] and int2==[Q(*v) for v in x['interventions']['shared']]
assert int1[1]-int1[0]==Q(1,4) and int2[1]-int2[0]==0
assert x['direct_text_scope']['citta_to_mind_produced_matter']==[True,False,True]
assert len(x['direct_text_scope']['keys'])==3 and x['source_basis'][-1]['full_text_verified']
assert all(v is None for v in x['limits'].values());print('R208 identical observational margins, differing stipulated causal contrasts; no physical inference')
