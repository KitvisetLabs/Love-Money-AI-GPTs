import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R357.json').read_text());x=json.loads((p/'LM-HIST-REL-R358.json').read_text());o=F(r['product_gap_ratio']);v=o/(1+o);assert o>0 and v==F(r['normalized_product'])==F(x['recovered_product']);assert all(t is None for t in x['limits'].values());print('R358 recovered normalized product')
