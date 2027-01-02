import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R387.json').read_text());a,b,c=x['row1986_printed'],x['row1987_printed'],x['row1987_1993_comparator']
assert b[2]==b[3]==3906 and b[4]-sum(b[:4])==-3864
assert b[4]-b[0]-b[1]-b[3]==42 and c[2]==41 and sum(c[:4])==c[4]==5211 and b[4]-c[4]==1
assert b[-1]-a[-1]==1114 and b[4]-a[4]==1436 and b[7]-a[7]==-322 and b[4]+b[7]==b[-1]
assert x['actual_flow'] is x['actual_gold_mass'] is None
print('R387 1987 source and comparator difference retained')
