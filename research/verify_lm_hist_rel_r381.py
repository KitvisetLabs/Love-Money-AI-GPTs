import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R381.json').read_text());a,b=r['dec1981'],r['dec1982']
for v in (a,b):assert sum(x for x in v[:4] if x is not None)==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8] and v[2] is None
assert [None if y is None else y-x for x,y in zip(a,b)]==r['delta'] and r['delta'][-1]+r['nesdb_reserve_line_tenth_usd']==3460
assert r['actual_cash'] is r['gold_mass'] is r['common_scope'] is None
print('R381 1982 reserve source scope passed')
