import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
old=json.loads((p/'2027-01-01-r226-sign-audit-joint.json').read_text());x=json.loads((p/'2027-01-01-r227-audit-reweighting.json').read_text())
def rat(f):return f'{f.numerator}/{f.denominator}'
out=[]
for row in old['toy']['cases']:
 N,A=map(sum,row['t']);u,v=row['t'][0][2],row['t'][1][2];der=v*N-u*A
 assert der<0 if row['i'] else der>0
 weights=[dict(lambda_=rat(l),positive=rat((u+l*v)/(N+l*A))) for l in map(F,('0','1/2','1','2'))]
 for w in weights:w['lambda']=w.pop('lambda_')
 out.append(dict(max=row['max'],i=row['i'],p=row['p'],weights=weights,auditOnly=rat(F(v,A)),monotonic='nonincreasing' if row['i'] else 'nondecreasing'))
assert out==x['toy']['cases'] and all(v is None for v in x['limits'].values())
print('R227 stipulated reweighting only')
