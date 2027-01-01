import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R342.json').read_text());x=json.loads((p/'LM-HIST-REL-R343.json').read_text());assert x['shares']==r['shares'];s=[F(t['share']) for t in r['shares']];assert len(s)==3 and sum(s)==1 and all(t>0 for t in s);h=sum(t*t for t in s);assert h==F(x['concentration_index']) and F(x['equal_reference'])==F(1,3) and h-F(1,3)==F(x['excess'])>0;assert all(t is None for t in x['limits'].values());print('R343 exact descriptive width concentration exceeds equal reference')
