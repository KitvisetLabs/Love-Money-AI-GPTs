import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R291_FY74_LOCAL_FINANCE_SCOPE.json').read_text());b,c,n=[x['selected'][k] for k in ('bangkok','cao','national')];d=x['derived']
assert F(b['total']-b['grant'],b['total'])==F(d['bangkok_non_grant_share'])>F(85,100)
assert F(c['total']-c['grant'],c['total'])==F(d['cao_non_grant_share'])<F(1,10)
assert F(n['grant'],n['total'])==F(d['aggregate_grant_share']) and F(n['local_levied'],n['tax'])==F(d['aggregate_local_levied_over_tax']) and F(n['local_levied'],n['total'])==F(d['aggregate_local_levied_over_total'])
assert F(c['tax'],b['tax'])==F(d['cao_tax_over_bangkok_tax'])
assert all(v is None for k,v in x['limits'].items() if k!='actual_gold_revenue_base_case') and x['limits']['actual_gold_revenue_base_case']==0
print('FY74 scope discrepancy retained, not current income')
