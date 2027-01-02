import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R301_FY76_TRIPLE_VINTAGE.json').read_text());a,b,c=(r[k] for k in ('v1976','v1978','v1983'));vs=[a,b,c]
assert [v[0]-v[1]-v[3] for v in vs]==r['deficits'] and [v[5]+v[8]+v[9] for v in vs]==r['financing']
assert [y-x for x,y in zip(a,b)]==r['delta_78_76'] and r['financing'][2]-r['financing'][1]==9258
assert r['actual_local_receipt'] is r['revision_cause'] is None and c[7] is None
print('R301 estimate preliminary actual source scope preserved')
