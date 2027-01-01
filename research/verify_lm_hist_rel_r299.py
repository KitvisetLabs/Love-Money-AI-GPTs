import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R299.json').read_text());d=x['data']
for k,y in d.items():
 if not isinstance(y,dict):continue
 r=y['rows'];ch=[a[5]-a[4] for a in r];assert ch==y['change']
 assert [sum(a[i] for a in r[:3])-r[3][i] for i in range(6)]==y['residual'] and all(abs(v)<=2 for v in y['residual'])
 for j,i in enumerate([4,5]):assert [round(float(F(100*a[i],r[3][i])),6) for a in r[:3]]==y['source_share_67_68'][j]
 assert round(float(F(100*ch[2],ch[3])),6)==y['subsidy_change_share']
assert d['municipality']['change']==[428383,1027756,2574430,4030569] and d['subdistrict']['change']==[-142981,-773739,1176196,259477]
assert d['municipality']['change'][0]-x['printed_change_municipality_own']==1
n=x['national_subsidy_change_from_r297'];c=d['municipality']['change'][2]+d['subdistrict']['change'][2];assert c==d['combined_subsidy_change']==3750626
assert round(float(F(100*c,n)),6)==d['combined_subsidy_change_share'] and round(float(F(100*d['municipality']['change'][2],n)),6)==d['municipality_subsidy_share_national_change']
assert all(a is None for a in x['limits'].values());print('R299 matched source cross-tab and negative contribution controls')
