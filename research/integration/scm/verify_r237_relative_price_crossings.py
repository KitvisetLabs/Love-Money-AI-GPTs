import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r236-unequal-pooled-cost.json').read_text());x=json.loads((p/'2027-01-01-r237-relative-price-crossings.json').read_text());assert x['minimum_budget_order']==o['minimum_budget_order']
for a,b in zip(o['minimum_budget_order'],x['relative_crossings']):
    assert a['coverage']==b['coverage']; vals=[]
    for i in a['order']:
        for j in a['order']:
            if i['max']==4 and j['max']==6 and F(i['L'])>0 and F(j['L'])>0:
                f=F(j['L'])/F(i['L']);vals.append({'a':i['p'],'b':j['p'],'threshold':f'{f.numerator}/{f.denominator}'})
    assert vals==b['values'] and len(vals)==b['positive_crossing_count']
assert [a['positive_crossing_count'] for a in x['relative_crossings']]==[2,3,9,9] and all(v is None for v in x['limits'].values())
print('R237 exact positive relative-price crossing grid only')
