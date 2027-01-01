import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R319.json').read_text());x=json.loads((p/'LM-HIST-REL-R320.json').read_text())
for q,v,n in zip(o['hhi_bounds'],x['normalized_bounds'],[5,6]):
    assert q['scope']==v['scope']
    for a,b in zip(q['components'],v['range']):
        lo,hi=[(n*F(a[k])-1)/(n-1) for k in ['min','max']]
        assert [lo,hi]==[F(b['min']),F(b['max'])] and 0<=lo<=hi<=1 and all(abs(float(z)-v)<1e-12 for z,v in zip([lo,hi],b['value']))
for i,(a,b) in enumerate(zip(*[q['range'] for q in x['normalized_bounds']])):
    assert (F(b['max'])<F(a['min'])) if i==1 else (F(a['max'])<F(b['min']))
assert all(v is None for v in x['limits'].values())
print('R320 exact normalized composition intervals, scope only')
