import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;o=json.loads((p/'2027-01-01-r243-probability-regions.json').read_text());x=json.loads((p/'2027-01-01-r245-timing-area-and-move-order.json').read_text());r=o['probability_regions']['regions']
for j,q in enumerate(x['uniform_probability_area']):
    areas=[]
    for z in r:
        a,b=map(F,z['coeff'][j]['gap']);lo,hi=map(F,[z['lo'],z['hi']]);u=a*lo+b;v=a*hi+b
        assert u>=0 and v>=0
        areas.append((hi-lo)*(u+v)/2)
    assert q['k']==j+1 and areas==list(map(F,q['areas'])) and sum(areas)==F(q['uniform_area'])
    assert abs(float(sum(areas))-q['value'])<1e-12
m=x['move_order'];a=F(m['r_A_state2']);b=F(m['r_B_state1']);q=F(m['mixed_choose_A']);v=F(m['fixed_state_before_draw'])
# Independently reconstruct k=1 two action regrets from the 90% candidates.
t=next(z for z in o['minimum_budget_order'] if z['coverage']=='9/10')['order'];A=min(F(z['L']) for z in t if z['max']==4);B=min(F(z['L']) for z in t if z['max']==6)
assert A==F(51,29) and B==F(113,71) and a==4*A-B and b==4*B-A
assert a>b>0 and q==b/(a+b) and q*a==(1-q)*b==v and v<b
assert F(m['deterministic_minimax'])==F(m['reactive_state_after_draw_minimax'])==b
assert all(z is None for z in x['limits'].values())
print('R245 exact area across 10 regions and state observation minimax guard')
