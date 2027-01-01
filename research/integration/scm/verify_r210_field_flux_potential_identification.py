import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r210-field-flux-potential-identification.json').read_text())
for c in x['toy']['configs']:
 q=sum(q for _,q in c['charges']);v=sum(F(q,abs(pos)) for pos,q in c['charges']);e=sum(F(-pos*q,abs(pos)**3) for pos,q in c['charges'])
 assert q==c['Q']==c['flux_scaled'] and v==c['V'] and e==c['E'] and c['I']==0
assert [c['E'] for c in x['toy']['configs']]==[0,2,-2]
assert all(v is None for v in x['limits'].values());print('R210 normalized electrostatic nonidentification; no measured effect')
