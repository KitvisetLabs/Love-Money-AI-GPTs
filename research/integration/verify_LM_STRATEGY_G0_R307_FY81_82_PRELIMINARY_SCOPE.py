import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R307_FY81_82_PRELIMINARY_SCOPE.json').read_text());a,b=x['fy81'],x['fy82'];d=x['delta']
assert x['status']==['actual','preliminary'] and not x['actual_vs_actual']
assert d==[None if v is None else v-u for u,v in zip(a,b)]
for r in (a,b):
 assert r[0]-r[1]==r[2] and r[2]-r[3]==r[4] and r[5]+r[8]+r[9]==-r[4]
assert d[5]+d[8]+d[9]==-d[4]==111
assert x['actual_buyer'] is x['actual_local_revenue'] is x['actual_service'] is None
print('R307 actual/preliminary status and accounting pass')
