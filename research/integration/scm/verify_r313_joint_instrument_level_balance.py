import json,itertools,collections
from pathlib import Path
x=json.loads(Path('research/integration/scm/2027-01-02-r313-joint-instrument-level-balance.json').read_text());q=x['reported'];a=x['assignments'];assert len(a)==6 and len(x['pairs'])==36
for r in a:
 t=[v+x['instrument_offsets'][i] for v,i in zip(q,r['instrument'])];assert r['instrument'].count('L')==2 and t==r['trueRH'] and sum(45<=v<=55 for v in t)==r['response']==4-2*r['low_level_L']
assert len({tuple(r['instrument']) for r in a})==6
counts=collections.Counter();joint=cross=checks=0;cells=[(40,'L'),(40,'H'),(60,'L'),(60,'H')]
for p in x['pairs']:
 r,s=a[p['A']],a[p['B']];d=s['response']-r['response'];counts[d]+=1
 rm=collections.Counter(zip(q,r['instrument']));sm=collections.Counter(zip(q,s['instrument']));assert p['marginals_match'] and p['joint_match']==(rm==sm) and p['B_minus_A']==d
 if p['within_arm_joint_balanced']:cross+=1
 if rm==sm:
  joint+=1
  for bits in itertools.product((0,1),repeat=4):
   z=dict(zip(cells,bits));assert sum(z[k]*v for k,v in rm.items())==sum(z[k]*v for k,v in sm.items());checks+=1
assert dict(counts)=={-4:1,-2:8,0:18,2:8,4:1} and joint==18 and cross==16 and checks==288
assert x['actual_instrument'] is x['actual_measurements'] is x['actual_sensing'] is None
print('36 marginal pairs,18 joint pairs and288 stable maps verified')
