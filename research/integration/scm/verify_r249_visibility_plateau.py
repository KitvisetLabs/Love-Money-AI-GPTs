import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r246-all-k-minimax.json').read_text());x=json.loads((p/'2027-01-01-r249-visibility-plateau.json').read_text())
for k,z in zip(o['all_k'],x['plateau']):
    m=F(k['deterministic']['value']);lower=[(F(0),F(0),'q>=0')];upper=[(F(1),F(0),'q<=1')];zs=[]
    for v in k['r']:
        A,B=map(F,v['regrets']);D=A-B;C=m-B;E=max(A,B)-m;assert E>=0
        if D>0:lower.append((C/D,-E/D,v['ids']))
        elif D<0:upper.append((C/D,-E/D,v['ids']))
        else:zs.append((C,E,v['ids']))
    lam=F(0);witness=None
    for a,b,i in lower:
        for c,d,j in upper:
            coeff=d-b;rhs=a-c;assert coeff>=0
            if coeff>0 and rhs/coeff>lam:lam=rhs/coeff;witness=[i,j]
            elif coeff==0:assert rhs<=0
    for C,E,i in zs:
        if E>0 and C/E>lam:lam=C/E;witness=[i]
        elif E==0:assert C<=0
    lo=max(a+b*lam for a,b,_ in lower);hi=min(a+b*lam for a,b,_ in upper)
    assert 0<=lo<=hi<=1 and lam==F(z['lambda']) and lam/(1+lam)==F(z['r']) and [lo,hi]==list(map(F,z['q_interval'])) and witness==z['witness']
    if lam>0:
        t=lam/2;assert max(a+b*t for a,b,_ in lower)>min(a+b*t for a,b,_ in upper) or any(C>E*t for C,E,_ in zs)
assert all(v is None for v in x['limits'].values())
print('R249 exact first feasible dual plateau threshold for all k')
