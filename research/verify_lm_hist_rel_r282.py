from pathlib import Path
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R282.json').read_text()); t=p['table']
for i in range(13):
 assert t['bank_debt'][i]==t['commercial'][i]+t['sfi'][i]
 assert t['other'][i]==sum(t[k][i] for k in ('prov','mun','pension','regional','onloan'))
 assert t['foreign'][i]=='dash' and t['total'][i]==t['bank_debt'][i]+t['other'][i]
 assert t['bank'][i]==t['gross'][i]-t['loans'][i] and t['combined'][i]==t['bank'][i]+t['treasury'][i]
 assert t['loan_scope_gap'][i]==t['loans'][i]-t['bank_debt'][i]
assert t['total_delta']==1196==344+852 and t['bank_delta']==344 and t['other_delta']==852
assert t['bank_stock_delta']==48699 and t['treasury_delta']==-40 and t['combined'][-1]-t['combined'][0]==48659
assert t['stock_revision']==-26047 and t['cross_vintage_combined_delta']==22612
assert t['q4_proxy']==-26257 and t['q4_reported']==-26256
assert all(x is None for x in t['limits'].values())
print('R282 debt source composition and stock vintage scope verified')
