import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r250-visibility-affine-envelope.json').read_text());v=json.loads((p/'2027-01-01-r255-symmetric-visibility-spread.json').read_text());x=json.loads((p/'2027-01-01-r256-symmetric-visibility-hinge.json').read_text());assert len(x['hinges'])==6
for k,q,prev in zip(o['envelopes'],x['hinges'],v['visibility_spreads']):
    ls=k['optimal'];V=lambda r:min(F(t['intercept'])+F(t['slope'])*r for t in ls);m=F(1,2);assert k['k']==q['k']
    if len(ls)==1: assert q['threshold'] is None and V(F(0))==V(F(1))==0;continue
    hi,lo=sorted(ls,key=lambda t:F(t['slope']),reverse=True);b=F(hi['slope'])-F(lo['slope']);c=(F(lo['intercept'])-F(hi['intercept']))/b;d0=abs(c-m);assert (c,d0,b/2)==tuple(F(q[t]) for t in ('breakpoint','threshold','slope_half')) and b>0
    gap=lambda d:V(m)-(V(m-d)+V(m+d))/2
    for d in [F(i,200) for i in range(101)]+[d0]:assert gap(d)==b/2*max(F(0),d-d0)
    for t in prev['symmetric_spreads']:assert gap(F(t['spread']))==F(t['gap'])
assert all(t is None for t in x['limits'].values());print('R256 exact hinge law from two affine pieces, 510 checkpoints')
