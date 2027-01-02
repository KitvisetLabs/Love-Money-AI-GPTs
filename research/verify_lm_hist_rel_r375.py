import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R375.json').read_text());a,b=r['dec1975'],r['dec1976']
for v in (a,b):
 assert sum(v[:4])==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8]
assert [y-x for x,y in zip(a,b)]==r['delta']
assert r['june1976_total_tenth']-a[-1]==644 and b[-1]-r['june1976_total_tenth']==512 and b[-1]-a[-1]==1156
assert b[-1]-r['estimate_yearend_tenth']==744
assert r['actual_cash'] is r['actual_gold_mass'] is r['forecast_error_cause'] is None
print('R375 later reserve stock, estimate difference held')
