import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R349.json').read_text());x=json.loads((p/'LM-HIST-REL-R350.json').read_text());lo=F(r['lower_gap_share']);hi=F(r['upper_gap_share']);assert 0<lo<hi and lo+hi==1 and hi/lo==F(x['gap_ratio'])>1;assert all(t is None for t in x['limits'].values());print('R350 exact adjacent gap ratio')
