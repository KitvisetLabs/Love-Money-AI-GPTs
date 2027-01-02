import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R314_FY88_MATCHED_TABLES.json').read_text());a,b=x['row1987_annex'],x['row1988'];assert b==x['row1988_main'] and b[0]-b[1]-b[2]==0 and b[0]-b[3]-b[4]==300
assert a[0]-a[1]-a[2]==100 and [v-u for u,v in zip(a,b)]==x['delta']
assert x['actual_service'] is x['actual_buyer'] is x['actual_local_revenue'] is None
print('R314 FY88 row concordance and prior residual verified')
