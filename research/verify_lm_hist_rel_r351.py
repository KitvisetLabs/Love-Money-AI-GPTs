import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R350.json').read_text());x=json.loads((p/'LM-HIST-REL-R351.json').read_text());g=F(r['gap_ratio']);v=1/(1+g);assert g>1 and v==F(r['lower_gap_share'])==F(x['inverse_gap_sum']);assert all(t is None for t in x['limits'].values());print('R351 inverse gap ratio identity')
