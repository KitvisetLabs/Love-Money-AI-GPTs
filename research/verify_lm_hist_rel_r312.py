import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R311.json').read_text());x=json.loads((p/'LM-HIST-REL-R312.json').read_text());assert x['rows']==o['rows']
for i,z in enumerate(x['delta']):
    a,b=[q['range'][i] for q in o['rows']]
    assert a['stable_extremes'] and b['stable_extremes']
    bounds={r['id']:(F(r['L']),F(r['U'])) for r in b['rows']}
    if a['low_id']==b['low_id'] and a['high_id']==b['high_id']: lo=hi=F(0)
    else:
        if a['low_id']==b['low_id']:
            assert z['common']==a['low_id'];positive=b['high_id'];negative=a['high_id']
        else:
            assert a['high_id']==b['high_id']==z['common'];positive=a['low_id'];negative=b['low_id']
        assert (positive,negative)==(z['positive_id'],z['negative_id'])
        lo=bounds[positive][0]-bounds[negative][1];hi=bounds[positive][1]-bounds[negative][0]
    assert (lo,hi)==(F(z['min']),F(z['max'])) and all(abs(100*float(v)-q)<1e-9 for v,q in zip([lo,hi],z['pp']))
assert all(v is None for v in x['limits'].values())
print('R312 shared-extreme conditional difference only')
