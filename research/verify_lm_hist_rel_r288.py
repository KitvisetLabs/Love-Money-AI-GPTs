import json
from pathlib import Path
p=Path(__file__).parent/'datasets';d=json.loads((p/'LM-HIST-REL-R288.json').read_text());t=d['table'];u=json.loads((p/'LM-HIST-REL-R287.json').read_text())['table'];v=json.loads((p/'LM-HIST-REL-R286.json').read_text())['table']
for i in range(4):
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i] and t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['loan_gap'][i]==t['loans'][i]-t['bank_debt'][i]
assert t['loan_gap']==[-1407,-1549,-1550,-2122]
for k in ('bank_debt','commercial','sfi','other','prov','mun','pension','regional','onloan','foreign','total'): assert t[k][0]==u[k][-1]
assert [t[k][0]-u[k][-1] for k in ('combined','bank','gross','loans','treasury')]==t['base_rev']==[3,3,2,-1,0]
for k in ('q69','q68'):
 a=t[k]; assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
def sub(a,b):return [x-y for x,y in zip(a,b)]
assert sub(t['q69'],t['q68'])==t['q69_yoy']==[-54411,455,-22762,-32104,-67014,12603]
assert sub(t['q68'],v['q1_68'])==t['q68_revision_from_R286']==[529,-198,0,727,402,127]
assert u['combined'][3]-u['combined'][0]==t['q68_stock_r287']==8196
assert t['q68'][5]-t['q68_stock_r287']==t['q68_reported_residual']==-1
assert [t[k][-1]-t[k][0] for k in ('combined','bank','treasury')]==t['stock_q1']==[5547,-14057,19604]
assert t['q69'][5]-t['stock_q1'][0]==t['stock_proxy_gap']==15251
assert [t[k][-1]-t[k][0] for k in ('total','bank_debt','other')]==t['debt_q1']==[1738,1850,-112]
assert not d['source_scope']['matched_panel'] and all(x is None for x in t['limits'].values());print('R288 source-specific proxy gap retained; no cash inference')
