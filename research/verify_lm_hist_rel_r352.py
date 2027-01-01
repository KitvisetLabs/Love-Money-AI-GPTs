import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R351.json').read_text());x=json.loads((p/'LM-HIST-REL-R352.json').read_text());g=F(r['gap_ratio']);v=g/(1+g);assert g>1 and v==F(r['upper_gap_share'])==F(x['complement_share']) and v+F(r['inverse_gap_sum'])==1;assert all(t is None for t in x['limits'].values());print('R352 complement gap share')
