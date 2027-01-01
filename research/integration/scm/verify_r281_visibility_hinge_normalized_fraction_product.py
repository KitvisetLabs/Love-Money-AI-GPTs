import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r280-visibility-hinge-complementary-fraction-product.json').read_text());x=json.loads((p/'2027-01-01-r281-visibility-hinge-normalized-fraction-product.json').read_text());u=4*F(r['fraction_product']);q=1-u;assert u>0 and q>0 and u+q==1 and q==F(r['squared_difference']);assert (u,q)==(F(x['normal_product']),F(x['normal_gap']));assert all(t is None for t in x['limits'].values());print('R281 exact normalized complementary fractions')
