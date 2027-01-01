import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R306.json').read_text());a=json.loads((p/'LM-HIST-REL-R302.json').read_text())
for r,v in zip(x['rows'],[a['rows'][1:],a['rows']]):
 s=[sum(i['r'][k] for i in v) for k in range(4)]
 simple=[sum(F(100*i['r'][k],i['r'][3]) for i in v)/len(v) for k in range(3)]
 weighted=[F(100*i,s[3]) for i in s[:3]]
 assert r['displayed']==s and r['n']==len(v) and sum(s[:3])-s[3]==r['componentResidual']==1
 for k,u in [('simple',simple),('weighted',weighted),('diff',[a-b for a,b in zip(simple,weighted)])]:assert all(abs(float(i)-j)<1e-9 for i,j in zip(u,r[k]))
assert all(v is None for v in x['limits'].values());print('R306 source-denominator decomposition')
