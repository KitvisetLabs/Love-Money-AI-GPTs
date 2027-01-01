import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';o=json.loads((p/'LM-HIST-REL-R323.json').read_text());x=json.loads((p/'LM-HIST-REL-R325.json').read_text());r=o['exact_box_extrema'];a=x['order'];assert sorted(a)==list(range(4))
for i,q in enumerate(x['adjacent_conservative_gaps']):
    j,k=a[i:i+2];lo=F(r[k][0])-F(r[j][1]);hi=F(r[k][1])-F(r[j][0]);assert q['lower']==j and q['upper']==k and [lo,hi]==[F(q['min']),F(q['max'])] and 0<lo<=hi
assert all(z is None for z in x['limits'].values())
print('R325 three robust conditional component rank gaps')
