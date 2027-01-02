import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R378.json').read_text());a,b=r['dec1978'],r['dec1979']
for v in (a,b):
 assert sum(z for z in v[:4] if z is not None)==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8] and v[2] is None
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta']
assert r['delta'][-1]-r['nesdb_flow_increase_tenth_usd']==3826 and r['gold_mass'] is r['actual_cash'] is r['common_scope'] is None
print('R378 1979 market valuation distinction held')
