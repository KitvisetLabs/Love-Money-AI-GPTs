import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R385.json').read_text());a,b=x['row1984'],x['row1985']
assert b[8]-a[8]==1014==x['printed_change']
assert b[4]-a[4]==315 and b[7]-a[7]==699 and 315+699==1014
assert sum(b[:4])==b[4] and b[4]+b[7]==b[8]
assert b[5] is None and x['bank_assets_printed_unresolved'] and b[6]+b[7]==x['bank_assets_implied_only']==1270
assert x['actual_transaction'] is x['actual_gold_mass'] is None
print('R385 printed reserve subtotals and unknown asset held')
