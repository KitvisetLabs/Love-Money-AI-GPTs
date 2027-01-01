import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R309.json').read_text());e=json.loads((p/'LM-HIST-REL-R313.json').read_text());x=json.loads((p/'LM-HIST-REL-R314.json').read_text());m=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'][0]['displayed'];T=m[3];O=o['rows'][0]['displayed'][3];n=o['rows'][0]['n'];w=[F(2*T-1,2*T-1+2*O+n),F(2*T+1,2*T+1+2*O-n)]
for i,z in enumerate(x['outer']):
    mm=[F(2*m[i]-1,2*T+1),F(2*m[i]+1,2*T-1)];v=o['rows'][0]['range'][i];d=[mm[0]-F(v['max']),mm[1]-F(v['min'])]
    assert list(map(F,z['municipal_share']))==mm and list(map(F,z['municipality_weight']))==w
    bounds=[min(a*b for a in w for b in d),max(a*b for a in w for b in d)];assert list(map(F,z['weighted_shift_outer']))==bounds
    q=e['mean_delta'][i];diff=[bounds[0]-F(q['max']),bounds[1]-F(q['min'])]
    assert list(map(F,z['difference_outer']))==diff and all(abs(100*float(v)-q)<1e-9 for v,q in zip(diff,z['difference_pp']))
assert all(v is None for v in x['limits'].values())
print('R314 conservative paired difference outer bounds only')
