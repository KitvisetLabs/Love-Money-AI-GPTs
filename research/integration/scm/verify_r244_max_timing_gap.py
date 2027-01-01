import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r243-probability-regions.json').read_text());x=json.loads((p/'2027-01-01-r244-max-timing-gap.json').read_text());r=o['probability_regions']['regions']
for j,q in enumerate(x['maximum']):
    values={}
    for z in r:
        a,b=map(F,z['coeff'][j]['gap'])
        for v in (F(z['lo']),F(z['hi'])):
            w=a*v+b
            assert v not in values or w==values[v]
            values[v]=w
    m=max(values.values());at=sorted(v for v,w in values.items() if w==m)
    assert q['k']==j+1 and m==F(q['max_gap']) and at==list(map(F,q['at'])) and len(values)==11
    if j==5:
        assert q['all_p'] and m==0 and all(list(map(F,z['coeff'][j]['gap']))==[0,0] for z in r)
    else: assert not q['all_p'] and len(at)==1 and m>0
assert all(v is None for v in x['limits'].values())
print('R244 exact maxima at 11 endpoints, k6 identically zero')
