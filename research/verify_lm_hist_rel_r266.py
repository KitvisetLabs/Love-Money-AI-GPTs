import json,pathlib,math
p=pathlib.Path(__file__).parent
d=json.loads((p/'datasets/LM-HIST-REL-R266.json').read_text()); t=d['table']; r=t['rows']; x=t['derived']
assert [v[0] for v in r]==list(range(2543,2550)) and r[0][4] is None
assert [v[1]-v[2]-v[3]-(v[4] or 0)-v[5] for v in r]==[-1,0,0,0,1,0,0]
for a,b in zip(r,x):
 assert math.isclose(100*a[1]/a[6], b['net_ratio']) and math.isclose(100*a[2]/a[1],b['own_ratio'])
 assert round(b['net_ratio'],2)==a[7]
 if a[8]: assert math.isclose(100*(a[1]-a[8])/a[6], b['exclude_known_transfer_ratio'])
 else: assert b['exclude_known_transfer_ratio'] is None
assert math.isclose(x[1]['exclude_known_transfer_ratio'],16.49206419061475) and math.isclose(x[2]['exclude_known_transfer_ratio'],18.51403158833872)
assert math.isclose(x[6]['conditional_net_target_gap'],148887) and math.isclose(x[1]['conditional_net_target_gap'],-5238.2)
assert all(v is None for v in t['limits'].values()) and d['statute']['target_by_year']=={'2544':20,'2549':35}
a=json.loads((p.parent/'datasets/chatgpt-context-summary/coverage-audit-r189.json').read_text()); assert a['combined_records']==74 and a['releases']==25 and a['new_records']==0 and not a['complete_account_export']
print('R266 historical targets, denominator and transfer budget controls; no actual receipts, compliance or peace effect')
