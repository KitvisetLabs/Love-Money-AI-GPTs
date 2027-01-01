import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r237-relative-price-crossings.json').read_text());x=json.loads((p/'2027-01-01-r238-price-order-regions.json').read_text())
for a,b,c in zip(o['minimum_budget_order'],o['relative_crossings'],x['order_regions']):
    assert a['coverage']==b['coverage']==c['coverage'];cuts=sorted({F(v['threshold']) for v in b['values']});assert list(map(F,c['cuts']))==cuts
    def price(q,alpha):return F(q['L'])*(alpha if q['max']==4 else 1)
    assert len(c['representatives'])==len(cuts)+1
    for i,q in enumerate(c['representatives']):
        alpha=F(q['alpha']);assert alpha>(cuts[i-1] if i else 0) and (i==len(cuts) or alpha<cuts[i])
        vals=sorted(a['order'],key=lambda v:(price(v,alpha),v['max'],v['p']))
        assert [(v['max'],v['p'],price(v,alpha)) for v in vals]==[(v['max'],v['p'],F(v['priced'])) for v in q['order']]
    for alpha,q in zip(cuts,c['boundaries']):
        assert F(q['alpha'])==alpha;vals=sorted(a['order'],key=lambda v:(price(v,alpha),v['max'],v['p']));groups=[]
        for v in vals:
            h=price(v,alpha)
            if groups and groups[-1][0]==h:groups[-1][1].append([v['max'],v['p']])
            else:groups.append((h,[[v['max'],v['p']]]))
        assert groups==[(F(t['price']),t['cases']) for t in q['groups']]
assert [len(t['representatives']) for t in x['order_regions']]==[3,4,10,10] and all(v is None for v in x['limits'].values())
print('R238 exact price order regions and boundary ties, toy only')
