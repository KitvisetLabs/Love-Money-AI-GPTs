import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';o=json.loads((p/'LM-HIST-REL-R319.json').read_text());d=json.loads((p/'LM-HIST-REL-R321.json').read_text());x=json.loads((p/'LM-HIST-REL-R322.json').read_text())
def fun(h,w):return (F(6,5)*(1-w)**2-F(5,4))*h+F(6,5)*w*w+F(1,20)
for i,q in enumerate(x['bounds']):
    S=o['hhi'][0]['components'][i]['total'];M=o['hhi'][1]['components'][i]['total']-S
    wl=F(2*M-1,2*(M+S)+4);wh=F(2*M+1,2*(M+S)-4);assert 0<wl<=wh<1 and [wl,wh]==list(map(F,q['w']))
    h=[F(o['hhi_bounds'][0]['components'][i][j]) for j in ('min','max')];assert F(6,5)*(1-wl)**2-F(5,4)<0
    vals=[]
    for v in h:
        w=[wl,wh];c=v/(1+v)
        if wl<=c<=wh:w.append(c)
        vals.extend(fun(v,t) for t in w)
    lo,hi=min(vals),max(vals);assert [lo,hi]==list(map(F,q['outer']))
    a,b=F(d['difference'][i]['min']),F(d['difference'][i]['max']);L,H=max(a,lo),min(b,hi)
    assert [L,H]==list(map(F,q['intersection'])) and a<L<=H<b
    assert all(abs(float(v)-z)<1e-12 for v,z in zip([L,H],q['value']))
assert all(v is None for v in x['limits'].values())
print('R322 shared-row HHI identity, exact conservative rectangle intersection')
