import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r240-slope-and-timing.json').read_text());x=json.loads((p/'2027-01-01-r241-all-k-price-timing.json').read_text())
v=next(q for q in o['minimum_budget_order'] if q['coverage']=='9/10')['order'];prices=o['price_timing']['price_states'];cost=lambda c,s:sum(F(a['L'])*s[0 if a['max']==4 else 1] for a in c)
idkey=lambda a:(a['max'],a['p'])
for q in x['k_timing']:
    ss=list(combinations(v,q['k']));fixed=min(max(cost(a,s) for s in prices) for a in ss);adaptive=max(min(cost(a,s) for a in ss) for s in prices)
    chosen=[a for a in v if list(idkey(a)) in q['fixed']]
    assert len(chosen)==q['k'] and max(cost(chosen,s) for s in prices)==fixed==F(q['fixed_worst']) and adaptive==F(q['adaptive_worst'])
    for s,a in zip(prices,q['adaptive']):
        chosen=[t for t in v if list(idkey(t)) in a['ids']];assert len(chosen)==q['k'] and cost(chosen,s)==F(a['cost'])==min(cost(t,s) for t in ss)
    assert q['strict']==(fixed>adaptive)
assert [q['strict'] for q in x['k_timing']]==[True]*5+[False] and all(v is None for v in x['limits'].values())
print('R241 exhaustive toy all-k price timing subset minima')
