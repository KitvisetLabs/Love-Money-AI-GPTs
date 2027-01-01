import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R356.json').read_text());x=json.loads((p/'LM-HIST-REL-R357.json').read_text());u=F(r['normalized_product']);d=F(r['normalized_gap']);assert u+d==1 and 0<u<d and u/d==F(x['product_gap_ratio']);assert all(t is None for t in x['limits'].values());print('R357 exact normalized product ratio')
