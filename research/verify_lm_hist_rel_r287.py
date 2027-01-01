import json
from pathlib import Path
p=Path(__file__).parent/'datasets';d=json.loads((p/'LM-HIST-REL-R287.json').read_text());t=d['table'];u=json.loads((p/'LM-HIST-REL-R286.json').read_text())['table'];r284=json.loads((p/'LM-HIST-REL-R284.json').read_text())['table']
for i in range(13):
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i] and t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['scope_gap'][i]==t['loans'][i]-t['bank_debt'][i]
for k in ('bank_debt','commercial','sfi','other','prov','mun','pension','regional','onloan','foreign','total'): assert t[k][:7]==u[k]
for k in ('gross','treasury'): assert t[k][:7]==u[k]
def sub(a,b):return [x-y for x,y in zip(a,b)]
assert sub(t['bank'][:7],u['bank'])==t['bank_rev']==[0,107,116,128,168,182,179]
assert sub(t['loans'][:7],u['loans'])==t['loan_rev']==[0,-107,-116,-128,-168,-182,-179]
assert sub(t['combined'][:7],u['combined'])==t['combined_rev']==t['bank_rev']
for k in ('q68','q67','y68','y67','nine68','nine67'):
 a=t[k]; assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
assert sub(t['q68'],t['q67'])==t['q68_yoy']==[8810,676,374,7760,16292,-7482]
assert t['q68_printed_component_delta']==[374,1326,7760] and sum(t['q68_printed_component_delta'])!=t['q68_printed_total_delta']
assert sub(t['y68'],t['y67'])==t['y68_yoy']==[69603,-4841,7343,67101,114709,-45106]
assert sub(t['y67'],r284['y67'])==sub(t['q67'],r284['q67'])==t['fy67_revision']==[253,0,253,0,253,0]
assert sub(t['y67'],t['q67'])==t['nine67']==r284['nine67'] and sub(t['y68'],t['q68'])==t['nine68']
def ch(keys,i,j):return [t[k][i]-t[k][j] for k in keys]
for flag,i,j in ('annual',12,0),('q3',9,6),('q4',12,9),('nine',9,0): assert ch(('combined','bank','treasury'),i,j)==t['stock_'+flag]
for flag,i,j in ('annual',12,0),('q3',9,6),('q4',12,9): assert ch(('total','bank_debt','other'),i,j)==t['debt_'+flag]
assert t['stock_annual'][0]==t['y68'][5] and t['stock_nine'][0]==t['nine68'][5]
assert d['republished_scope']['same_q2_h1_cells']+d['republished_scope']['same_stock_debt_cells']==136
assert all(x is None for x in t['limits'].values());print('R287 fiscal local scope, 13 stock rows, Q4 delta conflict and publication repetition, no cash inference')
