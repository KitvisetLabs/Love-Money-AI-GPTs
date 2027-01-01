from pathlib import Path
import json
p = json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R284.json').read_text()); t=p['table']
prev=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R283.json').read_text())['table']
for k in ('bank','gross','loans','treasury','combined','bank_debt','commercial','sfi','other','prov','mun','pension','regional','onloan','foreign','total'):
 assert len(t[k])==13 and t[k][:10]==prev[k]
for i in range(13):
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i]
 assert t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['scope_gap'][i]==t['loans'][i]-t['bank_debt'][i]
assert t['scope_gap'][-3:]==[-975,-1029,-1028]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def ch(keys,i,j):return [t[k][i]-t[k][j] for k in keys]
for k in ('q67','q66','y67','y66','nine67','nine66'):
 a=t[k]; assert sum(a[1:4])==a[0] and a[0]-a[4]==a[5]
assert sub(t['q67'],t['q66'])==t['qdelta']==[-10222,2708,2627,-15557,88,-10310]
assert sub(t['y67'],t['y66'])==t['ydelta']==[27342,14316,14305,-1279,43498,-16156]
assert sub(t['y67'],t['q67'])==t['nine67']==[599161,48369,272665,278127,530092,69069]
assert sub(t['y66'],t['q66'])==t['nine66']
assert sub(t['nine66'],t['prior_nine66'])==t['nine66_revision']==[-1550,281,-1831,0,-1550,0]
assert ch(('total','bank_debt','other'),12,0)==t['debt_y']==[3458,2902,556]
assert ch(('total','bank_debt','other'),12,9)==t['debt_q4']==[1310,1284,26]
assert ch(('combined','bank','treasury'),12,0)==t['stock_y']==[32503,32332,171]
assert ch(('combined','bank','treasury'),12,9)==t['stock_q4']==[-36566,-10722,-25844]
assert t['stock_q4'][0]+prev['stock9'][0]==t['stock_y'][0]
assert t['narrative_q4_revenue_direction'].startswith('higher') and t['qdelta'][0]<0
assert all(x is None for x in t['limits'].values())
print('R284 13 matched stocks, year and quarter proxy, source narrative conflict retained')
