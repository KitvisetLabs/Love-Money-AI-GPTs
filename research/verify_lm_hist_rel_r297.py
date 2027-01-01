import json
from pathlib import Path
from fractions import Fraction
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R297.json').read_text());r=x['rows'];d=x['derived']
assert x['years']==list(range(2563,2569)) and len(x['scope'])==5
assert [sum(y[i] for y in r[:3])-r[3][i] for i in range(6)]==d['component_minus_total']==[0,0,1,0,0,1]
assert all(abs(v)<=2 for v in d['component_minus_total'])
change=[a[5]-a[4] for a in r];assert change==d['change_67_68']==[135483,479152,4619892,5234526]
for j,i in enumerate([4,5]):
 assert [round(float(Fraction(100*a[i],r[3][i])),6) for a in r[:3]]==d['share_percent_67_68'][j]
assert [round(float(Fraction(100*n,change[3])),6) for n in change[:3]]==d['change_contribution_percent']
assert [round(float(Fraction(100*x['own_land_building_tax'][i],r[0][i])),6) for i in (4,5)]==d['own_land_building_tax_share_67_68']
assert all(a is None for a in x['limits'].values());print('R297 DLA printed scope, composition and conditional rounding verified')
