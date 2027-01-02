import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R294_FY75_FY76_VINTAGE_RECONCILIATION.json').read_text())
a,b,c,d=(x[k] for k in ('fy75_1976_prelim','fy75_1978_actual','fy76_1976_estimate','fy76_1978_prelim'))
def v(t):
 z=t['tax']-t['current']-t['capital'];f=t['transfer']+t['loans_reserves']+t['cash'];return dict(direct_deficit=z,printed_residual=t['deficit']-z,funding=f,finance_residual=t['deficit']+f)
assert [v(t) for t in (a,b,c,d)]==[x['derived'][k] for k in ('early75','later75','early76','later76')]
assert v(b)['direct_deficit']==-1234 and v(b)['printed_residual']==v(b)['finance_residual']==-9 and v(b)['funding']==1234
assert all(v(t)['printed_residual']==v(t)['finance_residual']==0 for t in (a,c,d))
assert {k:b[k]-a[k] for k in a}==x['fy75_delta'] and {k:d[k]-c[k] for k in c}==x['fy76_delta'] and d['deficit']-c['deficit']==-1073
assert all(t is None for k,t in x['limits'].items() if k!='base_case_gold_revenue') and x['limits']['base_case_gold_revenue']==0
print('R294 fiscal vintage comparison and nine-million hold')
