import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R386.json').read_text());a,b=x['row1985'],x['row1986_printed'];c=x['row1986_1993_comparator']
assert b[2]==b[3]==2736 and b[4]-sum(b[:4])==-2701
assert b[4]-b[0]-b[1]-b[3]==35==c[2] and sum(c[:4])==c[4]
assert b[-1]-a[-1]==1549 and b[4]-a[4]==772 and b[7]-a[7]==777 and b[4]+b[7]==b[-1]
assert x['actual_transaction'] is x['actual_gold_mass'] is None
print('R386 original duplicate and independent comparator retained')
