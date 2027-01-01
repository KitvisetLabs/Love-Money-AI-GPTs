import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r231-coverage-threshold-grid.json').read_text());out=[]
def rat(f):return f'{f.numerator}/{f.denominator}'
for r in o['toy']['cases']:
 N,A=map(sum,r['t']);n,m=[v[0]+v[2] for v in r['t']];assert m==A
 th=[]
 for k in map(F,('3/4','4/5','9/10','19/20')):
  l=max(F(0),(k*N-n)/((1-k)*A));cov=(n+l*A)/(N+l*A);assert cov>=k and (l==0 or cov==k)
  th.append(dict(coverage=rat(k),lambda_min='0' if l==0 else rat(l)))
 u,v=r['t'][0][2],r['t'][1][2];assert (2*u-n>0 and 2*v-A>0) if not r['i'] else (2*u-n<0 and 2*v-A<0)
 out.append(dict(max=r['max'],i=r['i'],p=r['p'],thresholds=th,decisiveMajority=not r['i']))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values())
print('R231 stipulated coverage threshold grid only')
