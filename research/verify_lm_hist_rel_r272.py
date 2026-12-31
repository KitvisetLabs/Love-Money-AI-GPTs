import json,pathlib
from decimal import Decimal as D
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R272.json').read_text(),parse_float=D);t=p['table']
assert [a+b for a,b in zip(t['estimated_balance'],t['estimated_expense'])]==t['derived_revenue']
assert [sum(v) for v in t['reported_revenue_components_2554_2555']]==t['reported_revenue_totals']==t['derived_revenue'][2:]
s=t['prior_R270_FY2552'];assert [t['derived_revenue'][0]-s['revenue'],t['estimated_expense'][0]-s['estimated_expense'],t['estimated_balance'][0]-s['estimated_balance']]==t['same_year_vintage_revision']
assert [round((t['estimated_expense'][i]/t['estimated_expense'][i-1]-1)*100,1) for i in [2,3]]==[D('13.8'),D('21.3')]
assert all(x is None for x in t['limits'].values()) and len(p['lane_status'])==8
print('R272 visual chart and preliminary revenue, proxy vintage arithmetic verified')
