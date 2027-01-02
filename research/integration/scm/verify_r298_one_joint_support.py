import json,itertools,collections
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r298-scm-one-joint-support.json').read_text());x=[tuple(v) for v in r['A']+r['B']];y=[int(v in ((30,'Y'),(50,'X'))) for v in x];c=list(itertools.combinations(range(8),4));obs=tuple(range(4,8));j=[b for b in c if collections.Counter(x[i] for i in b)==collections.Counter(x[i] for i in obs)]
assert len(c)==70 and sum(sum(y[i] for i in b)==3 for b in c)==5
assert len(j)==3 and all(sum(y[i] for i in b)==3 for b in j)
assert set(x[:4])&set(x[4:])=={(30,'X')} and r['full_standardized_contrast'] is None and r['causal_claim'] is None
print('R298 one joint cell exact, 3 assignments, no full effect')
