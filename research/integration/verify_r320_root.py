from itertools import product
from pathlib import Path
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R397.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R320_FY1994_1995_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r320-heterogeneous-attrition.json').read_text())
assert [b-a for a,b in zip(h['row1995'],h['row1996'])]==h['component_delta'] and sum(h['component_delta'][:4])==1698
assert [b-a for a,b in zip(h['bop2000_values'],h['bop2001_values'])]==h['vintage_delta'] and not h['matched_flow_identity']
assert [b-a for a,b in zip(g['row199495_1995'],g['row199495_1996'])]==g['vintage_delta'] and not g['actual_vs_actual']
for n in (g['row199495_1995'],g['row199495_1996']):assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5]
sg=lambda x:(x>0)-(x<0)
cases=contained=om=cm=op=correct=0;classes=Counter();oc=Counter()
for A in product((0,1),repeat=4):
 for B in product((0,1),repeat=4):
  F=sum(B)-sum(A)
  for a,b in product(range(4),repeat=2):
   D=sum(B)-B[b]-(sum(A)-A[a]);m=[i for i in range(4) if i not in (a,b)];M=sum(B[i]-A[i] for i in m);oc[str(len(m))]+=1
   cases+=1;contained+=D-1<=F<=D+1;om+=sg(M)!=sg(F);cm+=sg(D)!=sg(F);op+=sg(M)*sg(F)==-1
   k='positive' if D-1>0 else 'negative' if D+1<0 else 'unresolved';classes[k]+=1;correct+=k!='unresolved' and sg(F)==(1 if k=='positive' else -1)
assert (cases,contained,om,cm,op,correct)==tuple(s[k] for k in ('cases','full_bounds_contains_actual','overlap_sign_mismatch','complete_case_sign_mismatch','overlap_strict_opposite_sign','identified_sign_correct')) and dict(classes)==s['full_sign_class'] and dict(oc)==s['overlap_counts'] and s['actual_effect'] is None
print('R320 verified',cases,om,cm,op,classes)
