import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R298.json').read_text());r=x['rows'];t=x['printed_total'];d=x['derived'];assert len(r)==5 and len(t)==6
assert [sum(a[i] for a in r)-t[i] for i in range(6)]==d['component_minus_total']==[0,0,1,0,0,1]
ch=[a[5]-a[4] for a in r];assert ch==d['change_67_68']==[674537,4030569,259477,36306,233638]
for j,i in enumerate([4,5]):assert [round(float(F(100*a[i],t[i])),6) for a in r]==d['share_percent_67_68'][j]
assert [round(float(F(100*n,t[5]-t[4])),6) for n in ch]==d['change_contribution_percent']
assert d['share_percent_67_68'][1][2]<d['share_percent_67_68'][0][2] and ch[2]>0
assert all(v is None for v in x['limits'].values());print('R298 DLA organization composition, not source x institution cross-tab')
