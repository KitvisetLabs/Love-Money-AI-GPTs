import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R371.json').read_text());a,b=x['end1972'],x['end1973']
assert all(t['monetary_authority']+t['bank_net']==t['net_reserves'] for t in (a,b))
d={k:b[k]-a[k] for k in a};assert d==x['delta'] and d['monetary_authority']+d['bank_net']==d['net_reserves']==1132
assert d['net_reserves']-x['reported_revaluation']==x['non_revaluation_residual']==372 and F(760,1132)==F(x['valuation_share'])
s=x['separate_bop'];assert F(abs(s['reserve_change_increase_negative']),10)/F(s['average_report_exchange_baht_per_USD'])==F(s['conditional_usd_equivalent'])!=F(372,10)
assert x['limits']['actual_local_gold_revenue']==0 and all(v is None for k,v in x['limits'].items() if k!='actual_local_gold_revenue')
print('R371 stock, revaluation and separate flow boundary')
