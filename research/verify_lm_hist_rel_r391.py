import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R391.json').read_text());a,b=x['row1990'],x['row1991'];assert sum(b[:-1])==b[-1] and [v-u for u,v in zip(a,b)]==x['component_delta']
p=x['bop'];assert b[-1]-a[-1]==4143==-p['monetary_authorities'] and -p['monetary_authorities']-p['valuation']==p['overall']==4152 and 4143-4152==-9
assert not x['matched_flow_identity'] and x['commercial_bank_net'] is x['actual_gold_mass'] is None
print('R391 stock and separate BOP values verified')
