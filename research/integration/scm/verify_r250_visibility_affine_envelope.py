import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r246-all-k-minimax.json').read_text());prev=json.loads((p/'2027-01-01-r249-visibility-plateau.json').read_text());x=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text())
for k,z,h in zip(o['all_k'],x['envelopes'],prev['plateau']):
    r=[(v['ids'],list(map(F,v['regrets']))) for v in k['r']];lines=[(ids,None,F(1),max(a),F(0)) for ids,a in r]
    for (ia,a),(ib,b) in itertools.combinations(r,2):
        u=a[0]-a[1];v=b[0]-b[1]
        if u==v:continue
        q=-v/(u-v)
        if not 0<=q<=1:continue
        val=q*a[0]+(1-q)*b[0];react=q*max(a)+(1-q)*max(b);lines.append((ia,ib,q,val,react-val))
    out=[]
    for ia,ib,q,a,b in lines:
        lo,hi=F(0),F(1);ok=True
        for _,_,_,c,d in lines:
            u=b-d;v=c-a
            if u>0:hi=min(hi,v/u)
            elif u<0:lo=max(lo,v/u)
            elif v<0:ok=False;break
        if ok and lo<=hi:out.append(dict(a=ia,b=ib,q=str(q.numerator)+'/'+str(q.denominator),intercept=str(a.numerator)+'/'+str(a.denominator),slope=str(b.numerator)+'/'+str(b.denominator),interval=[str(t.numerator)+'/'+str(t.denominator) for t in (lo,hi)]))
    assert out==z['optimal'] and len(lines)==z['lines'];positive=[q for q in out if F(q['interval'][0])<F(q['interval'][1])];assert len(positive)==(1 if k['k']==6 else 2)
    assert min(F(q['interval'][0]) for q in positive if F(q['slope'])==0)==F(h['r'])
assert all(v is None for v in x['limits'].values())
print('R250 full exact affine envelopes; plateau matches R249')
