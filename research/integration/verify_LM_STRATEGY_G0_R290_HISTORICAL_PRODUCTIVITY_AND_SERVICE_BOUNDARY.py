import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R290_HISTORICAL_PRODUCTIVITY_AND_SERVICE_BOUNDARY.json').read_text());h=x['historical_context'];d=x['derived'];a,i,s=(h[k] for k in ('agriculture','industry','services'))
assert F(i['published_value_added_per_worker_usd'],a['published_value_added_per_worker_usd'])==F(d['industry_agri_va_per_worker_ratio'])
for name,v in [('agri',a),('industry',i),('services',s)]:
 assert F(v['value_added_pct_tenths'],v['labor_pct_tenths'])==F(d[name+'_value_added_share_over_workforce_share'])
assert h['water_urban_pct_1970']-h['water_rural_pct_1970']==d['water_gap_percentage_points'] and F(h['water_urban_pct_1970'],h['water_rural_pct_1970'])==d['water_ratio']
assert h['access_electric_bangkok_pct_1971']-h['access_electric_other_provinces_pct_1971']==d['electricity_gap_percentage_points']
assert x['actual']['local_gold_revenue']==0 and all(v is None for k,v in x['actual'].items() if k!='local_gold_revenue')
print('R290 historical strategy comparator only')
