import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());x=json.loads((p/'2027-01-01-r251-visibility-area.json').read_text())
for k,q in zip(o['envelopes'],x['uniform_regime_area']):
    lines=[t for t in k['optimal'] if F(t['interval'][0])<F(t['interval'][1])];area=F(0);width=F(0)
    for t in lines:
        lo,hi=map(F,t['interval']);a,b=F(t['intercept']),F(t['slope']);area+=(hi-lo)*(2*a+b*(lo+hi))/2;width+=hi-lo
    plateau=next(t for t in lines if F(t['slope'])==0);m=F(plateau['intercept']);s=next((F(t['slope']) for t in lines if F(t['slope'])>0),F(0));h=F(plateau['interval'][0]);assert width==1 and q['k']==k['k'] and (area,m,m-area,s,h)==tuple(F(q[z]) for z in ('uniform_area','plateau','benefit_area','slope','threshold')) and m-area==s*h*h/2
assert all(t is None for t in x['limits'].values())
print('R251 exact uniform-regime areas and triangular benefit')
