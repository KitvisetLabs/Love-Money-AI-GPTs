import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';v=json.loads((p/'LM-HIST-REL-R330.json').read_text());q=json.loads((p/'LM-HIST-REL-R331.json').read_text());x=json.loads((p/'LM-HIST-REL-R332.json').read_text());b=[[F(v['own_extrema']['minimum']),F(q['own_refinement']['maximum_bracket'][1])]]+[list(map(F,t['extrema'])) for t in v['derivatives'][1:]];assert b==[list(map(F,z)) for z in x['bounds']]
rank=[1,2,3,0];assert x['ascending_rank']==rank
for (i,j),t in zip(zip(rank,rank[1:]),x['adjacent_outer_gaps']):
    lo=b[j][0]-b[i][1];hi=b[j][1]-b[i][0];assert (i,j,lo,hi)==(t['lower'],t['upper'],F(t['min']),F(t['max'])) and 0<lo<=hi
assert all(t is None for t in x['limits'].values())
print('R332 positive adjacent bounds prove conditional shift rank')
