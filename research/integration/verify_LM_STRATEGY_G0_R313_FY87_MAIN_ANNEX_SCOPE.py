import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R313_FY87_MAIN_ANNEX_SCOPE.json').read_text());a,b,c=x['row1986'],x['main1987'],x['annex1987'];assert b[0]-b[1]-b[2]==0 and c[0]-c[1]-c[2]==100
for r in (a,b,c):assert r[0]-r[3]-r[4]==r[5]
assert [v-u for u,v in zip(a,b)]==x['delta_main'] and [v-u for u,v in zip(a,c)]==x['delta_annex']
assert x['actual_service'] is x['actual_local_revenue'] is x['actual_buyer'] is None
print('R313 FY87 residual and scope verified')
