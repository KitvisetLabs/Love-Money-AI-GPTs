from pathlib import Path
from itertools import product,combinations
from fractions import Fraction
from collections import Counter
import json,math
h=json.loads(Path('research/datasets/LM-HIST-REL-R402.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R325_FY2000_2001_SCOPE_RESIDUAL.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r325-nested-missing-slack.json').read_text())
assert [b-a for a,b in zip(h['row1999'],h['row2000'])]==h['delta']
for n in (h['row1999'],h['row2000']):assert n[0]-n[1]==n[2] and sum(n[3:])==n[0]
assert not h['matched_transaction'] and h['actual_gold_mass'] is None
n=g['fy200001'];assert n[0]-n[1]-n[2]==g['revenue_residual'] and n[0]==n[3]+n[4]+n[5] and sum(g['central_local_transfer_current_capital'])==n[1]
assert n[5]-n[1]==g['arithmetic_ex_transfer'] and n[2]-n[3]-n[4]==g['printed_ex_transfer']==g['own_minus_expenditure']
assert g['unmatched_scope'] and g['actual_local_revenue'] is None
masks=[m for k in range(3) for m in combinations(range(4),k)]
def counts(k,n,s):
 q=Fraction(n*s,4-n);return range(max(0,math.floor(q)-k),min(n,math.ceil(q)+k)+1)
for r in s['rows']:
 c=Counter()
 for A,B,DA,DB in product(product((0,1),repeat=4),product((0,1),repeat=4),masks,masks):
  ma=sum(A[i] for i in DA);mb=sum(B[i] for i in DB);sa=sum(A)-ma;sb=sum(B)-mb;D=sb-sa;F=sum(B)-sum(A)
  ac=counts(r['A_slack'],len(DA),sa);bc=counts(r['B_slack'],len(DB),sb);z=[D+y-x for x in ac for y in bc];hold=ma in ac and mb in bc;cov=F in z;w=max(z)-min(z)
  c['cases']+=1;c['holds']+=hold;c['covered']+=cov;c['covered_if_holds']+=hold and cov;c['covered_if_false']+=not hold and cov;c['width_quarters_sum']+=w;c['width_if_holds_sum']+=w if hold else 0
 assert all(c[k]==r[k] for k in r if not k.endswith('_slack')) and c['holds']==c['covered_if_holds']
for a,b in product(range(3),repeat=2):
 r=s['rows'][3*a+b]
 for i,j in [(a+1,b),(a,b+1)]:
  if i<3 and j<3:
   p=s['rows'][3*i+j];assert all(p[k]>=r[k] for k in ('holds','covered','width_quarters_sum'))
assert s['rows'][-1]['covered']==30976 and s['actual_effect'] is None
print('R325 9 nested slack rows verified')
