import json
from pathlib import Path
p=Path(__file__).parent/'datasets';d=json.loads((p/'LM-HIST-REL-R285.json').read_text());t=d['table'];u=json.loads((p/'LM-HIST-REL-R284.json').read_text())['table']
keys=('bank','gross','loans','treasury','combined','bank_debt','commercial','sfi','other','prov','mun','pension','regional','onloan','foreign','total')
assert all(t[k][0]==u[k][-1] for k in keys)
for i in range(4):
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i] and t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['loan_gap'][i]==t['loans'][i]-t['bank_debt'][i]
assert t['loan_gap']==[-1028,168,-759,-2111]
for k in t['prior_year_other_keys']: assert t[k][1:]==u[k][1:4]
assert len(t['prior_year_other_keys'])==7
for k in ('q68','q67_initial','q67_revised'):
 a=t[k]; assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
def sub(a,b):return [x-y for x,y in zip(a,b)]
assert sub(t['q68'],t['q67_revised'])==t['q68_yoy']==[-15673,-1968,-3471,-10234,18473,-34146]
assert sub(t['q67_revised'],t['q67_initial'])==t['q67_revision']==[10585,-586,262,10909,10585,0]
assert [t[k][-1]-t[k][0] for k in ('combined','bank','treasury')]==t['stock_q1']==[8068,-11536,19604]
assert [t[k][-1]-t[k][0] for k in ('total','bank_debt','other')]==t['debt_q1']==[877,435,442]
assert all(x is None for x in t['limits'].values()); print('R285 4 matched stock rows, 21 repeated other-debt cells, revision gate and no causal claim')
