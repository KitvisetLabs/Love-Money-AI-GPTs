import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r212-energy-density-flux-meaning-boundary.json').read_text())
for r in x['toy']['rows']:
 a,b=r['E'],r['B_scaled'];u=F(sum(y*y for y in a+b),2);s=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
 assert u==F(*r['u']) and s==r['S']
a,b,c=x['toy']['rows'];assert a['E']==b['E']==c['E'] and a['u']==b['u']==[1,1] and a['S']==[-v for v in b['S']] and c['S']==[0,0,0]
assert all(v is None for v in x['limits'].values());print('R212 equal energy density, opposite flux; no actual message or physical observation')
