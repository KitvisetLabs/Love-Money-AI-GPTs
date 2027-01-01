import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R307.json').read_text());a=json.loads((p/'LM-HIST-REL-R302.json').read_text())
for v,r in zip(x['rows'],a['rows']):
 assert v['id']==r['id'] and v['displayed']==r['r'] and v['residual']==sum(r['r'][:3])-r['r'][3]
 e=[F(i,4) for i in v['component_error_quarter_unit']];t=F(v['total_error_quarter_unit'],4)
 assert all(abs(i)<F(1,2) for i in e+[t]) and v['residual']+sum(e)-t==0 and v['possible_under_assumed_rounding'] is True
assert [v['residual'] for v in x['rows']]==[0,1,0,0,0,0] and all(v is None for v in x['limits'].values());print('R307 hypothetical rounding witness only')
