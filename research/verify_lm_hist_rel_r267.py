import json,pathlib,math
p=pathlib.Path(__file__).parent
d=json.loads((p/'datasets/LM-HIST-REL-R267.json').read_text());t=d['table'];s=d['statute'];r=t['rows'];x=t['derived']
assert s['floor_pct']==25 and s['goal_pct']==35 and s['goal_deadline'] is None and s['grant_baseline_be']==2549 and s['actual_compliance'] is None
assert [v[1]-sum(v[2:6]) for v in r]==[0]*4
assert [round(v[1]-.25*v[6]) for v in r]==[2424,2990,13222,3495]
assert [round(.35*v[6]-v[1]) for v in r]==[139576,146510,147242,131505]
assert [v[5]-126013 for v in r]==[13361,21827,37044,13882]
for a,b in zip(r,x): assert math.isclose(100*a[1]/a[6],b['net_ratio']) and round(b['net_ratio'],2)==a[7]
f=t['fpo2552_forecast_2553']; assert math.isclose(f['total']-f['own']-f['shared']-f['grant'],45400) and r[-1][1]-f['total']==r[-1][5]-f['grant']==3195
assert all(v is None for v in t['limits'].values())
a=json.loads((p.parent/'datasets/chatgpt-context-summary/coverage-audit-r190.json').read_text());assert a['releases']==25 and a['combined_records']==74 and a['new_records']==0 and not a['complete_account_export']
print('R267 visual amendment corrections, historical target bounds and forecast component residual; no actual receipts or compliance')
