import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r230-joint-majority-coverage.json').read_text());out=[]
for r in o['toy']['cases']:
 N,A=map(sum,r['t']);n,m=[v[0]+v[2] for v in r['t']];u,v=r['t'][0][2],r['t'][1][2];assert m==A
 z=max(F(0),F(9*N-10*n,A));assert F(n+z*A,N+z*A)>=F(9,10)
 if z>0:assert F(n+z*A,N+z*A)==F(9,10)
 C,D=2*u-n,2*v-m;assert C>0 and D>0 if not r['i'] else C<0 and D<0
 out.append(dict(max=r['max'],i=r['i'],p=r['p'],coverageAtZero=f'{n}/{N}',coverage90Lambda='0' if z==0 else f'{z.numerator}/{z.denominator}',decisivePositiveMajority=C>0 and D>0))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values())
print('R230 joint hypothetical conditions only')
