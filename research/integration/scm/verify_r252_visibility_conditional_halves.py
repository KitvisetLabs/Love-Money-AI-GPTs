import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());prev=json.loads((p/'2027-01-01-r251-visibility-area.json').read_text());x=json.loads((p/'2027-01-01-r252-visibility-conditional-halves.json').read_text())
for k,q,z in zip(o['envelopes'],x['conditional_halves'],prev['uniform_regime_area']):
    lines=[t for t in k['optimal'] if F(t['interval'][0])<F(t['interval'][1])];m=F(z['plateau']);means=[];benefits=[];areas=[]
    for t in q['bands']:
        L,H=map(F,t['band']);area=F(0);covered=F(0)
        for v in lines:
            lo,hi=map(F,v['interval']);lo=max(lo,L);hi=min(hi,H)
            if lo>=hi:continue
            a,b=F(v['intercept']),F(v['slope']);area+=(hi-lo)*(2*a+b*(lo+hi))/2;covered+=hi-lo
        assert covered==H-L;mean=area/covered;benefit=m-mean;assert (area,mean,benefit)==tuple(F(t[s]) for s in ('area','mean','benefit'));means.append(mean);benefits.append(benefit);areas.append(area)
    assert sum(areas)==sum(means)/2==F(z['uniform_area']) and sum(benefits)/2==F(z['benefit_area']);assert benefits[0]>=benefits[1]>=0
    if k['k']>=4:assert benefits[1]==0
assert all(t is None for t in x['limits'].values())
print('R252 exact two half-regime integrals, full mean reconciled')
