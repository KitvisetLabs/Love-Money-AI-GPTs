import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R376.json').read_text());a,b=r['dec1976'],r['dec1977']
for v in (a,b):
 assert sum(v[:4])==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8]
assert [y-x for x,y in zip(a,b)]==r['delta']
n=r['nesdb_usd_tenths']; assert n['current']+sum(n['capital_components'])==n['flow_increase']==87 and r['delta'][-1]-87==-2737
z=r['bot_thb_tenths'];assert z['current']+z['capital']+z['errors']==-z['reserve_increase_sign_negative']==-75379
assert r['same_scope'] is r['currency_conversion'] is r['actual_cash'] is None
print('1977 separate stock and flow scopes passed')
