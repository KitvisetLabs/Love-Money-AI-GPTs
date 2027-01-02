import json,itertools
from pathlib import Path
from fractions import Fraction
r=json.loads(Path('research/integration/scm/2027-01-02-r299-scm-pooled-support-bounds.json').read_text());c=r['cells'];pooled=[];equal=[]
for a,b,d in itertools.product((0,1),repeat=3):
 diff=[0,a,1-b,1-d];pooled.append(sum(Fraction(x['n_A']+x['n_B'],8)*y for x,y in zip(c,diff)));equal.append(sum(Fraction(y,4) for y in diff))
assert [str(min(pooled)),str(max(pooled))]==r['pooled_bounds'] and [str(min(equal)),str(max(equal))]==r['equal_cell_bounds']
assert r['actual_causal_claim'] is None
print('R299 sharp toy bounds 0..5/8 and 0..3/4')
