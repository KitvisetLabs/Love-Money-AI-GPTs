import json,itertools,collections
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r297-scm-joint-positivity.json').read_text()); x=[tuple(x) for x in r['A']+r['B']]; y=[int(v in ((30,'Y'),(50,'X'))) for v in x]; obs=tuple(range(4,8)); C=list(itertools.combinations(range(8),4))
def counts(b,col):return collections.Counter(x[i] if col==2 else x[i][col] for i in b)
R=[b for b in C if counts(b,0)==counts(obs,0)]; M=[b for b in C if counts(b,1)==counts(obs,1)]; B=[b for b in R if b in M]; J=[b for b in C if counts(b,2)==counts(obs,2)]
for arr,n in ((C,70),(R,36),(M,36),(B,18),(J,1)):
 assert len(arr)==n and sum(sum(y[i] for i in b)==4 for b in arr)==1
assert not set(x[:4])&set(x[4:]) and r['full_standardized_contrast'] is r['causal_claim'] is None
print('R297 marginal/joint exact enumeration 70,36,18,1')
