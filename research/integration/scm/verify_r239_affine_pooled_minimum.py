import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r238-price-order-regions.json').read_text());x=json.loads((p/'2027-01-01-r239-affine-pooled-minimum.json').read_text())
checks=regions=0
for a,b in zip(o['order_regions'],x['affine']):
    assert a['coverage']==b['coverage']
    for q,v in zip(a['representatives'],b['regions']):
        assert q['alpha']==v['alpha'];regions+=1;aa=bb=F(0)
        for t,z in zip(q['order'],v['coeff']):
            if t['max']==4:aa+=F(t['L'])
            else:bb+=F(t['L'])
            assert (aa,bb)==(F(z['a']),F(z['b']))
    for i,q in enumerate(b['boundaries']):
        alpha=F(q['alpha']);assert alpha==F(a['cuts'][i])
        for k,z in enumerate(q['values']):
            u,v=[b['regions'][j]['coeff'][k] for j in (i,i+1)]
            assert F(u['a'])*alpha+F(u['b'])==F(v['a'])*alpha+F(v['b'])==F(z['value']) and z['continuous'];checks+=1
assert (regions,checks)==(27,138) and all(v is None for v in x['limits'].values())
print('R239 27 affine profiles and 138 exact boundary continuity checks')
