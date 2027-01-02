import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R308_FY82_83_ESTIMATE_SCOPE.json').read_text());a,b=x['fy82'],x['fy83'];d=x['delta']
assert x['status']==['preliminary','estimate'] and not x['actual_vs_actual']
assert d==[None if v is None else v-u for u,v in zip(a,b)]
for r in (a,b):
 assert r[0]-r[1]==r[2] and r[2]-r[3]==r[4] and r[5]+r[8]+r[9]==-r[4]
assert d[5]+d[8]+d[9]==-d[4]==-79
assert x['actual_buyer'] is x['actual_local_revenue'] is x['actual_service'] is None
print('R308 preliminary/estimate arithmetic and statuses pass')
