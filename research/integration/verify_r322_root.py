from pathlib import Path
from itertools import product,combinations
from fractions import Fraction
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R399.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R322_FY1996_1997_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r322-partial-identification-width.json').read_text())
assert [b-a for a,b in zip(h['row1997_2000'],h['row1997_2001'])]==h['vintage_delta']
for n in (h['row1997_2000'],h['row1997_2001']):assert n[0]+n[1]==-n[2] and sum(n[3:])==n[0]
assert not h['matched_flow_identity'] and h['actual_gold_mass'] is None
assert [b-a for a,b in zip(g['row199697_1998'],g['row199697_2001'])]==g['vintage_delta']
for n,b in zip([g['row199697_1998'],g['row199697_2001']],g['balance_excluding_transfer']):assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
tot=Counter()
for p in s['profiles']:
 a,b=p['dropA'],p['dropB'];c=Counter()
 for A in product((0,1),repeat=4):
  for B in product((0,1),repeat=4):
   for DA in combinations(range(4),a):
    for DB in combinations(range(4),b):
     SA=sum(A[i] for i in range(4) if i not in DA);SB=sum(B[i] for i in range(4) if i not in DB);D=SB-SA;lo=Fraction(D-a,4);hi=Fraction(D+b,4);assert hi-lo==Fraction(p['width_quarters'],4)
     cc=Fraction(SB,4-b)-Fraction(SA,4-a);M=[i for i in range(4) if i not in DA and i not in DB];c['cases']+=1;c['complete_within']+=lo<=cc<=hi
     if not M:c['empty_overlap']+=1
     else:
      ov=Fraction(sum(B[i]-A[i] for i in M),len(M));c['overlap_within' if lo<=ov<=hi else 'overlap_outside']+=1
     c['strict_positive' if lo>0 else 'strict_negative' if hi<0 else 'exact_zero' if lo==hi==0 else 'unresolved']+=1
 assert all(c[k]==p[k] for k in s['totals']);tot.update(c)
assert all(tot[k]==s['totals'][k] for k in s['totals']) and s['actual_effect'] is None
print('R322 verified',tot)
