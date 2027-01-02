import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R372.json').read_text());a,b=x['end1973'],x['end1974'];d={k:b[k]-a[k] for k in a}
assert all(t['monetary']+t['bank_net']==t['total'] and t['gold']+t['sdr']+t['imf']+t['foreign_exchange']==t['monetary'] for t in (a,b))
assert d==x['delta'] and d['monetary']+d['bank_net']==d['total']==4822
s=x['separate_bop'];assert -s['change_negative_increase_million_baht_tenths']//s['report_rate_baht_per_USD']==s['conditional_increase_usdm_tenths']==4006 and d['total']-4006==s['stock_minus_conditional_tenths']==816
assert x['limits']['actual_local_gold_revenue']==0 and all(v is None for k,v in x['limits'].items() if k!='actual_local_gold_revenue')
print('R372 separate historical stock and flow scopes')
