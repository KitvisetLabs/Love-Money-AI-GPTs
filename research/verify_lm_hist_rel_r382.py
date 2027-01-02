import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R382.json').read_text());a,b=r['dec1982'],r['row1983']
for v in (a,b):assert sum(x for x in v[:4] if x is not None)==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8] and v[2] is None
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta']
assert r['flow1983'] is r['flow_comparable'] is r['actual_gold_mass'] is r['actual_cash'] is None
print('R382 printed 1983 stock scope without annual endpoint')
