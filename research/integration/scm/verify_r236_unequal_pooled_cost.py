import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r235-pooled-budget.json').read_text());x=json.loads((p/'2027-01-01-r236-unequal-pooled-cost.json').read_text())
assert x['minimum_budget_order']==o['minimum_budget_order'] and x['toy']==o['toy']
for a,b in zip(o['minimum_budget_order'],x['unequal_cost']):
    assert a['coverage']==b['coverage']
    l=sorted([(F(q['L'])*(2 if q['max']==4 else 1),q['max'],q['p']) for q in a['order']],key=lambda q:q[0])
    assert [(F(q['priced']),q['max'],q['p']) for q in b['ordered']]==l
    for q in b['ordered']:assert q['cost']==(2 if q['max']==4 else 1)
    vals=[q[0] for q in l]
    for k,v in enumerate(b['cumulative'],1):assert F(v)==sum(vals[:k])==min(sum(c) for c in combinations(vals,k))
assert all(v is None for v in x['limits'].values())
print('R236 exact positive-price subset minima, hypothetical only')
