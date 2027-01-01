import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R311.json').read_text());x=json.loads((p/'LM-HIST-REL-R313.json').read_text());assert x['rows']==o['rows']
for i,z in enumerate(x['mean_delta']):
    b=o['rows'][1]['range'][i]['rows'];m=next(r for r in b if r['id']==24);others=[r for r in b if r['id']!=24];assert len(others)==5
    lo=(F(m['L'])-sum(F(r['U']) for r in others)/5)/6
    hi=(F(m['U'])-sum(F(r['L']) for r in others)/5)/6
    assert (lo,hi)==(F(z['min']),F(z['max'])) and all(abs(100*float(v)-q)<1e-9 for v,q in zip([lo,hi],z['pp']))
assert all(v is None for v in x['limits'].values())
print('R313 paired equal-organization mean shift only')
