import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r242-expected-price-timing.json').read_text());x=json.loads((p/'2027-01-01-r243-probability-regions.json').read_text());cuts=x['probability_cuts'];a=next(z for z in o['order_regions'] if z['coverage']=='9/10')
assert sorted(F(q['alpha']) for q in cuts)==sorted(map(F,a['cuts']))
for q in cuts:
    alpha=F(q['alpha']);v=F(q['p']);assert v==(4-alpha)/(3*(1+alpha)) and 0<v<1
ps=[F(0)]+[F(q['p']) for q in cuts]+[F(1)];rr=x['probability_regions']['regions'];v=next(q for q in o['minimum_budget_order'] if q['coverage']=='9/10')['order'];tim=o['k_timing'];assert len(rr)==10
def costs(q):return [F(q['L'])*a for a in ([1,4] if q['max']==4 else [4,1])]
for i,q in enumerate(rr):
    alpha=F(q['p']);assert F(q['lo'])==ps[i]<alpha<ps[i+1]==F(q['hi'])
    s=sorted(v,key=lambda q:(alpha*costs(q)[0]+(1-alpha)*costs(q)[1],q['max'],q['p']));assert q['order']==[[t['max'],t['p']] for t in s]
    a=b=F(0)
    for j,t in enumerate(s):
        k=q['coeff'][j];a+=costs(t)[0];b+=costs(t)[1];c,d=[F(y['cost']) for y in tim[j]['adaptive']]
        assert list(map(F,k['fixed']))==[a-b,b] and list(map(F,k['adaptive']))==[c-d,d] and list(map(F,k['gap']))==[a-b-c+d,b-d]
checks=0
for i,q in enumerate(x['probability_regions']['checks']):
    v=F(q['p']);assert v==ps[i+1]
    for j,z in enumerate(q['checks']):
        a,b=map(F,rr[i]['coeff'][j]['gap']);c,d=map(F,rr[i+1]['coeff'][j]['gap'])
        assert a*v+b==c*v+d==F(z['value']) and z['continuous'];checks+=1
assert checks==54 and all(v is None for v in x['limits'].values())
print('R243 exact 10 probability regions and 54 expected-gap continuity checks')
