import json,math
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r218-selection-direction-boundary.json').read_text())
assert x['toy']['assigned']==[4]*4
for r in x['toy']['rows']:
 a,b,c,d=r['retained'];n=a+b+c+d
 assert n==8 and a+b==c+d==a+c==b+d==4
 assert F(a+d,n)==F(r['agreement'])
 assert math.isclose(sum(v/n*math.log2(4*v/n) for v in [a,b,c,d] if v),r['information_bits'],abs_tol=1e-12)
assert x['toy']['rows'][1]['information_bits']==x['toy']['rows'][2]['information_bits']
assert all(v is None for v in x['limits'].values());print('R218 equal marginal coverage, opposite selection direction, no actual sensing')
