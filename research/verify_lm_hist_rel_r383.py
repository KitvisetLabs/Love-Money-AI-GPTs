import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R383.json').read_text())
a,b=x['row1982'],x['row1983']
assert b[-1]-a[-1]==x['printed_change']==-780
assert b[4]-sum(b[:4])==x['authority_component_residual']==-1
assert b[7]-(b[5]-b[6])==-1
assert b[4]+b[7]==b[8]
assert round(b[-1]-float(x['earlier_r382_reported_total']),1)==-815.3
assert x['same_endpoint'] is False and x['actual_transaction'] is None
print('R383 rounded stock and residuals verified')
