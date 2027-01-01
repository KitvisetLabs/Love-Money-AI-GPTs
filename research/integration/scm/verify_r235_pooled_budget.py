import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r234-budget-order-statistic.json').read_text());x=json.loads((p/'2027-01-01-r235-pooled-budget.json').read_text())
assert x['minimum_budget_order']==o['minimum_budget_order'] and x['toy']==o['toy']
for a,b in zip(o['minimum_budget_order'],x['pooled_minimum']):
    assert a['coverage']==b['coverage']
    l=[F(q['L']) for q in a['order']]
    for k,v in enumerate(b['cumulative'],1):
        assert F(v)==sum(l[:k])==min(sum(c) for c in combinations(l,k))
l=[F(q['L']) for q in o['minimum_budget_order'][2]['order']]
for q in x['equal_comparison_90']:
    B=F(q['budget']);assert q['independent']==sum(sum(l[:k])<=B for k in range(1,7)) and q['equal']==sum(v<=B/6 for v in l)
assert all(v is None for v in x['limits'].values())
print('R235 pooled toy minimum via exact exhaustive subsets')
