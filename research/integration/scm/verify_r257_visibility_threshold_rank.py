import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r256-symmetric-visibility-hinge.json').read_text());x=json.loads((p/'2027-01-01-r257-visibility-hinge-threshold-rank.json').read_text());h={t['k']:F(t['threshold']) for t in r['hinges'] if t['threshold'] is not None};rank=sorted(h,key=h.get);assert rank==x['threshold_rank']==[4,2,1,5,3]
for (i,j),t in zip(zip(rank,rank[1:]),x['adjacent_gaps']):assert (i,j,h[j]-h[i])==(t['lower'],t['upper'],F(t['gap'])) and h[j]>h[i]
points=[F(0)]+[h[k] for k in rank]+[F(1,2)];assert all(a<b for a,b in zip(points,points[1:]));assert [sum(t<(a+b)/2 for t in h.values()) for a,b in zip(points,points[1:])]==x['active_counts']==list(range(6));assert [sum(t<h[k] for t in h.values()) for k in rank]==list(range(5));assert all(t is None for t in x['limits'].values());print('R257 exact threshold order gaps and six visibility regimes')
