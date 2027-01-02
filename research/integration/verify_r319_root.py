from pathlib import Path
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R396.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R319_FY1993_1994_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r319-unequal-attrition.json').read_text())
assert [b-a for a,b in zip(h['row1994'],h['row1995'])]==h['component_delta'] and sum(h['component_delta'][:4])==6748
assert sum(h['bop']['components'])==-6748 and h['stock_vs_overall']==6748-7236 and not h['matched_flow_identity']
assert [b-a for a,b in zip(g['row199394_1995'],g['row199394_1996'])]==g['vintage_delta']
for n,b in zip([g['row199394_1995'],g['row199394_1996']],g['balance_excluding_transfer']): assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
cases=empty=nonzero=zero=0
for p in s['profiles']:
 a,b=p['dropA'],p['dropB'];c=Counter();oc=Counter();maxdiff=Fraction(0);contains=0
 for f in product((0,1),repeat=4):
  for A in combinations(range(4),a):
   for B in combinations(range(4),b):
    sa=sum(f[i] for i in range(4) if i not in A);sb=sum(f[i] for i in range(4) if i not in B);d=Fraction(sb,4-b)-Fraction(sa,4-a)
    c['positive' if d>0 else 'negative' if d<0 else 'zero']+=1;oc[str(4-len(set(A)|set(B)))]+=1;maxdiff=max(maxdiff,abs(d));contains+=sb-sa-a<=0<=sb-sa+b
 assert all(c[k]==p[k] for k in ('positive','negative','zero')) and dict(oc)==p['overlap_counts'] and c.total()==p['cases'] and contains==p['full_completion_contains_zero'] and maxdiff==Fraction(*p['max_abs_observed_rational'])
 cases+=c.total();empty+=oc['0'];nonzero+=c['positive']+c['negative'];zero+=contains
assert (cases,empty,nonzero,zero)==(s['cases'],s['empty_overlap'],s['nonzero_complete_case'],s['full_completion_contains_zero']) and s['actual_effect'] is None
print('R319 verified',cases,empty,nonzero,zero)
