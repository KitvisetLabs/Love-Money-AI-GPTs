import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r220-balanced-marginal-identification.json').read_text());t=x['toy'];assert (t['original_n'],t['retained_n'])==(16,8)
for idx,s in enumerate(t['scenarios']):
 r=s['retained'];assert [r[0]+r[1],r[2]+r[3],r[0]+r[2],r[1]+r[3]]==[4]*4
 assert F(r[0]*r[3],r[1]*r[2])==F(s['retained_odds_ratio'])
 expected=[]
 for u in range(5):
  a,b,c,d=[i+j for i,j in zip(r,[u,4-u,4-u,u])];assert [a+b,c+d,a+c,b+d]==[8]*4
  expected.append((u,[a,b,c,d],F(a+d,16),F(a*d,b*c)))
 got=[(w['u'],w['full'],F(w['agreement']),F(w['odds_ratio'])) for w in s['completions']];assert got==expected
 q=[w[2] for w in got];assert [q[0],q[-1]]==([F(3,8),F(7,8)] if idx==0 else [F(1,8),F(5,8)])
 odds=[w[3] for w in got];assert (min(odds),max(odds))==((F(9,25),F(49)) if idx==0 else (F(1,49),F(25,9))) and odds.index(F(1))==(1 if idx==0 else 3)
assert all(v is None for v in x['limits'].values());print('R220 ten finite synthetic completions; association not identified')
