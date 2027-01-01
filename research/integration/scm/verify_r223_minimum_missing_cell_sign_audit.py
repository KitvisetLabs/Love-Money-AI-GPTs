import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r223-minimum-missing-cell-sign-audit.json').read_text());t=x['toy'];out=[]
for maxc in [4,6]:
 for i,r in enumerate(t['retained']):
  a=[]
  for c in range(2,maxc+1):
   for u in range(max(0,c-4),min(c,4)+1):
    j,k,l,m=[v+w for v,w in zip(r,[u,4-u,c-u,4-c+u])];det=j*m-k*l
    assert det==8*(j+m-8) and j+m==(6 if i else 10)-c+2*u
    a.append(dict(c=c,u=u,det=det,agreement=j+m))
  count=lambda a:[sum(z['det']<0 for z in a),sum(z['det']==0 for z in a),sum(z['det']>0 for z in a)]
  k=2 if maxc==4 else 3;selected=[z for z in a if z['u']<=1] if i else [z for z in a if z['u']>=k]
  witness=next(z for z in a if z['u']==(2 if i else k-1) and z['det']==0)
  out.append(dict(max=maxc,i=i,n=len(a),signs=count(a),threshold='le1' if i else f'ge{k}',chosen=len(selected),chosen_signs=count(selected),weak_witness=witness))
assert out==t['audit'] and all(v is None for v in x['limits'].values());print('R223 finite count audit; no real or probabilistic observation')
