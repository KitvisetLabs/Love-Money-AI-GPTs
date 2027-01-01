import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r222-missing-margin-sensitivity.json').read_text());s=x['toy'];assert s['missing_col_first_set']==[2,3,4,5,6]
for i,r in enumerate(s['scenarios']):
 out=[]
 for c in s['missing_col_first_set']:
  for u in range(max(0,c-4),min(4,c)+1):
   a,b,cc,d=[v+w for v,w in zip(r['retained'],[u,4-u,c-u,4-c+u])];assert [a+b,cc+d,a+cc,b+d]==[8,8,4+c,12-c]
   out.append((c,u,[a,b,cc,d],F(a+d,16),F(a*d,b*cc),a*d-b*cc))
 assert [(v['col'],v['u'],v['full'],F(v['agreement']),F(v['odds_ratio']),v['det']) for v in r['completions']]==out and len(out)==19
 assert [v[0] for v in out if v[5]==0]==[2,4,6]
 assert (min(v[4] for v in out),max(v[4] for v in out))==((F(9,25),F(49)) if i==0 else (F(1,49),F(25,9)))
 assert all(v[5]>=0 if i==0 else v[5]<=0 for v in out if v[0] in (2,6))
assert all(v is None for v in x['limits'].values());print('R222 38 finite margin sensitivity completions; no observed data')
