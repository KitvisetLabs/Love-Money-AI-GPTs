import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R300_FY75_TRIPLE_STATUS.json').read_text());a,b,c=(r[k] for k in ('v1976','v1978','v1983'));vs=[a,b,c]
assert [v[0]-v[1]-v[3] for v in vs]==r['derived_deficit']
assert [v[4]-(v[0]-v[1]-v[3]) for v in vs]==r['printed_minus_direct']
assert [v[5]+v[8]+v[9] for v in vs]==r['financing']
assert [y-x for x,y in zip(a,b)]==r['delta_78_76'] and r['financing'][1]-r['financing'][0]==892
assert r['actual_local_receipt'] is r['revision_cause'] is None and c[7] is None
print('R300 preliminary vs actual and printed gap preserved')
