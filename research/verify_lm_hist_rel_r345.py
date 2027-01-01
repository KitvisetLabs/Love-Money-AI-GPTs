import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R344.json').read_text());x=json.loads((p/'LM-HIST-REL-R345.json').read_text());s={t['component']:F(t['share']) for t in r['shares']};assert len(s)==3 and sum(s.values())==1 and x['shares']==r['shares'];hi=max(s,key=s.get);lo=min(s,key=s.get);assert (hi,lo)==(x['max_share_component'],x['min_share_component'])==(2,3);assert s[hi]/s[lo]==F(x['max_min_ratio'])>1;assert all(t is None for t in x['limits'].values());print('R345 exact max/min descriptive width ratio')
