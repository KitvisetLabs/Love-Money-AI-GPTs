import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R346.json').read_text());x=json.loads((p/'LM-HIST-REL-R347.json').read_text());s={t['component']:F(t['share']) for t in r['shares']};m=sorted(s,key=s.get)[1];assert m==x['middle_component']==1 and sum(s.values())==1;mid=(min(s.values())+max(s.values()))/2;assert mid==F(r['midpoint']) and s[m]-mid==F(x['middle_minus_midpoint'])<0;assert all(t is None for t in x['limits'].values());print('R347 exact signed middle width-share deviation')
