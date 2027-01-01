import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets'
x=json.loads((p/'LM-HIST-REL-R304.json').read_text());a=json.loads((p/'LM-HIST-REL-R302.json').read_text());r=x['rows'];s=a['rows']
assert len(r)==2 and [v['id'] for v in s]==[24,110,111,112,113,114]
for z,v in zip(r,[s[:1],s[1:]]):
 assert z['population']==sum(i['pop'] for i in v) and z['area']==sum(i['area'] for i in v)
 assert z['revenue']==[sum(i['r'][k] for i in v) for k in range(4)]
 for k,n in zip(('ownShare','state','subsidy'),z['revenue'][:3]):assert abs(float(F(n*100,z['revenue'][3]))-z[k])<1e-9
 assert abs(float(F(z['revenue'][3]*10000,z['population']))-z['perPop'])<1e-9
assert sum(r[1]['revenue'][:3])-r[1]['revenue'][3]==1 and all(v is None for v in x['limits'].values())
print('R304 type-separated source rows, descriptive denominators only')
