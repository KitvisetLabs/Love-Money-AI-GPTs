import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R354.json').read_text());x=json.loads((p/'LM-HIST-REL-R355.json').read_text());d=F(1,4)-F(r['product']);assert d>0 and d==F(r['squared_difference'])/4==F(x['product_gap']);assert all(t is None for t in x['limits'].values());print('R355 exact product deficit identity')
