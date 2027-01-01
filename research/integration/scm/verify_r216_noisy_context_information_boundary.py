import json,math
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r216-noisy-context-information-boundary.json').read_text())
for r in x['toy']['rows']:
 p=F(*r['error']);j=defaultdict(F)
 for m,t,e in product((0,1),repeat=3):
  j[m,m^t,t^e]+=F(1,4)*(p if e else 1-p)
 def entropy(indices):
  q=defaultdict(F)
  for a,v in j.items(): q[tuple(a[i] for i in indices)]+=v
  return -sum(float(v)*math.log2(float(v)) for v in q.values() if v)
 i=lambda b:entropy([0])+entropy(b)-entropy([0]+b)
 assert math.isclose(i([1]),r['M_Y'],abs_tol=1e-12) and math.isclose(i([2]),r['M_Z'],abs_tol=1e-12) and math.isclose(i([1,2]),r['M_Y_Z'],abs_tol=1e-12)
assert all(v is None for v in x['limits'].values());print('R216 stipulated noisy context only')
