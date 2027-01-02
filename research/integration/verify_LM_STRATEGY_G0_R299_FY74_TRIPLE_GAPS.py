import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R299_FY74_TRIPLE_GAPS.json').read_text());v=[r[k] for k in ('v1976','v1978','v1983')]
assert [x[0]-x[1] for x in v]==r['derived_surplus'] and [x[2]-(x[0]-x[1]) for x in v]==r['printed_minus_derived_surplus']
assert [x[0]-x[1]-x[3] for x in v]==r['direct_deficit'] and [x[4]-(x[0]-x[1]-x[3]) for x in v]==r['printed_minus_direct_deficit']
assert [x[5]+x[8]+x[9] for x in v]==r['financing'] and v[2][7] is None
assert v[0][6:8]==v[1][6:8][::-1] and r['actual_local_receipt'] is r['revision_cause'] is None
print('R299 FY74 preserves printed two and six hundred million gaps')
