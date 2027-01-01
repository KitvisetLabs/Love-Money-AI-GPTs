import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r270-visibility-hinge-effective-variance-count.json').read_text());x=json.loads((p/'2027-01-01-r271-visibility-hinge-effective-variance-fraction.json').read_text());e=F(r['effective_count'])/5;d=F(r['gap_to_equal_count'])/5;assert 0<e<1 and 0<d<1 and e+d==1;assert (e,d)==(F(x['effective_fraction']),F(x['loss_fraction']));assert all(t is None for t in x['limits'].values());print('R271 exact complementary effective-count fractions')
