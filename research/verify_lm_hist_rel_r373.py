import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R373.json').read_text())
a,b=r['y1974'],r['y1975']
for x in (a,b):
 assert sum(x[:4])==x[4] and x[5]-x[6]==x[7] and x[4]+x[7]==x[8]
assert [y-x for x,y in zip(a,b)]==r['delta']
assert -r['bop_1975_million_THB']*10//20==r['bop_decline_tenth_usd']
assert r['delta'][-1]-r['bop_decline_tenth_usd']==r['stock_flow_residual_tenth_usd']==-525
assert r['gold_mass'] is r['actual_cash'] is r['residual_cause'] is None
print('R373 reserve stock-flow scope passed')
