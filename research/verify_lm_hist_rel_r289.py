import json
from pathlib import Path
p=Path(__file__).parent/'datasets';d=json.loads((p/'LM-HIST-REL-R289.json').read_text());t=d['table'];u=json.loads((p/'LM-HIST-REL-R288.json').read_text())['table'];v=json.loads((p/'LM-HIST-REL-R287.json').read_text())['table']
num=lambda a:sum(x for x in a if type(x) is int)
for i in range(4):
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i] and t['other'][i]==num([t[k][i] for k in ('prov','mun','subdistrict','pension','regional','onloan','foreign')])
 assert t['total'][i]==t['bank_debt'][i]+t['other'][i] and t['loan_gap'][i]==t['loans'][i]-t['bank_debt'][i]
assert t['subdistrict']==['dash','blank','blank','blank'] and t['pension']==[17,'dash','dash','dash']
for k in ('bank','gross','loans','treasury','combined','bank_debt','commercial','sfi','other','prov','mun','pension','regional','onloan','foreign','total'): assert t[k][0]==u[k][0]
assert d['source_scope']['issue3_republished_cells']==76 and not d['source_scope']['issue3_new_local_data']
assert sum(t['summary_issue3'][1:4])-t['summary_issue3'][0]==t['summary3_component_gap']==33874
for k in ('nine69','nine68'):
 a=t[k];assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
def sub(a,b):return [x-y for x,y in zip(a,b)]
assert sub(t['nine69'],t['nine68'])==t['nine_yoy']==[-55506,22618,-16501,-61623,-92665,37159]
assert sub(t['nine68'],v['nine68'])==t['prior_nine_revision']==[0,0,0,0,-12083,12083]
assert num(t['grants69'])==t['nine69'][3] and num(t['grants68'])==t['nine68'][3]
assert num(t['expenses69'])==t['nine69'][4] and num(t['expenses68'])==t['nine68'][4]
assert t['summary4_balance']-t['nine69'][5]==t['summary4_balance_gap']==-9
assert [t[k][-1]-t[k][0] for k in ('combined','bank','treasury')]==t['stock_nine']==[9870,4824,5046]
assert t['summary4_wrong_bank_increase']==t['stock_nine'][-1]!=t['stock_nine'][1]
assert t['nine69'][5]-t['stock_nine'][0]==t['proxy_gap']==70817
assert [t[k][-1]-t[k][0] for k in ('total','bank_debt','other')]==t['debt_nine']==[8441,6106,2335]
assert all(x is None for x in t['limits'].values());print('R289 local fiscal report scope and stock gap retained; raw dash/blank not imputed')
