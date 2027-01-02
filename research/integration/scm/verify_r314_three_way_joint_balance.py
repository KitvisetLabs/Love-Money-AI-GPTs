import json,itertools,collections
from pathlib import Path
x=json.loads(Path('research/integration/scm/2027-01-02-r314-three-way-joint-balance.json').read_text());cells=x['cells'];assert len(cells)==8
valid=[];n=0
for a in itertools.combinations(cells,4):
 n+=1
 if all(len({(r[u],r[v]) for r in a})==4 for u,v in [('q','instrument'),('q','session'),('instrument','session')]):valid.append({ 'cells':[r['id'] for r in a], 'response':sum(r['parity'] for r in a)})
assert n==70 and sorted(valid,key=lambda r:r['cells'])==sorted(x['pairwise_balanced_tables'],key=lambda r:r['cells']) and len(valid)==2
c=collections.Counter();checks=0
for a in valid:
 for b in valid:
  c[b['response']-a['response']]+=1
  if a['cells']==b['cells']:
   for bits in itertools.product((0,1),repeat=8):assert sum(bits[i] for i in a['cells'])==sum(bits[i] for i in b['cells']);checks+=1
assert dict(c)=={-4:1,0:2,4:1} and checks==512 and x['actual_measurement'] is x['actual_sensing'] is x['actual_effect'] is None
print('70 subsets,2 balanced tables,4 pairs and512 map comparisons verified')
