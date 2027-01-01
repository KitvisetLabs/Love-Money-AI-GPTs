import json, math
from pathlib import Path
from collections import Counter
x=json.loads((Path(__file__).parent/'2027-01-01-r213-information-order-semantics-boundary.json').read_text())
rows=x['toy']['rows']
def h(seq):
 c=Counter(seq);n=len(seq)
 return -sum(v/n*math.log2(v/n) for v in c.values())
m=[r['label'] for r in rows]
y=[sum(s*s for s in r['symbols']) for r in rows]
z=[tuple(r['symbols']) for r in rows]
def mutual(a,b): return h(a)+h(b)-h(list(zip(a,b)))
assert y==[2,2] and y==[r['square_sum'] for r in rows]
assert h(m)==x['toy']['entropy_label_bits']==1
assert mutual(m,y)==x['toy']['energy_summary_mutual_information_bits']==0
assert mutual(m,z)==x['toy']['ordered_symbols_mutual_information_bits']==1
assert not x['toy']['semantic_mapping_verified'] and all(v is None for v in x['limits'].values())
print('R213 abstract order contains one bit; square summary zero; no semantic or actual communication evidence')
