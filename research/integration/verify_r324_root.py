from pathlib import Path
from itertools import product,combinations
from fractions import Fraction
from collections import Counter
import json,math
h=json.loads(Path('research/datasets/LM-HIST-REL-R401.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R324_FY1999_2000_VINTAGE.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r324-graded-missing-count-restrictions.json').read_text())
assert [b-a for a,b in zip(h['h1_1999'],h['year_end_1999'])]==h['conditional_time_delta']
for n in (h['h1_1999'],h['year_end_1999']):assert n[0]-n[1]==n[2]
assert not h['same_snapshot_revision'] and not h['matched_transaction'] and h['actual_gold_mass'] is None
assert [b-a for a,b in zip(g['fy199900_2001'],g['fy199900_2002'])]==g['vintage_delta']
for n,b in zip([g['fy199900_2001'],g['fy199900_2002']],g['balance_ex_transfer']):assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
assert g['actual_local_revenue'] is None
masks=[m for k in range(3) for m in combinations(range(4),k)]
def counts(rule,n,s):
 q=Fraction(n*s,4-n)
 if rule=='free':return range(n+1)
 if rule=='bracket':return range(math.floor(q),math.ceil(q)+1)
 return [math.floor(q) if rule=='floor' else math.ceil(q)]
for r in s['rows']:
 c=Counter()
 for A,B,DA,DB in product(product((0,1),repeat=4),product((0,1),repeat=4),masks,masks):
  ma=sum(A[i] for i in DA);mb=sum(B[i] for i in DB);sa=sum(A)-ma;sb=sum(B)-mb;D=sb-sa;F=sum(B)-sum(A)
  ac=counts(r['A_rule'],len(DA),sa);bc=counts(r['B_rule'],len(DB),sb);z=[D+y-x for x in ac for y in bc];hold=ma in ac and mb in bc;cov=F in z;w=max(z)-min(z)
  c['cases']+=1;c['holds']+=hold;c['covered']+=cov;c['covered_if_holds']+=hold and cov;c['covered_if_false']+=not hold and cov;c['width_quarters_sum']+=w;c['width_if_holds_sum']+=w if hold else 0
 assert all(c[k]==r[k] for k in r if not k.endswith('_rule')) and c['holds']==c['covered_if_holds']
assert len(s['rows'])==16 and s['actual_effect'] is None
print('R324 graded missing count restrictions verified')
