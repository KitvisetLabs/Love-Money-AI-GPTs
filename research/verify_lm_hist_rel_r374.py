import json
from pathlib import Path
r=json.loads(Path('research/datasets/LM-HIST-REL-R374.json').read_text()); a,b,c=(r[k] for k in ('dec1975','mar1976','jun1976'))
for v in (a,b,c):
 assert sum(v[:4])==v[4] and v[5]-v[6]==v[7] and v[4]+v[7]==v[8]
assert [b[-1]-a[-1],c[-1]-b[-1]]==r['quarter_changes_tenth']
assert c[-1]-a[-1]==r['half_year_delta_tenth']==644 and c[4]-a[4]==1213 and c[7]-a[7]==-569
for year in ('1974','1975'):
 z=r['table2_rounded_bridge'][year]; assert z['overall']+z['combined_sdr_revaluation']==z['change']
z=r['table2_rounded_bridge']['estimate1976']; assert z['end_estimate']-z['start_rounded']-z['overall']==-1
assert r['actual_gold_mass'] is r['actual_cash'] is None
print('R374 source adjustment bridge, estimate not actual')
