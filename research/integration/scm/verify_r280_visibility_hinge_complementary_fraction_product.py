import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r279-visibility-hinge-recovered-fraction-odds.json').read_text());x=json.loads((p/'2027-01-01-r280-visibility-hinge-complementary-fraction-product.json').read_text());e=F(r['recovered_fraction']);d=F(r['deficit_recovered']);assert e+d==1 and e>0 and d>0 and e-d==F(x['fraction_difference']);assert (e-d)**2==F(x['squared_difference']) and e*d==F(x['fraction_product']) and (e-d)**2+4*e*d==1;assert all(t is None for t in x['limits'].values());print('R280 exact complementary fraction identity')
