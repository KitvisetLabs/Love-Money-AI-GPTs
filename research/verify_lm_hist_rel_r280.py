from pathlib import Path
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R280.json').read_text()); t=p['table']
sub=lambda a,b:[x-y for x,y in zip(a,b)]
for k in ('early_q3_old','early_q3_new','early_9m_new','later_q3_65','later_q3_66','later_9m_65','later_9m_66'):
    a=t[k];assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5],k
assert sub(t['later_q3_65'],t['early_q3_new'])==t['q3_rev']==[2747,0,460,2287,2746,1]
assert sub(t['later_9m_65'],t['early_9m_new'])==t['nine_rev']==[12097,1,460,11636,12097,0]
assert sub(t['early_9m_new'],t['early_q3_new'])==t['inferred_h1_early']
assert sub(t['later_9m_65'],t['later_q3_65'])==t['inferred_h1_later']
assert sub(t['inferred_h1_later'],t['inferred_h1_early'])==t['h1_rev']==[9350,1,0,9349,9351,-1]
assert sub(t['inferred_h1_early'],t['h1_R279'])==t['h1_vs_R279']==[3996,1,3996,-1,3996,0]
a=t['early_9m_old'];assert a[0]-sum(a[1:4])==t['early_old_component_residual']==1 and a[0]-a[4]-a[5]==t['early_old_balance_residual']==1
assert t['chart_old_expense']-a[4]==t['prose_revenue_delta']-t['table_revenue_delta']==1
assert t['early_9m_new'][0]-a[0]==t['table_revenue_delta']
assert t['category_residual']==24875-sum(t['early_9m_category'])==-53
for i in range(10): assert t['gross'][i]-t['loans_table4'][i]==t['bank'][i] and t['bank'][i]+t['treasury'][i]==t['combined'][i]
assert t['bank9']==t['bank'][-1]-t['bank'][0]==46705 and t['treasury9']==t['treasury'][-1]-t['treasury'][0]==31303
assert t['bank9']+t['treasury9']==t['early_9m_new'][5]==78008
assert t['bankQ3']==t['bank'][-1]-t['bank'][6]==9984 and t['treasuryQ3']==t['treasury'][-1]-t['treasury'][6]==5747
assert t['bankQ3']+t['treasuryQ3']==t['early_q3_new'][5]==15731
assert t['loan_table5_june']-t['loans_table4'][-1]==1
assert all(x is None for x in t['limits'].values())
print('R280 matched historical vintages, period revisions and printed residuals verified')
