import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';a=json.loads((p/'LM-HIST-REL-R323.json').read_text());b=json.loads((p/'LM-HIST-REL-R327.json').read_text());x=json.loads((p/'LM-HIST-REL-R329.json').read_text())
for i,q in enumerate(x['shift_outer']):
    u,v=map(F,a['exact_box_extrema'][i]);r,s=map(F,b['derivatives'][i]['extrema']);lo,hi=u-s,v-r;assert q['component']==i and [lo,hi]==[F(q['min']),F(q['max'])] and 0<lo<=hi
assert all(v is None for v in x['limits'].values())
print('R329 exact conservative normalization shift positive in all four components')
