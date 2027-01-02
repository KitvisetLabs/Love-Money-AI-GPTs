import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R311_FY85_MATCHED_TABLES.json').read_text());a,b=x['row1984_annex'],x['row1985_annex'];assert b==x['row1985_main'] and b[0]-b[1]-b[2]==0 and b[0]-b[3]-b[4]==b[5]
assert a[0]-a[1]-a[2]==100 and [v-u for u,v in zip(a,b)]==x['delta']
assert x['main_1984_discrepancy_held'] and x['actual_local_revenue'] is x['actual_service'] is x['actual_buyer'] is None
print('R311 matched FY85 table row and residual history verified')
