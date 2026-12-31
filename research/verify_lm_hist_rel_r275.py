import json,pathlib
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R275.json').read_text());t=p['table'];r=t['rows']; keys=['provincial','municipal','pension','regional','foreign']
assert [i for i in range(10) if all(r[k][i] is not None for k in keys)]==t['complete_indices']==[0,3,6]
assert sum(r[k][i] is None for k in keys for i in range(10))==t['missing_cells']==21 and r['foreign'][-1]==0
assert all(r['bank'][i]==r['commercial'][i]+r['sfi'][i] and r['other'][i]==sum(r[k][i] for k in keys if r[k][i] is not None) and r['printed_total'][i]==r['bank'][i]+r['other'][i] for i in range(10))
assert [r['bank'][i]+r['regional'][i]+r['foreign'][i] for i in range(10)]==t['common_lender_stock']
assert r['printed_total'][6]-r['printed_total'][0]==-872 and t['common_lender_stock'][-1]-t['common_lender_stock'][0]==-1564 and r['printed_total'][-1]-r['printed_total'][0]==-16112
assert all(x is None for x in t['limits'].values()) and len(p['lane_status'])==8
print('R275 monthly local debt missing-source and common-coverage controls verified')
