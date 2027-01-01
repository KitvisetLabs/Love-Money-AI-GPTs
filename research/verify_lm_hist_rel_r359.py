import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R358.json').read_text());x=json.loads((p/'LM-HIST-REL-R359.json').read_text());o=F(r['product_gap_ratio']);g=1/(1+o);assert o>0 and g==F(r['normalized_gap'])==F(x['recovered_gap']);assert F(r['recovered_product'])+g==1;assert all(t is None for t in x['limits'].values());print('R359 recovered normalized gap')
