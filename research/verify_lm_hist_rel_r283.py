from pathlib import Path
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R283.json').read_text()); t=p['table']
for i in range(10):
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i]
 assert t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['scope_gap'][i]==t['loans'][i]-t['bank_debt'][i]
def ch(keys,i,j):return [t[k][i]-t[k][j] for k in keys]
d=('total','bank_debt','other'); s=('combined','bank','treasury')
assert ch(d,6,0)==t['debtH1']==[994,-40,1034]
assert ch(d,9,0)==t['debt9']==[2148,1618,530]
assert ch(d,9,6)==t['debtQ3']==[1154,1658,-504]
assert ch(s,6,0)==t['stockH1']==[43605,25768,17837]
assert ch(s,9,0)==t['stock9']==[69069,43054,26015]
assert ch(s,9,6)==[25464,17286,8178]
assert all(x is None for x in t['limits'].values())
print('R283 matched debt and stock scope, no cash claim')
