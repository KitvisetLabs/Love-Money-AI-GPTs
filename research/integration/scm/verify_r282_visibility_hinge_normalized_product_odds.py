import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r281-visibility-hinge-normalized-fraction-product.json').read_text());x=json.loads((p/'2027-01-02-r282-visibility-hinge-normalized-product-odds.json').read_text());u,q=F(r['normal_product']),F(r['normal_gap']);assert u>0 and q>0 and u+q==1;assert u/q==F(x['normal_product_odds']);assert all(t is None for t in x['limits'].values());print('R282 exact normalized product odds')
