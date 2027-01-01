import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r232-all-row-coverage.json').read_text());out=[]
def rat(f):return f'{f.numerator}/{f.denominator}'
for r in o['toy']['cases']:
 N,A=map(sum,r['t']);n,m=[v[0]+v[2] for v in r['t']];assert m==A
 u,v=r['t'][0][2],r['t'][1][2];C,D=2*u-N,2*v-A;th=[]
 for k in map(F,('3/4','4/5','9/10','19/20')):
  l=max(F(0),(k*N-n)/((1-k)*A));yes=C+D*l>0
  assert (n+l*A)/(N+l*A)>=k
  th.append(dict(coverage=rat(k),lambdaCoverage='0' if l==0 else rat(l),allMajorityAtCoverage=yes))
 out.append(dict(max=r['max'],i=r['i'],p=r['p'],C=C,D=D,thresholds=th,jointAllMajorityPossible=not r['i']))
assert out==x['toy']['cases'] and all(all(t['allMajorityAtCoverage'] for t in r['thresholds'])==r['jointAllMajorityPossible'] for r in out) and all(v is None for v in x['limits'].values())
print('R232 stipulated joint constraints, no real evidence')
