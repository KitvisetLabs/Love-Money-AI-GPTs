import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());x=json.loads((p/'2027-01-01-r255-symmetric-visibility-spread.json').read_text());assert len(x['visibility_spreads'])==6
for k,q in zip(o['envelopes'],x['visibility_spreads']):
    ls=k['optimal'];V=lambda r:min(F(t['intercept'])+F(t['slope'])*r for t in ls);m=F(1,2);b=V(m);assert k['k']==q['k'] and b==F(q['unobserved']);last=F(0)
    for d,t in zip([F(i,8) for i in range(5)],q['symmetric_spreads']):
        a=(V(m-d)+V(m+d))/2;g=b-a;assert d==F(t['spread']) and [m-d,m+d]==list(map(F,t['regimes'])) and (a,g)==(F(t['observed']),F(t['gap'])) and g>=last;last=g
    assert len(q['symmetric_spreads'])==5
    if k['k']==6: assert last==0
    else: assert last>0
assert all(t is None for t in x['limits'].values())
print('R255 exact 30 symmetric visibility comparisons')
