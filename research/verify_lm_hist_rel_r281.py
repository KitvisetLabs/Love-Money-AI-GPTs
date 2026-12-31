from pathlib import Path
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R281.json').read_text()); t=p['table']
sub=lambda a,b:[x-y for x,y in zip(a,b)]
for k in ('early_q4_old','early_q4_new','early_year_old','early_year_new','later_q4_65','later_q4_66','later_year_65','later_year_66'):
    a=t[k];assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5],k
assert sub(t['later_year_65'],t['early_year_new'])==t['year_rev']==[13149,2,1,13146,13147,2]
assert sub(t['later_q4_65'],t['early_q4_new'])==t['q4_rev']==[1511,0,0,1511,1510,1]
assert sub(t['early_year_new'],t['early_q4_new'])==t['nine_inferred_early']
assert sub(t['later_year_65'],t['later_q4_65'])==t['nine_inferred_later']
assert sub(t['nine_inferred_early'],t['prior_r280_early'])==t['nine_early_vs_r280']==[459,-1,459,1,460,-1]
assert sub(t['nine_inferred_later'],t['prior_r280_later'])==t['nine_later_vs_r280']==[0]*6
for i in range(13): assert t['gross'][i]-t['loans'][i]==t['bank'][i] and t['bank'][i]+t['treasury'][i]==t['combined'][i]
assert t['bank_year']==t['bank'][-1]-t['bank'][0]==52877 and t['treasury_year']==t['treasury'][-1]-t['treasury'][0]==25751
assert t['bank_q4']==t['bank'][-1]-t['bank'][9]==6173 and t['treasury_q4']==t['treasury'][-1]-t['treasury'][9]==-5552
assert t['bank_year']+t['treasury_year']==t['early_year_new'][5] and t['bank_q4']+t['treasury_q4']==t['early_q4_new'][5]
assert t['category_year_residual']==16208-sum(t['category_year'])==2091
assert t['category_q4_residual']==-9127-sum(t['q4_category'])==-1490
assert t['debt']['early_september_65']-t['debt']['early_september_64']==-666 and t['debt']['bank_65']+t['debt']['other_65']==t['debt']['early_september_65']
assert all(x is None for x in t['limits'].values())
print('R281 annual and Q4 distinct vintages, stock proxy and prior-year OCR control verified')
