import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G0_R305_FY79_80_SAME_VINTAGE.json').read_text());a,b=r['fy79'],r['fy80']
for v in (a,b):assert v[0]-v[1]==v[2] and v[2]-v[3]==v[4] and v[5]+v[8]+v[9]==-v[4] and v[7] is None
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta']
assert b[5]-a[5]+b[8]-a[8]+b[9]-a[9]==r['finance_delta']==5863 and r['actual_local_receipt'] is None
print('R305 same-vintage fiscal aggregate passed')
