import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r259-visibility-hinge-mean-reachability.json').read_text());x=json.loads((p/'2027-01-01-r260-visibility-hinge-mean-cells.json').read_text());iv={t['k']:tuple(map(F,t['open_interval'])) for t in r['reachable_mean_intervals'] if t['open_interval'] is not None};bounds=sorted({F(0),F(1)}|{v for q in iv.values() for v in q});assert len(bounds)==12 and len(x['open_cells'])==11 and len(x['boundaries'])==12;active=lambda m:sorted(k for k,(a,b) in iv.items() if a<m<b)
for a,b,t in zip(bounds,bounds[1:],x['open_cells']):assert [a,b]==list(map(F,t['range'])) and t['active']==active((a+b)/2)
for a,t in zip(bounds,x['boundaries']):assert a==F(t['mean']) and t['active']==active(a)
assert all(t is None for t in x['limits'].values());print('R260 exact 11 open cells,12 boundary states')
