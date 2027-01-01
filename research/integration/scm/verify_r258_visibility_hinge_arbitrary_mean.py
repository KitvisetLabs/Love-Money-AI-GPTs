import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r256-symmetric-visibility-hinge.json').read_text());x=json.loads((p/'2027-01-01-r258-visibility-hinge-arbitrary-mean.json').read_text());o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());assert len(x['means'])==3
for a in x['means']:
    m=F(a['mean']);d=min(m,1-m);assert d==F(a['max_spread']);active=[]
    for h,t,k in zip(r['hinges'],a['rows'],o['envelopes']):
        assert h['k']==t['k']==k['k'];V=lambda x:min(F(y['intercept'])+F(y['slope'])*x for y in k['optimal']);gap=V(m)-(V(m-d)+V(m+d))/2
        if h['threshold'] is None:assert t['threshold'] is None and not t['active'] and gap==F(t['gap'])==0;continue
        d0=abs(F(h['breakpoint'])-m);assert d0==F(t['threshold']) and t['active']==(d0<d);assert F(t['gap'])==gap==F(h['slope_half'])*max(F(0),d-d0)
        if t['active']:active.append((d0,t['k']))
    assert a['active_rank']==[k for _,k in sorted(active)]
assert all(t is None for t in x['limits'].values());print('R258 18 exact arbitrary-mean visibility comparisons')
