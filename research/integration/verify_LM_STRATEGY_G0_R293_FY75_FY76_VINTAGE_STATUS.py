import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R293_FY75_FY76_VINTAGE_STATUS.json').read_text());a,b=x['fy75_preliminary'],x['fy76_estimate']
def v(t): return t['tax']-t['current']==t['surplus'] and t['surplus']-t['capital']==t['deficit'] and t['grants_loans']+t['vehicle']==t['transfer'] and t['transfer']+t['loans_reserves']+t['cash_balances']==-t['deficit']
assert v(a) and v(b)
d={k:b[k]-a[k] for k in a};assert d==x['delta'] and d['tax']-d['current']==d['surplus']==-268 and d['surplus']-d['capital']==d['deficit']==-274 and d['transfer']+d['loans_reserves']+d['cash_balances']==274
assert all(t is None for k,t in x['limits'].items() if k!='base_case_gold_revenue') and x['limits']['base_case_gold_revenue']==0
print('R293 preliminary estimate comparison, no actual outturn')
