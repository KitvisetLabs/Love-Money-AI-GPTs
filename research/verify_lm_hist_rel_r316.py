import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
w=json.loads((p/'LM-HIST-REL-R315.json').read_text());e=json.loads((p/'LM-HIST-REL-R313.json').read_text());x=json.loads((p/'LM-HIST-REL-R316.json').read_text())
for i,q in enumerate(x['difference']):
    lo=F(w['exact'][i]['min'])-F(e['mean_delta'][i]['max']);hi=F(w['exact'][i]['max'])-F(e['mean_delta'][i]['min'])
    assert (lo,hi)==(F(q['min']),F(q['max'])) and all(abs(100*float(v)-a)<1e-9 for v,a in zip([lo,hi],q['pp']))
    old=list(map(F,w['outer'][i]['difference_outer']));assert old[0]<=lo<=hi<=old[1]
assert all(v is None for v in x['limits'].values())
print('R316 tighter conservative paired difference; not exact jointly')
