import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R336.json').read_text());x=json.loads((p/'LM-HIST-REL-R337.json').read_text());b={t['component']:list(map(F,t['bounds'])) for t in r['attenuated']};rank=r['attenuation_rank'];assert x['rank']==rank==[2,3,1] and x['own_amplification']==r['amplification_own'] and x['attenuation_bounds']==r['attenuated']
for (i,j),t in zip(zip(rank,rank[1:]),x['adjacent_gaps']):assert (i,j,b[j][0]-b[i][1],b[j][1]-b[i][0])==(t['lower'],t['upper'],F(t['min']),F(t['max'])) and 0<F(t['min'])<=F(t['max'])
assert all(t is None for t in x['limits'].values());print('R337 exact attenuation adjacent gaps')
