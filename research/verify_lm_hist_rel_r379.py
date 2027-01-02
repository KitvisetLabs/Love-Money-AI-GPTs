import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R379.json').read_text());a,b=r['dec1979'],r['dec1980']
for v in (a,b):
 assert sum(x for x in v[:4] if x is not None)==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8] and v[2] is None
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta']
assert r['delta'][-1]+r['nesdb_reserve_change_sign_negative_increase_tenth_usd']==7325 and r['gold_mass'] is r['actual_cash'] is r['common_scope'] is None
print('R379 1980 valuation and accounting source scopes passed')
