import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R310_FY84_MAIN_ANNEX_SCOPE.json').read_text());a,b=x['main1984'],x['annex1984']
assert a[5]-(a[0]-a[3]-a[4])==1000 and b[5]-(b[0]-b[3]-b[4])==0
assert b[0]-b[1]-b[2]==100 and a[0]-a[1]-a[2]==0
assert b[0]-a[0]==1000 and b[2]-a[2]==900 and a[3:]==b[3:]
assert not x['matched_definition'] and x['actual_local_revenue'] is x['actual_service'] is x['actual_buyer'] is None
print('R310 FY84 competing tables and residuals retained')
