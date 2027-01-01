import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());x=json.loads((p/'2027-01-01-r254-regime-information-jensen.json').read_text())
for k,q in zip(o['envelopes'],x['regime_comparison']):
    ls=k['optimal'];V=lambda r:min(F(t['intercept'])+F(t['slope'])*r for t in ls);a=(V(F(0))+V(F(1)))/2;b=V(F(1,2));assert k['k']==q['k'] and (a,b,b-a)==tuple(F(q[t]) for t in ('observed','unobserved','gap')) and b>=a
    if k['k']<6:assert b>a
    else:assert b==a==0
assert all(t is None for t in x['limits'].values())
print('R254 exact visibility Jensen gaps all k')
