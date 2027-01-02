from itertools import product
from collections import defaultdict,Counter
from pathlib import Path
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R393.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R316_FY1990_1991_IMF_SCOPE.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r316-nonuniform-margin-kernel.json').read_text())
assert [b-a for a,b in zip(h['row1992'],h['row1993'])]==h['component_delta']
assert sum(h['component_delta'][:4])==4258 and sum(h['bop']['component_movements'])==-4258
assert [a+b for a,b in zip(h['component_delta'],h['bop']['component_movements'])]==[0,0,-1,1]
assert h['stock_vs_overall']==4258-h['bop']['overall'] and h['actual_gold_mass'] is None
for n,b in zip([g['row198990'],g['row199091']],g['balance_excluding_transfers']): assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
assert [b-a for a,b in zip(g['row198990'],g['row199091'])]==g['delta'] and not g['same_period_as_FY89']
even=(0,3,5,6);odd=(1,2,4,7);sign=tuple(1 if i in even else -1 for i in range(8))
def margins(n):return tuple(n[i]+n[i+k] for k in (1,2,4) for i in range(8) if not i&k)
groups=defaultdict(list);seed=alt=collapsed=maxalt=0
for n in product(range(3),repeat=8):
 if not sum(n):continue
 seed+=1;key=margins(n);groups[key].append(n)
 lo=-min(n[i] for i in even);hi=min(n[i] for i in odd);collapsed+=lo==hi;maxalt=max(maxalt,hi-lo+1)
 for d in range(lo,hi+1):
  x=tuple(v+d*sg for v,sg in zip(n,sign));assert min(x)>=0 and margins(x)==key
  assert d==0 or not any(a==b==0 for a,b in zip(n,x));alt+=1
pairs=zeros=0
for ns in groups.values():
 for a in ns:
  for b in ns:
   d=b[0]-a[0];assert tuple(y-x for x,y in zip(a,b))==tuple(d*sg for sg in sign)
   if any(x==y==0 for x,y in zip(a,b)):assert d==0;zeros+=1
   pairs+=1
assert [seed,len(groups),pairs,zeros,collapsed,alt,maxalt]==[s[k] for k in ('seeds','distinct_margin_groups','capped_ordered_pairs','shared_zero_pairs','collapsed_unbounded_seeds','unbounded_seed_alternatives','max_unbounded_alternatives')]
assert {str(k):v for k,v in Counter(map(len,groups.values())).items()}==s['capped_group_size_counts'] and s['actual_effect'] is None
print('R316 verified',seed,pairs,alt)
