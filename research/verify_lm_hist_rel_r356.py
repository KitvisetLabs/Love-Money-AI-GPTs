import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R355.json').read_text());x=json.loads((p/'LM-HIST-REL-R356.json').read_text());u=4*F(r['product']);d=4*F(r['product_gap']);assert 0<u<1 and 0<d<1 and u+d==1 and d==F(r['squared_difference']);assert (u,d)==(F(x['normalized_product']),F(x['normalized_gap']));assert all(t is None for t in x['limits'].values());print('R356 exact normalized product and complement')
