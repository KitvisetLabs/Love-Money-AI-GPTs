import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R343.json').read_text());x=json.loads((p/'LM-HIST-REL-R344.json').read_text());s=[F(t['share']) for t in r['shares']];assert x['shares']==r['shares'] and len(s)==3 and sum(s)==1;h=sum(t*t for t in s);e=1/h;assert e==F(x['effective_count']) and 3-e==F(x['effective_count_gap'])>0 and x['equal_count_reference']==3;assert all(t is None for t in x['limits'].values());print('R344 exact reciprocal and strict effective-count gap')
