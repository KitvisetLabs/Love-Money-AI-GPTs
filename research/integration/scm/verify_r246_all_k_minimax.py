import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r243-probability-regions.json').read_text());prior=json.loads((p/'2027-01-01-r244-max-timing-gap.json').read_text());x=json.loads((p/'2027-01-01-r246-all-k-minimax.json').read_text());v=next(q['order'] for q in o['minimum_budget_order'] if q['coverage']=='9/10')
for k,d in enumerate(x['all_k'],1):
    opts={}
    for ids in itertools.combinations(range(6),k):opts[ids]=[sum(F(v[j]['L'])*([1,4] if v[j]['max']==4 else [4,1])[i] for j in ids) for i in (0,1)]
    m=[min(z[i] for z in opts.values()) for i in (0,1)];r={ids:[v0-m[i] for i,v0 in enumerate(z)] for ids,z in opts.items()};assert len(r)==d['options'] and all(r[tuple(z['ids'])]==list(map(F,z['regrets'])) for z in d['r'])
    det=min(map(max,r.values()));vals=[det];pairs=0
    for a,b in itertools.combinations(r.values(),2):
        d1=a[0]-a[1];d2=b[0]-b[1]
        if d1==d2:continue
        q=-d2/(d1-d2)
        if 0<=q<=1:pairs+=1;vals.append(q*a[0]+(1-q)*b[0])
    best=min(vals);m0=d['fixed_state_mixed'];A=r[tuple(m0['a'])];B=r[tuple(m0['b'])] if m0['b'] is not None else A;q=F(m0['q'])
    assert pairs==d['equalizer_pairs'] and best==F(m0['value'])==F(prior['maximum'][k-1]['max_gap']) and max(q*a+(1-q)*b for a,b in zip(A,B))==best
    assert det==F(d['deterministic']['value'])==F(d['reactive_value']) and max(r[tuple(d['deterministic']['ids'])])==det
assert all(t is None for t in x['limits'].values())
print('R246 all six exact minimax values equal expected-gap dual maxima')
