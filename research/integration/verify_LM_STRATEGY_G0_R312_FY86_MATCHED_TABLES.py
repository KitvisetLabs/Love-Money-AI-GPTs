import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R312_FY86_MATCHED_TABLES.json').read_text());a,b=x['row1985'],x['row1986']
assert [v-u for u,v in zip(a,b)]==x['delta']
for r in (a,b):assert r[1]+r[2]==r[0] and r[0]-r[3]-r[4]==r[5]
assert x['main_annex_same_local_row'] and x['actual_local_revenue'] is x['actual_service'] is x['actual_buyer'] is None
print('R312 matched fiscal identities verified')
