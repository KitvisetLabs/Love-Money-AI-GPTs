import json,math
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r217-selection-only-information-boundary.json').read_text());r=x['toy']['rows']
for field,agreement,info in [('assigned','1/2',0),('retained','3/4',x['toy']['retained_information_bits'])]:
 n=sum(a[field] for a in r);p=[F(a[field],n) for a in r]
 for k in ('T','Y'): assert sum(p[i] for i,a in enumerate(r) if a[k]==0)==F(1,2)
 assert sum(p[i] for i,a in enumerate(r) if a['T']==a['Y'])==F(agreement)
 assert math.isclose(sum(float(v)*math.log2(float(4*v)) for v in p if v),info,abs_tol=1e-12)
assert all(sum(a['retained'] for a in r if a['T']==t)*2==sum(a['assigned'] for a in r if a['T']==t) for t in (0,1))
assert all(v is None for v in x['limits'].values());print('R217 selection-only toy: balanced marginals do not imply unselected association')
