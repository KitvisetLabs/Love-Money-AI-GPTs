import json,math
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r214-discrete-channel-ambiguity-boundary.json').read_text())
for r in x['toy']['rows']:
 p=F(*r['flip']); joint={(m,y):F(1,2)*(1-p if m==y else p) for m in (0,1) for y in (0,1)}
 assert all(sum(joint[m,y] for m in (0,1))==F(1,2) for y in (0,1))
 i=sum(float(v)*math.log2(float(v*4)) for v in joint.values() if v)
 assert math.isclose(i,r['mutual_information_bits'],abs_tol=1e-12)
 assert math.isclose(1-i,r['conditional_entropy_bits'],abs_tol=1e-12)
 assert F(str(r['identity_mapping_accuracy']))==1-p and F(str(r['known_optimal_mapping_accuracy']))==max(p,1-p)
assert x['toy']['rows'][0]['mutual_information_bits']==x['toy']['rows'][-1]['mutual_information_bits']==1
assert x['toy']['rows'][2]['mutual_information_bits']==0 and all(v is None for v in x['limits'].values())
print('R214 abstract binary channel: orientation ambiguous, no actual source or measurement')
