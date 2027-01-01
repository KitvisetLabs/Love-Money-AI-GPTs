import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r260-visibility-hinge-mean-cells.json').read_text());x=json.loads((p/'2027-01-01-r261-visibility-hinge-active-count-measure.json').read_text());h=[F(0)]*6
for t,q in zip(r['open_cells'],x['cell_lengths']):
    a,b=map(F,t['range']);k=len(t['active']);assert t['range']==q['range'] and k==q['active_count'] and b-a==F(q['length'])>0;h[k]+=b-a
assert len(x['cell_lengths'])==11 and len(x['measure_by_active_count'])==6
assert h==[F(t['measure']) for t in x['measure_by_active_count']] and h==h[::-1];assert sum(h)==F(x['total_measure'])==1 and sum(k*v for k,v in enumerate(h))==F(x['integrated_active_count'])==F(5,2);assert all(t is None for t in x['limits'].values());print('R261 exact mean-axis count length partition and 5/2 integral')
