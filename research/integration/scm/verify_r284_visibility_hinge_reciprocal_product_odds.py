import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r283-visibility-hinge-inverted-product-odds.json').read_text());x=json.loads((p/'2027-01-02-r284-visibility-hinge-reciprocal-product-odds.json').read_text());o=F(r['normal_product_odds']);v=1/o;assert o>0 and v==F(x['reciprocal_normal_product_odds'])==F(r['recovered_normal_gap'])/F(r['recovered_normal_product']);assert all(t is None for t in x['limits'].values());print('R284 exact reciprocal product odds')
