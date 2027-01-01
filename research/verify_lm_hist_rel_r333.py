import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R327.json').read_text());v=json.loads((p/'LM-HIST-REL-R332.json').read_text());x=json.loads((p/'LM-HIST-REL-R333.json').read_text());bs=[]
for i,q in enumerate(x['ratio_bounds']):
    raw=list(map(F,r['derivatives'][i]['extrema']));sh=list(map(F,v['bounds'][i]));assert raw==list(map(F,q['raw'])) and sh==list(map(F,q['shift'])) and (raw[0]>0 or raw[1]<0);z=[u/t for u in sh for t in raw];bounds=[min(z),max(z)];assert q['component']==i and bounds==list(map(F,q['ratio']));bs.append(bounds)
rank=[2,3,1,0];assert x['rank']==rank and all(bs[i][1]<bs[j][0] for i,j in zip(rank,rank[1:]));assert bs[0][0]>0 and -1<bs[1][0]<=bs[1][1]<0 and bs[2][1]<-1 and bs[3][1]<-1;assert all(t is None for t in x['limits'].values());print('R333 exact ratio outer bounds and conditional signs')
