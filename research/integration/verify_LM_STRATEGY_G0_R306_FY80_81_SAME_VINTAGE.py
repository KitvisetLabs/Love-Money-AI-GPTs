import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R306_FY80_81_SAME_VINTAGE.json').read_text()); a,b=x['fy80'],x['fy81']; d=x['delta']
assert d==[None if v is None else v-u for u,v in zip(a,b)]
for r in (a,b):
 assert r[0]-r[1]==r[2] and r[2]-r[3]==r[4]
 assert r[5]+r[8]+r[9]==-r[4]
assert d[5]+d[8]+d[9]==-d[4]==x['financing_change']==-11670
assert x['actual_local_revenue'] is None and x['causal_claim'] is False
print('R306 same-vintage fiscal identity verified')
