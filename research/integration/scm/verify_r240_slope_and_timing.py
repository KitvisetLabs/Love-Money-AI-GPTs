import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r239-affine-pooled-minimum.json').read_text());x=json.loads((p/'2027-01-01-r240-slope-and-timing.json').read_text());n=d=0
for a,b in zip(o['affine'],x['slope_transitions']):
    assert a['coverage']==b['coverage']
    for i,t in enumerate(b['transitions']):
        assert t['alpha']==a['boundaries'][i]['alpha']
        for k,z in enumerate(t['slopes']):
            delta=F(a['regions'][i]['coeff'][k]['a'])-F(a['regions'][i+1]['coeff'][k]['a'])
            assert delta==F(z['drop'])>=0 and z['nonincreasing'] and z['strict']==(delta>0);n+=1;d+=delta>0
assert (n,d)==(138,23)
q=x['price_timing'];a,b=map(F,(q['class_minima']['max4'],q['class_minima']['max6']));rows=[[a*i,b*j] for i,j in q['price_states']]
assert min(max(r[i] for r in rows) for i in (0,1))==F(q['fixed_worst']) and max(min(r) for r in rows)==F(q['adaptive_worst'])
assert all(v is None for v in x['limits'].values())
print('R240 exact concavity slope checks and stipulated timing contrast')
