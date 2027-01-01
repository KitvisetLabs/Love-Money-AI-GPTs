import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r246-all-k-minimax.json').read_text());x=json.loads((p/'2027-01-01-r248-all-k-partial-visibility.json').read_text())
for k,z in zip(o['all_k'],x['all_k_sampled_regime']):
    assert k['k']==z['k'];prev=F(-1)
    for q in z['results']:
        r=F(q['r']);pts={}
        for v in k['r']:
            R=list(map(F,v['regrets']));M=max(R);pts[tuple(v['ids'])]=[r*M+(1-r)*t for t in R]
        vals=[max(v) for v in pts.values()];pairs=0
        for a,b in itertools.combinations(pts.values(),2):
            u=a[0]-a[1];v=b[0]-b[1]
            if u==v:continue
            t=-v/(u-v)
            if 0<=t<=1:vals.append(t*a[0]+(1-t)*b[0]);pairs+=1
        best=min(vals);t=F(q['q']);A=pts[tuple(q['a'])];B=pts[tuple(q['b'])] if q['b'] is not None else A
        assert best==F(q['value'])==max(t*a+(1-t)*b for a,b in zip(A,B)) and pairs==q['pairs'] and prev<=best;prev=best
        if r==0:assert best==F(k['fixed_state_mixed']['value'])
        if r==1:assert best==F(k['reactive_value'])
assert all(v is None for v in x['limits'].values())
print('R248 all k five visibility regimes, exact optimal mixtures and endpoints')
