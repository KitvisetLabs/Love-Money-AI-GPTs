import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r229-decisive-coverage.json').read_text())
def rat(f):return f'{f.numerator}/{f.denominator}'
out=[]
for r in o['toy']['cases']:
 N,A=map(sum,r['t']);n,m=[v[0]+v[2] for v in r['t']];u,v=r['t'][0][2],r['t'][1][2];C,D=2*u-n,2*v-m
 vals=[]
 for l in (0,1,2):
  allp=F(u+l*v,N+l*A);dec=F(u+l*v,n+l*m);cov=F(n+l*m,N+l*A);assert allp==dec*cov
  vals.append(dict(lambda_=l,allPositive=rat(allp),decisivePositive=rat(dec),coverage=rat(cov)))
 for t in vals:t['lambda']=t.pop('lambda_')
 assert C>0 and D>0 if not r['i'] else C<0 and D<0
 out.append(dict(max=r['max'],i=r['i'],p=r['p'],C=C,D=D,values=vals,nonzeroMajorityAllWeights=C>0 and D>0))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values())
print('R229 stipulated decisive denominator and coverage only')
