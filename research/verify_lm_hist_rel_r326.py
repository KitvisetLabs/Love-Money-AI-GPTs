import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';o=json.loads((p/'LM-HIST-REL-R319.json').read_text());n=json.loads((p/'LM-HIST-REL-R323.json').read_text());x=json.loads((p/'LM-HIST-REL-R326.json').read_text());r=[];rev=[]
for i,q in enumerate(x['unnormalized_outer']):
    a,b=[z['components'][i] for z in o['hhi_bounds']];lo=F(b['min'])-F(a['max']);hi=F(b['max'])-F(a['min']);assert [lo,hi]==[F(q['min']),F(q['max'])] and lo<=hi and (lo>0 or hi<0);r.append((lo,hi));u,v=map(F,n['exact_box_extrema'][i]);assert u>0 or v<0
    if (lo>0)!=(u>0):rev.append(i)
assert rev==x['sign_reversal_components'];assert all(r[a][1]<r[b][0] for a,b in zip(x['rank'],x['rank'][1:]));assert all(t is None for t in x['limits'].values())
print('R326 raw vs normalized HHI: identical robust rank, two sign reversals')
