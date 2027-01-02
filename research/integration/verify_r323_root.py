from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R400.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R323_FY1997_1998_COMPARISON.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r323-missing-restriction-sensitivity.json').read_text())
assert [b-a for a,b in zip(h['row1998_2000'],h['row1998_2001'])]==h['vintage_delta']
assert [n[4]-n[5]-n[6] for n in (h['row1998_2000'],h['row1998_2001'])]==h['residuals']
assert h['row1998_2001'][4]-h['row1997'][4]==h['gross_change'] and h['row1998_2001'][6]-h['row1997'][6]==h['net_change']
assert not h['matched_transaction'] and h['actual_gold_mass'] is None
assert [b-a for a,b in zip(g['row199697'],g['row199798'])]==g['year_delta']
for n,b in zip([g['row199697'],g['row199798']],g['balance_excluding_transfer']):assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
assert g['actual_local_revenue'] is None
masks=[m for k in range(3) for m in combinations(range(4),k)]
for r in s['rows']:
 c=Counter()
 for A,B,DA,DB in product(product((0,1),repeat=4),product((0,1),repeat=4),masks,masks):
  ma=sum(A[i] for i in DA);mb=sum(B[i] for i in DB);D=sum(B)-mb-sum(A)+ma;F=sum(B)-sum(A)
  ac=[0] if r['A']=='zero' else [len(DA)] if r['A']=='one' else range(len(DA)+1)
  bc=[0] if r['B']=='zero' else [len(DB)] if r['B']=='one' else range(len(DB)+1)
  targets=[D+y-x for x in ac for y in bc];hold=ma in ac and mb in bc;cover=F in targets;w=max(targets)-min(targets)
  c['cases']+=1;c['holds']+=hold;c['covered']+=cover;c['covered_if_holds']+=hold and cover;c['covered_if_false']+=not hold and cover;c['width_quarters_sum']+=w;c['width_if_holds_sum']+=w if hold else 0
 assert all(c[k]==r[k] for k in r if k not in ('A','B')) and c['holds']==c['covered_if_holds']
assert s['actual_effect'] is None and len(s['rows'])==9
print('R323 9 restrictions verified')
