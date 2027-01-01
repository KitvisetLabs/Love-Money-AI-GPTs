import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r288-visibility-hinge-odds-difference.json').read_text());x=json.loads((p/'2027-01-02-r289-visibility-hinge-product-deficit-odds-ratio.json').read_text());u=F(r['normal_product_odds']);v=F(r['recovered_deficit_odds_check']);assert u>0 and v>0 and u*v==1 and u/v==u*u==F(x['product_to_deficit_odds_ratio']);assert all(t is None for t in x['limits'].values());print('R289 exact odds ratio')
