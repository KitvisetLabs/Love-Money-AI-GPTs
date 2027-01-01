import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R341.json').read_text());x=json.loads((p/'LM-HIST-REL-R342.json').read_text());w={t['component']:F(t['width']) for t in r['individual_widths']};T=sum(w.values());assert T==F(x['total_width'])>0 and x['individual_widths']==r['individual_widths'];s={t['component']:F(t['share']) for t in x['shares']};assert s=={i:v/T for i,v in w.items()} and sum(s.values())==1 and sorted(s,key=s.get)==x['rank']==[3,1,2];assert all(t is None for t in x['limits'].values());print('R342 exact descriptive width shares sum1')
