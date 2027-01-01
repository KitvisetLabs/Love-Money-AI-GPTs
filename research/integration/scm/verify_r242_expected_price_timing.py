import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r241-all-k-price-timing.json').read_text());x=json.loads((p/'2027-01-01-r242-expected-price-timing.json').read_text());v=next(q for q in o['minimum_budget_order'] if q['coverage']=='9/10')['order'];s=o['price_timing']['price_states']
cost=lambda a,z:sum(F(q['L'])*z[0 if q['max']==4 else 1] for q in a)
n=0
for q in x['expected_timing']:
    p1=F(q['p']);weights=[p1,1-p1];expect=lambda a:sum(w*cost(a,z) for w,z in zip(weights,s))
    for r in q['results']:
        ss=list(combinations(v,r['k']));fixed=min(expect(a) for a in ss);adapt=sum(w*min(cost(a,z) for a in ss) for w,z in zip(weights,s));gap=fixed-adapt;chosen=[a for a in v if [a['max'],a['p']] in r['fixed_ids']]
        assert len(chosen)==r['k'] and expect(chosen)==fixed==F(r['fixed']) and adapt==F(r['adaptive']) and gap==F(r['gap']) and gap>=0 and r['strict']==(gap>0); n+=gap>0
assert n==15 and all(v is None for v in x['limits'].values())
print('R242 exhaustive expected timing: 15 strict synthetic gaps,3 ties')
