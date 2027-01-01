import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R309.json').read_text());x=json.loads((p/'LM-HIST-REL-R315.json').read_text());rr=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];m=rr[0]['displayed'];b=o['rows'][0]['displayed']
assert rr[0]['residual']==0 and sorted(r['residual'] for r in rr[1:])==[0,0,0,0,1]
verts=[(-5,-5),(3,-5),(5,-3),(5,5),(-5,5)]
assert x['polygon']['vertices']==[list(v) for v in verts]
for a,t in verts:
    assert any(-4<=a-z<=4 and -4<=t-s<=4 and z<=s for z in (-1,1) for s in (-1,1))
sg=lambda x:(x>0)-(x<0)
def w(am,tm,ao,to):return F(am+ao,tm+to)-F(ao,to)
def der(am,tm,ao,to,slope):
    return sg(ao*(tm+to)**2-(am+ao)*to**2) if slope==0 else sg((tm+to-am-ao)*to**2-(to-ao)*(tm+to)**2)
for i,z in enumerate(x['exact']):
    A,T,B,S=2*m[i],2*m[3],2*b[i],2*b[3]
    ma=[(w(A+1,T-1,B-5,S+t),-5,t) for t in (-5,5)]
    mi=[(w(A-1,T+1,B+min(5,t+8),S+t),min(5,t+8),t) for t in (-5,-3,5)]
    signs=[der(A+1,T-1,B-5,S+t,0) for t in (-5,5)]
    assert signs[0]==signs[1]!=0 and signs==z['max_derivative_signs']
    for t in z['min_segments']:
        q=[der(A-1,T+1,B+min(5,v+8),S+v,t['slope']) for v in (t['l'],t['h'])]
        assert q[0]==q[1]!=0 and q==t['signs']
    lo=min(mi);hi=max(ma)
    assert lo[0]==F(z['min']) and hi[0]==F(z['max']) and list(lo[1:])==z['min_at'] and list(hi[1:])==z['max_at']
    assert F(x['outer'][i]['weighted_shift_outer'][0])<=lo[0]<=hi[0]<=F(x['outer'][i]['weighted_shift_outer'][1])
assert all(v is None for v in x['limits'].values())
print('R315 exact conditional weighted-paired shift polygon only')
