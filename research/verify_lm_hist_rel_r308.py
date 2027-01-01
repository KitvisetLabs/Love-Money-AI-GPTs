import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R308.json').read_text());z=json.loads((p/'LM-HIST-REL-R307.json').read_text());a=x['aggregate'];r=z['rows']
assert len(r)==a['rows']==6
assert a['printed_sum']==[sum(i['displayed'][j] for i in r) for j in range(4)]
assert a['residual']==sum(i['residual'] for i in r)==1
for v in r:
 for t in [F(-1,2),F(0),F(1,2)]:
  e=(t-v['residual'])/3;assert abs(e)<=F(1,2) and v['residual']+3*e-t==0
assert a['compatible_total_error_interval']==[-3,3] and a['aggregate_component_sum_error_interval']==[-4,2]
assert a['aggregate_display_total_interval_hundredth_m']==[30618,30624] and all(v is None for v in x['limits'].values())
print('R308 conditional aggregate rounding bounds only')
