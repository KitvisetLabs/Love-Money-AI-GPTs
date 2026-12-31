import json,pathlib
from decimal import Decimal as D
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R273.json').read_text(),parse_float=D); t=p['table']; a,b,c=t['components']; assert [sum(x) for x in [a,b,c]]==t['totals']
assert [x-y for x,y in zip(c,b)]==t['delta_2556_vs_2555'] and sum(t['delta_2556_vs_2555'])==t['total_delta']==66918
assert [round(D(t['totals'][i+1])/D(d)*100,2) for i,d in enumerate(t['net_government_revenue_estimate'])]==[D('25.58'),D('27.27')]
assert [D('.35')*d-t['totals'][i+1] for i,d in enumerate(t['net_government_revenue_estimate'])]==t['conditional_35pct_gap']
assert t['status']==['preliminary','preliminary','forecast'] and all(x is None for x in t['limits'].values()) and len(p['lane_status'])==8
print('R273 historical preliminary and forecast composition, denominators and scope verified')
