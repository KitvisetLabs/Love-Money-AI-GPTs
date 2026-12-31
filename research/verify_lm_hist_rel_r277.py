import json,pathlib
from decimal import Decimal as D
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R277.json').read_text(),parse_float=D);t=p['table'];a,b=t['q1_2564'],t['q1_2565'];d=t['derived']
assert all(r[0]==sum(r[1:4]) and r[0]-r[4]==r[5] for r in [a,b]) and [x-y for x,y in zip(b,a)]==d['delta']
N,T,B,L=t['net_bank'],t['treasury'],t['deposit'],t['loans'];assert all(N[i]==B[i]-L[i] and N[i]+T[i]==t['combined'][i] for i in range(4))
assert N[-1]-N[0]==sum(t['bank_month'][1:])==12499 and T[-1]-T[0]==sum(t['treasury_month'][1:])==19200 and d['combined']==31699
assert B[-1]-B[0]==11697 and L[-1]-L[0]==-802 and round(D(19200)/D(31699)*100,6)==D('60.569734')
assert sum(t['category_offset'])==-8862 and b[4]-a[4]-sum(t['category_offset'])==-665
assert sum(t['own_revenue_components_2565'])==b[1] and sum(t['grant_components_2565'])==b[3] and all(x is None for x in t['limits'].values())
print('R277 preliminary Q1 fiscal proxy, stock components and scope checked')
