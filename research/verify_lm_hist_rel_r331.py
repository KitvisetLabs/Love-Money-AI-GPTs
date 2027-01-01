import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];old=json.loads((p/'LM-HIST-REL-R329.json').read_text());v=json.loads((p/'LM-HIST-REL-R330.json').read_text());x=json.loads((p/'LM-HIST-REL-R331.json').read_text());q=x['own_refinement'];a=[2*t['displayed'][0] for t in r];sg=[t['sign'] for t in v['derivatives'][0]['ranges']];j=sg.index(0);z=[a0+s for a0,s in zip(a,sg)];zz=z[:j]+z[j+1:];S6=sum(zz);Q6=sum(t*t for t in zz);S5=S6-z[0];Q5=Q6-z[0]**2;yl=a[j]-1;lo,hi=map(F,q['root_interval']);L,H=map(F,v['own_extrema']['root_interval']);assert L<=lo<hi<=H
cs=list(map(int,v['derivatives'][0]['residual'][1]['poly']));poly=lambda y:sum(t*y**i for i,t in enumerate(cs));assert poly(lo-yl)>0>poly(hi-yl)
scale=10**9;assert all((t*scale).denominator==1 for t in (lo-yl,hi-yl));assert [int(poly(t-yl)*scale**4) for t in (lo,hi)]==list(map(int,q['poly_sign']))
fun=lambda y:F(1,5)*(Q6+y*y)/(S6+y)**2-F(1,4)*(Q5+y*y)/(S5+y)**2+F(1,20)
low=max(fun(lo),fun(hi));up=F(1,5)*(Q6+hi*hi)/(S6+lo)**2-F(1,4)*(Q5+lo*lo)/(S5+hi)**2+F(1,20);assert [low,up]==list(map(F,q['maximum_bracket'])) and up-low==F(q['width']) and F(x['bracket_remaining'])==(up-low)/F(v['own_extrema']['width'])<F(1,100)
for i,t in enumerate(x['widths']):
    a=old['shift_outer'][i];wo=F(a['max'])-F(a['min']);we=up-F(v['own_extrema']['minimum']) if i==0 else F(v['derivatives'][i]['extrema'][1])-F(v['derivatives'][i]['extrema'][0]);assert (wo,we,we/wo)==tuple(F(t[z]) for z in ('outer_width','tight_width','fraction_remaining')) and 0<we<wo
assert all(t is None for t in x['limits'].values())
print('R331 refined own maximum bracket and width reductions')
