import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R384.json').read_text());a,b=x['row1983'],x['row1984']
assert b[8]-a[8]==72==x['printed_change']
assert b[4]-a[4]==134 and b[7]-a[7]==-62 and 134-62==72
assert b[4]-sum(b[:4])==1 and b[7]-(b[5]-b[6])==-1 and b[4]+b[7]==b[8]
assert x['actual_transaction'] is x['actual_gold_mass'] is None
print('R384 reserve stock differences and rounding scope pass')
