import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
rr=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];x=json.loads((p/'LM-HIST-REL-R319.json').read_text())
def H(a):return sum(v*v for v in a)/sum(a)**2
for q,r in zip(x['hhi_bounds'],[rr[1:],rr]):
    for i,v in enumerate(q['components']):
        a=[2*t['displayed'][i] for t in r];signs=[]
        for j,z in enumerate(a):
            o=a[:j]+a[j+1:];lo=(z-1)*sum(t-1 for t in o)-sum((t+1)**2 for t in o);hi=(z+1)*sum(t+1 for t in o)-sum((t-1)**2 for t in o);sg=1 if lo>0 else -1 if hi<0 else 0
            signs.append(sg);assert v['signs'][j]==dict(id=r[j]['id'],lo=lo,hi=hi,sign=sg)
        w=[]
        for mode in (-1,1):
            b=[F(z+mode*s) for z,s in zip(a,signs)]
            if 0 not in signs:out=H(b)
            else:
                assert signs.count(0)==1 and i==0 and q['scope']=='fiveSAO';j=signs.index(0);o=b[:j]+b[j+1:];stat=sum(z*z for z in o)/sum(o);cs=[F(a[j]-1),F(a[j]+1)]
                if cs[0]<=stat<=cs[1]:cs.append(stat)
                arr=[]
                for t in cs:b[j]=t;arr.append((H(b),t))
                out,at=(min(arr) if mode==-1 else max(arr));ref=v['ambiguous']['min' if mode==-1 else 'max'];assert out==F(ref['hhi']) and at==F(ref['x'])
            w.append(out)
        assert w==[F(v['min']),F(v['max'])] and all(abs(float(t)-z)<1e-12 for t,z in zip(w,v['value']))
assert all(v is None for v in x['limits'].values())
print('R319 exact single-component conditional HHI, one stationary coordinate')
