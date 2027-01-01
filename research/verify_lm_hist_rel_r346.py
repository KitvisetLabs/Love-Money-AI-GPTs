import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R345.json').read_text());x=json.loads((p/'LM-HIST-REL-R346.json').read_text());s=[F(t['share']) for t in r['shares']];assert len(s)==3 and sum(s)==1 and x['shares']==r['shares'];hi=max(s);lo=min(s);assert hi-lo==F(x['range'])>0 and (hi+lo)/2==F(x['midpoint']);assert all(t is None for t in x['limits'].values());print('R346 exact extreme-share range and midpoint')
