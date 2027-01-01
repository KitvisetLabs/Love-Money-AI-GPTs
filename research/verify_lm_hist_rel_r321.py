import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R320.json').read_text());x=json.loads((p/'LM-HIST-REL-R321.json').read_text())
a,b=[q['range'] for q in o['normalized_bounds']]
for i,(q,r,d) in enumerate(zip(a,b,x['difference'])):
    lo=F(r['min'])-F(q['max']);hi=F(r['max'])-F(q['min'])
    assert d['component']==i and [lo,hi]==[F(d['min']),F(d['max'])] and lo<=hi
    assert (hi<0) if i==1 else (lo>0)
    assert all(abs(float(v)-w)<1e-12 for v,w in zip([lo,hi],d['value']))
assert all(v is None for v in x['limits'].values())
print('R321 exact conservative cross-scope difference, shared rows not sharp')
