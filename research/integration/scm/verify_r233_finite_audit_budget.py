import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
o=json.loads((p/'2027-01-01-r232-all-row-coverage.json').read_text())
x=json.loads((p/'2027-01-01-r233-finite-audit-budget.json').read_text())
assert x['toy']==o['toy']
for row in x['budgets']:
    b=F(row['budget'])
    for j,z in enumerate(row['counts']):
        n=[0,0]
        for c in o['toy']['cases']:
            t=c['thresholds'][j];assert t['coverage']==z['coverage']
            l=F(t['lambdaCoverage'])
            if l<=b and max(c['C']+c['D']*l,c['C']+c['D']*b)>0:n[c['i']]+=1
        assert n==[z['feasible'],0]
assert all(v is None for v in x['limits'].values())
print('R233 finite stipulated budget and coverage constraints only')
