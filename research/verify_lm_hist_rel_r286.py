import json
from pathlib import Path
p=Path(__file__).parent/'datasets';d=json.loads((p/'LM-HIST-REL-R286.json').read_text());t=d['table'];u=json.loads((p/'LM-HIST-REL-R285.json').read_text())['table']
for k in ('bank','gross','loans','treasury','combined'): assert t[k][:4]==u[k]
for i in range(7):
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i] and t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['loan_gap'][i]==t['loans'][i]-t['bank_debt'][i]
def sub(a,b):return [x-y for x,y in zip(a,b)]
assert sub(t['other'][:4],u['other'])==t['other_rev']==[0,-133,-269,-235]
assert sub(t['bank_debt'][:4],u['bank_debt'])==t['bank_debt_rev']==[0,0,0,-1105]
assert sub(t['total'][:4],u['total'])==t['total_rev']==[0,-133,-269,-1340]
for k in ('q68','q67','h68','h67','q1_68','q1_67'):
 a=t[k]; assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
assert sub(t['h68'],t['q68'])==t['q1_68'] and sub(t['q1_68'],u['q68'])==t['q1_68_revision']==[36442,119,1592,34731,36442,0]
assert sub(t['h67'],t['q67'])==t['q1_67']==u['q67_revised']
assert sub(t['q68'],t['q67'])==t['q68_yoy'] and sub(t['h68'],t['h67'])==t['h68_yoy']
def ch(keys,i,j):return [t[k][i]-t[k][j] for k in keys]
assert ch(('combined','bank','treasury'),6,0)==t['stock_h1']==[28891,15065,13826]
assert ch(('combined','bank','treasury'),6,3)==t['stock_q2']==[20823,26601,-5778]
assert ch(('total','bank_debt','other'),6,0)==t['debt_h1']==[-1295,-1534,239]
assert ch(('total','bank_debt','other'),6,3)==t['debt_q2']==[-832,-864,32]
assert t['total'][6]-u['total'][3]==t['mixed_q2']==-2172 and t['mixed_q2']!=t['debt_q2'][0]
assert all(a is None for a in t['limits'].values());print('R286 exact same-vintage fiscal stock scope and debt revision; no cash inference')
