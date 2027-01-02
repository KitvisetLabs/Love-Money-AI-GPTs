import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R298_FY73_TRIPLE_VINTAGE.json').read_text());a,b,c=(r[k] for k in ('v1976','v1978','v1983'))
for v in (a,b,c):
 assert v[0]-v[1]==v[2] and v[2]-v[3]==v[4] and v[6]+v[7]==v[5] and v[5]+v[8]+v[9]==-v[4]
assert [y-x for x,y in zip(a,b)]==r['delta_78_minus_76'] and [y-x for x,y in zip(a,c)]==r['delta_83_minus_76']
assert a[6:8]==b[6:8][::-1] and a[7]==c[7]
assert r['actual_local_receipt'] is r['revision_cause'] is r['accepted_endpoint'] is None
print('R298 FY73 triple vintage exact classification held')
