import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r246-all-k-minimax.json').read_text());x=json.loads((p/'2027-01-01-r247-dual-and-partial-visibility.json').read_text())
for z,c in zip(o['all_k'],x['dual_certificates']):
    q,v=F(c['p']),F(c['value']);assert v==F(z['fixed_state_mixed']['value']);g=[(t['ids'],q*F(t['regrets'][0])+(1-q)*F(t['regrets'][1])-v) for t in z['r']];pos=[a for _,a in g if a>0];assert all(a>=0 for _,a in g) and [ids for ids,a in g if a==0]==c['ties'] and len(pos)==c['strict'] and c['negative']==0 and (min(pos) if pos else None)==(F(c['minimum_strict_gap']) if pos else None)
m=x['intermediate_visibility'];a,b=F(m['a']),F(m['b']);q=b/(a+b);v=a*q;assert F(m['switch'])==b/a and F(m['equalizer'])==q and F(m['hidden_value'])==v and F(m['half_visible_value'])==F(3,2)*v and F(m['fully_visible_value'])==b
for r in (F(0),F(1,2),b/a,F(1)):
    W=lambda u:r*(u*a+(1-u)*b)+(1-r)*max(u*a,(1-u)*b)
    assert min(W(0),W(q),W(1))==min((1+r)*v,b) and a-r*b>0
    if r==b/a:assert W(q/2)==W(0)==W(q)
assert all(v is None for v in x['limits'].values())
print('R247 exact dual certificates and intermediate visibility switch')
