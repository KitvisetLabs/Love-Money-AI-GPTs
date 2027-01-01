import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R334.json').read_text());x=json.loads((p/'LM-HIST-REL-R335.json').read_text());b=[]
for i,t in enumerate(r['normalized_raw_factors']):
    lo,hi=map(F,t['bounds']);assert lo>0 or hi<0;v=sorted([abs(lo),abs(hi)]);b.append(v);assert x['magnitude_bounds'][i]['component']==i and v==list(map(F,x['magnitude_bounds'][i]['bounds']))
rank=[1,3,2,0];assert x['ascending_rank']==rank and b[0][0]>1 and all(0<t[0]<=t[1]<1 for t in b[1:])
for (i,j),t in zip(zip(rank,rank[1:]),x['adjacent_gaps']):
    lo=b[j][0]-b[i][1];hi=b[j][1]-b[i][0];assert (i,j,lo,hi)==(t['lower'],t['upper'],F(t['min']),F(t['max'])) and 0<lo<=hi
assert all(t is None for t in x['limits'].values());print('R335 exact normalized/raw magnitude rank and gaps')
