import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r256-symmetric-visibility-hinge.json').read_text());x=json.loads((p/'2027-01-01-r259-visibility-hinge-mean-reachability.json').read_text());assert len(x['reachable_mean_intervals'])==6
for h,t in zip(r['hinges'],x['reachable_mean_intervals']):
    assert h['k']==t['k']
    if h['breakpoint'] is None: assert t['open_interval'] is None;continue
    c=F(h['breakpoint']);a,b=c/2,(1+c)/2;assert [a,b]==list(map(F,t['open_interval'])) and 0<a<F(1,2)<b<1
    for m in [F(i,200) for i in range(201)]+[a,b]:assert (abs(c-m)<min(m,1-m))==(a<m<b)
assert all(t is None for t in x['limits'].values());print('R259 exact reachable mean interval; 1015 checkpoints')
