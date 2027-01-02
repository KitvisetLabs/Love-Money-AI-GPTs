import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R295_FY76_LATER_ACTUAL_SCOPE.json').read_text());a,b=x['earlier'],x['later']
def closed(t):return t['tax']-t['current']==t['surplus'] and t['surplus']-t['capital']==t['deficit'] and t['transfer']+t['loans_reserves']+t['cash']==-t['deficit']
assert closed(a) and closed(b)
d={k:b[k]-a[k] for k in a};assert d==x['delta'] and d['tax']-d['current']-d['capital']==d['deficit']==-9258 and d['transfer']+d['loans_reserves']+d['cash']==9258
assert all(v is None for k,v in x['limits'].items() if k!='base_case_gold_revenue') and x['limits']['base_case_gold_revenue']==0
print('R295 same-year reporting scope, no actual revenue inference')
