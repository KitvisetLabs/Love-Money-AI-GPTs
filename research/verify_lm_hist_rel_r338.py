import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R337.json').read_text());x=json.loads((p/'LM-HIST-REL-R338.json').read_text());a=r['attenuation_bounds'];assert a==x['attenuation_bounds'] and len(a)==3 and {t['component'] for t in a}=={1,2,3};b=[list(map(F,t['bounds'])) for t in a];assert all(0<t[0]<=t[1]<1 for t in b);assert list(map(F,x['descriptive_sum']))==[sum(t[i] for t in b) for i in (0,1)];assert all(t is None for t in x['limits'].values());print('R338 exact descriptive attenuation sum; not aggregate currency')
