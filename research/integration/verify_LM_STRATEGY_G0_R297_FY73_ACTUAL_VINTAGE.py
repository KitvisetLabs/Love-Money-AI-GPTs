import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R297_FY73_ACTUAL_VINTAGE.json').read_text());a,b=r['earlier'],r['later']
for v in (a,b):
 assert v[0]-v[1]==v[2] and v[2]-v[3]==v[4] and v[6]+v[7]==v[5] and v[5]+v[8]+v[9]==-v[4]
assert [y-x for x,y in zip(a,b)]==r['delta']
assert (b[5]-a[5])+(b[8]-a[8])+(b[9]-a[9])==r['finance_delta']==3068
assert r['revision_cause'] is r['actual_local_receipt'] is r['accepted_endpoint'] is None
print('R297 FY73 actual-labelled scope held')
