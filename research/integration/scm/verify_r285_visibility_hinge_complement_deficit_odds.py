import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r284-visibility-hinge-reciprocal-product-odds.json').read_text());x=json.loads((p/'2027-01-02-r285-visibility-hinge-complement-deficit-odds.json').read_text());q=F(r['recovered_normal_gap']);assert 0<q<1 and q/(1-q)==F(r['reciprocal_normal_product_odds'])==F(x['deficit_odds_from_complement']);assert all(t is None for t in x['limits'].values());print('R285 exact complement deficit odds')
