from pathlib import Path
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R278.json').read_text())
t=p['table']; a=t['april']; j=t['july']; d=t['derived']
assert a['other']==[27101,'dash','dash','dash']
assert a['total'][1:]==a['bank'][1:]
for k in ('provincial','municipal','pension','regional','treasury_onloan'): assert a[k][1:]==[None]*3
for i in range(7):
    assert j['bank'][i]==j['commercial'][i]+j['sfi'][i]
    assert j['other'][i]==sum(j[k][i] for k in ('provincial','municipal','pension','regional','treasury_onloan'))
    assert j['foreign'][i] in ('dash',None) and j['total'][i]==j['bank'][i]+j['other'][i]
for n,i in [('december',3),('march',6)]:
    for k in ('total','bank','other'): assert d['september_'+n+'_'+k]==j[k][i]-j[k][0]
    assert d['september_'+n+'_total']==d['september_'+n+'_bank']+d['september_'+n+'_other']
assert d['invalid_mixed_delta']==a['total'][3]-a['total'][0]==-27903
for k in ('treasury','combined'): assert t['table4']['dec_'+k][1]-t['table4']['dec_'+k][0]==d['dec_'+k+'_revision']==1
assert t['table4']['feb_bank_table4']-t['table4']['feb_bank_table5']==d['feb_table4_minus_table5']==1
assert all(x is None for x in t['limits'].values())
print('R278 vintages, missingness, component and revision controls passed')
