import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R347.json').read_text());x=json.loads((p/'LM-HIST-REL-R348.json').read_text());a=2*F(r['middle_minus_midpoint'])/F(r['range']);assert -1<a<0 and a==F(x['asymmetry']);assert all(t is None for t in x['limits'].values());print('R348 exact negative middle width-share asymmetry')
