import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets'
x=json.loads((p/'LM-HIST-REL-R303.json').read_text()); a=json.loads((p/'LM-HIST-REL-R302.json').read_text()); b=json.loads((p/'LM-HIST-REL-R301.json').read_text())
r=x['rows']; assert len(r)==8
for row,src in zip(r[:7],a['rows']+[a['total']]):
 assert (row['pop'],row['area'],row['revenue'])==(src['pop'],src['area'],src['r'])
z=b['province_rows'][0]; assert (r[-1]['pop'],r[-1]['area'],r[-1]['revenue'])==(z['pop'],z['area'],z['rev'])
for v in r:
 z=v['revenue']
 for k,n in zip(('own_pct','state_pct','subsidy_pct'),z[:3]): assert abs(float(F(n*100,z[3]))-v[k])<1e-9
 assert abs(float(F(z[3]*10000,v['pop']))-v['percap'])<1e-9
 assert abs(float(F(v['area']*10000,v['pop']))-v['areaPerCap'])<1e-9
for k,v in x['denominator_difference'].items(): assert abs(r[-2][k]-r[-1][k]-v)<1e-9
assert sum(r[-2]['revenue'][:3])-r[-2]['revenue'][3]==1 and all(v is None for v in x['limits'].values())
print('R303 source-pinned geographic comparison, denominators only')
