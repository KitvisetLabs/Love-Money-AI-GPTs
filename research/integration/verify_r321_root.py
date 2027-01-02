from itertools import product,combinations
from pathlib import Path
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R398.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R321_FY1995_1996_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r321-heterogeneous-unequal-attrition.json').read_text())
assert [b-a for a,b in zip(h['row1997_1998'],h['row1997_2001'])]==h['vintage_delta'] and h['row1997_2001'][-1]-h['later_imf_liability']==h['later_net']
assert h['row1997_2001'][-1]-sum(h['row1997_2001'][:4])==h['later_component_residual']==1 and h['row1997_2001'][-1]-h['row1996'][-1]==h['gross_stock_delta_1996_1997'] and h['later_net']-h['row1996'][-1]==h['net_stock_delta_using_later_1997']
assert not h['matched_flow_identity'] and h['actual_gold_mass'] is None
assert [b-a for a,b in zip(g['row199596_1996'],g['row199596_1998'])]==g['vintage_delta'] and not g['actual_vs_actual']
for n in (g['row199596_1996'],g['row199596_1998']):assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5]
sg=lambda x:(x>0)-(x<0);total=Counter()
for p in s['profiles']:
 a,b=p['dropA'],p['dropB'];q=Counter()
 for A in product((0,1),repeat=4):
  for B in product((0,1),repeat=4):
   F=sum(B)-sum(A)
   for DA in combinations(range(4),a):
    for DB in combinations(range(4),b):
     SA=sum(A[i] for i in range(4) if i not in DA);SB=sum(B[i] for i in range(4) if i not in DB);D=SB-SA;M=[i for i in range(4) if i not in DA and i not in DB];ov=sum(B[i]-A[i] for i in M)
     q['cases']+=1;q['contains']+=D-a<=F<=D+b;q['empty_overlap']+=not M;q['overlap_mismatch']+=bool(M) and sg(ov)!=sg(F);q['opposite']+=bool(M) and sg(ov)*sg(F)==-1;q['complete_mismatch']+=sg(SB*(4-a)-SA*(4-b))!=sg(F)
     ident=D-a>0 or D+b<0;q['identified']+=ident;q['identified_correct']+=ident and sg(F)==(1 if D-a>0 else -1)
 assert all(q[k]==p[k] for k in s['totals']);total.update(q)
assert all(total[k]==s['totals'][k] for k in s['totals']) and s['actual_effect'] is None
print('R321 verified',total)
