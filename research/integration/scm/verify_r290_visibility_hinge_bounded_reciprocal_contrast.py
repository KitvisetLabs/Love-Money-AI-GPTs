import json
from pathlib import Path
from fractions import Fraction as F
d=Path(__file__).parent
r=json.loads((d/'2027-01-02-r289-visibility-hinge-product-deficit-odds-ratio.json').read_text());x=json.loads((d/'2027-01-02-r290-visibility-hinge-bounded-reciprocal-contrast.json').read_text())
p,q,u,v=map(F,(r['normal_product'],r['normal_gap'],r['normal_product_odds'],r['reciprocal_normal_product_odds']))
assert p+q==1 and p>0 and q>0 and u==p/q and v==q/p
z=(u-v)/(u+v)
assert -1<z<1 and z==(p-q)/(p*p+q*q)==(u*u-1)/(u*u+1)==F(x['contrast'])==F(x['from_probability']) and (v-u)/(v+u)==F(x['swapped'])==-z
n=x['negative_control']; a,b,c,e=[F(n[k]) for k in ('p','q','u','v')]
assert (c-e)/(c+e)==F(n['contrast']) and (a-b)/(a*a+b*b)==F(n['complementary_formula']) and F(n['contrast'])!=F(n['complementary_formula'])
assert all(v is None for v in x['limits'].values())
print('R290 exact reciprocal contrast and negative control')
