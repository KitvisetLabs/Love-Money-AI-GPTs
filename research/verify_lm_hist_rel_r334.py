import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R333.json').read_text());x=json.loads((p/'LM-HIST-REL-R334.json').read_text());b=[list(map(F,t['ratio'])) for t in r['ratio_bounds']];rank=r['rank'];assert rank==x['ascending_rank']
for i,t in enumerate(x['normalized_raw_factors']):assert t['component']==i and list(map(F,t['bounds']))==[1+v for v in b[i]]
for (i,j),t in zip(zip(rank,rank[1:]),x['adjacent_gaps']):
    lo=b[j][0]-b[i][1];hi=b[j][1]-b[i][0];assert (i,j,lo,hi)==(t['lower'],t['upper'],F(t['min']),F(t['max'])) and 0<lo<=hi
assert all(t is None for t in x['limits'].values());print('R334 exact translated factor and ratio rank gaps')
