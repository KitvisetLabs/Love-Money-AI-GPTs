import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R336.json').read_text());v=json.loads((p/'LM-HIST-REL-R340.json').read_text());x=json.loads((p/'LM-HIST-REL-R341.json').read_text());w={t['component']:F(t['bounds'][1])-F(t['bounds'][0]) for t in r['attenuated']};assert w=={t['component']:F(t['width']) for t in x['individual_widths']};mean=F(v['residual_mean'][1])-F(v['residual_mean'][0]);assert mean==F(x['mean_width'])==sum(w.values())/3==F(v['attenuation_mean'][1])-F(v['attenuation_mean'][0]);assert sorted(w,key=w.get)==x['individual_width_rank']==[3,1,2] and w[3]<w[1]<mean<w[2];assert all(t is None for t in x['limits'].values());print('R341 exact individual and descriptive complement widths')
