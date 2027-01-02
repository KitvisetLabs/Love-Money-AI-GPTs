import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R296_FY75_ACTUAL_VINTAGE.json').read_text()); a,b=r['earlier_actual'],r['later_actual']
assert [y-x for x,y in zip(a,b)]==r['delta']
assert a[0]-a[1]==a[2] and b[0]-b[1]==b[2]
assert a[2]-a[3]==-1234 and a[4]-(a[2]-a[3])==-9
assert b[2]-b[3]==b[4]==-7795
assert sum(a[5:])==1234 and sum(b[5:])==7795
assert sum(b[5:])-sum(a[5:])==6561 and r['derived_deficit_delta']==-6561
assert r['revision_cause'] is r['actual_local_receipt'] is r['accepted_endpoint'] is None
print('R296 FY75 two actual vintages, scope held')
