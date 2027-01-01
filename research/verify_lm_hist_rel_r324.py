import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';a,b,c,d=[json.loads((p/f'LM-HIST-REL-R{i}.json').read_text()) for i in range(321,325)]
for i,z in enumerate(d['widths']):
    x=a['difference'][i];y=b['bounds'][i]['intersection'];q=c['exact_box_extrema'][i];w=[F(x['max'])-F(x['min']),F(y[1])-F(y[0]),F(q[1])-F(q[0])]
    assert 0<w[2]<w[1]<w[0] and w==list(map(F,z['widths'])) and [w[1]/w[0],w[2]/w[0]]==list(map(F,z['relative_to_r321'])) and F(z['reduction_exact'])==1-w[2]/w[0]
assert all(v is None for v in d['limits'].values())
print('R324 exact width reductions; conditional only')
