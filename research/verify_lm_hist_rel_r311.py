import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
x=json.loads((p/'LM-HIST-REL-R311.json').read_text()); rows=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows']
for z,rr in zip(x['rows'],[rows[1:],rows]):
    assert len(rr)==z['n']
    for i,v in enumerate(z['range']):
        bounds={r['id']:(F(2*r['displayed'][i]-1,2*r['displayed'][3]+1),F(2*r['displayed'][i]+1,2*r['displayed'][3]-1+2*r['residual'])) for r in rr}
        assert {r['id']:(F(r['L']),F(r['U'])) for r in v['rows']}==bounds
        lo=v['low_id'];hi=v['high_id']
        assert all(bounds[lo][1]<a[0] for k,a in bounds.items() if k!=lo)
        assert all(bounds[hi][0]>a[1] for k,a in bounds.items() if k!=hi)
        mn=bounds[hi][0]-bounds[lo][1];mx=bounds[hi][1]-bounds[lo][0]
        assert (mn,mx)==(F(v['min']),F(v['max'])) and v['stable_extremes']
        assert all(abs(100*float(a)-b)<1e-9 for a,b in zip([mn,mx],v['percent_points']))
assert all(v is None for v in x['limits'].values())
print('R311 conditional component spread, stable extreme identities only')
