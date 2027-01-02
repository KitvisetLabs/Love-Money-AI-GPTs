import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R377.json').read_text());a,b=r['dec1977'],r['dec1978']
assert sum(a[:4])==a[4] and sum(v for v in b[:4] if v is not None)==b[4] and b[2] is None
for v in (a,b):assert v[5]-v[6]==v[7] and v[4]+v[7]==v[8]
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta']
assert r['delta'][-1]-r['nesdb_flow_increase_tenth_usd']==-821 and r['gold_mass'] is r['actual_cash'] is r['common_scope'] is None
print('R377 1978 valuation and flow scope held')
