import json
from pathlib import Path
from decimal import Decimal as D
x=json.loads(Path('research/datasets/LM-HIST-REL-R389.json').read_text());a,b=x['row1988'],x['row1989'];assert sum(b[:-1])==b[-1]==10508 and b[-1]-a[-1]==3396
for i,k in enumerate(('A','B')):
 v=D(x['holdings_sdr'])*D(x['rate_'+k]);assert v==D(x['conditional_'+k+'_usd']) and round(v/D(1000000))==x['conditional_rounded_million'][i]
assert abs(D(x['rate_B'])*D(x['sc_reciprocal'])-1)<D('.00002') and abs(D(x['rate_A'])*D(x['sc_reciprocal'])-1)>D('.01')
assert not x['visual_rate_confirmed'] and x['actual_flow'] is x['actual_gold_mass'] is None
print('R389 1989 rate ambiguity and conditional conversion verified')
