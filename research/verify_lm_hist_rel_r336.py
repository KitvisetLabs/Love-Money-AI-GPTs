import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R335.json').read_text());x=json.loads((p/'LM-HIST-REL-R336.json').read_text());m=[list(map(F,t['bounds'])) for t in r['magnitude_bounds']];assert m[0][0]>1 and all(0<t[0]<=t[1]<1 for t in m[1:]);assert [t-1 for t in m[0]]==list(map(F,x['amplification_own']));a={}
for t in x['attenuated']:
    i=t['component'];a[i]=[1-m[i][1],1-m[i][0]];assert a[i]==list(map(F,t['bounds']))
rank=[2,3,1];assert x['attenuation_rank']==rank and all(a[i][1]<a[j][0] for i,j in zip(rank,rank[1:]));assert all(t is None for t in x['limits'].values());print('R336 exact distinct attenuation and amplification')
