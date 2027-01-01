import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r282-visibility-hinge-normalized-product-odds.json').read_text());x=json.loads((p/'2027-01-02-r283-visibility-hinge-inverted-product-odds.json').read_text());o=F(r['normal_product_odds']);u=o/(1+o);q=1/(1+o);assert o>0 and u+q==1 and u==F(r['normal_product'])==F(x['recovered_normal_product']) and q==F(r['normal_gap'])==F(x['recovered_normal_gap']);assert all(t is None for t in x['limits'].values());print('R283 exact product odds inversion')
