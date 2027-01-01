import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;old=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r228-audit-majority-threshold.json').read_text());out=[]
for r in old['toy']['cases']:
 N,A=map(sum,r['t']);u,v=r['t'][0][2],r['t'][1][2];C,D=2*u-N,2*v-A;t=F(-C,D)
 scope=('all lambda≥0 strict' if C>0 else 'lambda>0' if C==0 else 'lambda>threshold') if D>0 else ('lambda<threshold' if C>0 else 'none strict')
 out.append(dict(max=r['max'],i=r['i'],p=r['p'],C=C,D=D,break_even=f'{t.numerator}/{t.denominator}',scope=scope))
 if t>=0:assert F(u+t*v,N+t*A)==F(1,2)
assert out==x['toy']['cases'] and sum(r['scope']=='lambda>threshold' for r in out)==1 and all(v is None for v in x['limits'].values())
print('R228 stipulated threshold, no actual signal')
