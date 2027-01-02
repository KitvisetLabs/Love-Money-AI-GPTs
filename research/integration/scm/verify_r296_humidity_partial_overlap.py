import json,itertools
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r296-scm-humidity-partial-overlap.json').read_text())
x=r['A']+r['B']; y=[int(v==50) for v in x]
assert sum(x[:4])==sum(x[4:])==180
c=list(itertools.combinations(range(8),4)); assert len(c)==70
assert sum(sum(y[i] for i in b)>=3 for b in c)==17
valid=[b for b in c if sorted(x[i] for i in b)==sorted(r['B'])]
assert len(valid)==12 and all(sum(y[i] for i in b)==3 for b in valid)
assert set(r['A'])&set(r['B'])==set(r['overlap']) and r['full_standardized_contrast'] is None
assert r['causal_claim'] is None
print('R296 partial overlap 17/70, 12 legal, no full contrast')
