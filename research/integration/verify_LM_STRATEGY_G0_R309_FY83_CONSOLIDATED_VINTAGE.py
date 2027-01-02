import json
from pathlib import Path
x=json.loads(Path('research/integration/LM_STRATEGY_G0_R309_FY83_CONSOLIDATED_VINTAGE.json').read_text());a,b=x['earlierFY83'],x['laterFY83'];tot=a['own']+a['transfer'];exp=a['current']+a['capital']
assert tot==14725 and exp==14323 and tot-exp==402 and a['own']-exp==-6178
assert b['own']+b['grant']==b['total']==15200 and b['current']+b['capital']==14600 and b['total']-14600==b['balance']==600
assert x['nominal_gap']==dict(own=155,grant_vs_transfer=320,current=-323,capital=600,total=475,expenditure=277,balance=198)
assert not x['matched_definition'] and x['actual_local_revenue'] is x['actual_service'] is x['actual_buyer'] is None
print('R309 fiscal vintages, rounded units and status retained')
