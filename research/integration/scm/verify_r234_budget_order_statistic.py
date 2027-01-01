import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r233-finite-audit-budget.json').read_text());x=json.loads((p/'2027-01-01-r234-budget-order-statistic.json').read_text())
assert x['toy']==o['toy']
for j,g in enumerate(x['minimum_budget_order']):
    d=[]
    for c in o['toy']['cases']:
        t=c['thresholds'][j];assert t['coverage']==g['coverage'];l=F(t['lambdaCoverage'])
        if c['i']==0:
            assert c['D']>0 and c['C']+c['D']*l>0
            d.append(dict(max=c['max'],p=c['p'],L=t['lambdaCoverage']))
        else: assert c['C']<0 and c['D']<0
    d.sort(key=lambda q:F(q['L']))
    assert d==g['order'] and len(d)==6
assert all(v is None for v in x['limits'].values())
print('R234 exact budget order statistics, stipulated only')
