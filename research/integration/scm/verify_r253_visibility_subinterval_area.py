import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());prev=json.loads((p/'2027-01-01-r251-visibility-area.json').read_text());x=json.loads((p/'2027-01-01-r253-visibility-subinterval-area.json').read_text())
for k,q,z in zip(o['envelopes'],x['subintervals'],prev['uniform_regime_area']):
    lines=[v for v in k['optimal'] if F(v['interval'][0])<F(v['interval'][1])];m=F(z['plateau']);s,t=F(q['slope']),F(q['threshold']);means=[]
    for b in q['bands']:
        L,H=map(F,b['band']);area=F(0);covered=F(0)
        for v in lines:
            lo,hi=map(F,v['interval']);lo=max(lo,L);hi=min(hi,H)
            if lo>=hi:continue
            a,c=F(v['intercept']),F(v['slope']);area+=(hi-lo)*(2*a+c*(lo+hi))/2;covered+=hi-lo
        assert covered==H-L;benefit=s*(max(t-L,0)**2-max(t-H,0)**2)/(2*(H-L));mean=area/covered;assert benefit==m-mean==F(b['benefit']) and mean==F(b['mean']);means.append(mean)
    assert sum(means[:4])/4==F(z['uniform_area'])
assert all(t is None for t in x['limits'].values())
print('R253 exact general visibility subinterval formula versus affine integration')
