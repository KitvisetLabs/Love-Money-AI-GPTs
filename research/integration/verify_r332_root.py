from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R409.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R332_FPO_2549_TARGET_SCOPE.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r332-asymmetric-weight-sensitivity.json').read_text())
assert [a+b for a,b in zip(h['h1'],h['h2'])]==h['row2003'] and [b-a for a,b in zip(h['row2002'],h['row2003'])]==h['delta']
for n in (h['row2002'],h['row2003'],h['h1'],h['h2']):assert sum(n[:3])==n[3]
assert not h['matched_reserve_flow'] and h['actual_gold_mass'] is None
assert sum(g['components2549'])==g['reported_total'] and round(100*g['reported_total']/g['government'],2)==g['printed_ratio_pct'] and g['reported_total']-g['prior_total']==g['total_delta'] and g['government']-g['prior_government']==g['government_delta']
for r in s['rows']:
 w=r['w'];d=lambda a:w*a*a-(F(2,3)-a)**2
 if 'a' in r:
  a=F(r['a']);assert d(a)==0 and w*a*a==F(r['worst'])
 else:
  lo,hi=map(F,r['a_bracket']);assert d(lo)<0<d(hi)
  v,w2=map(F,r['worst_bracket']);assert v<2*lo*lo<2*hi*hi<w2
assert s['actual_effect'] is None and g['actual_local_cash'] is None
print('R332 2003 BOP, fiscal target, asymmetric weight verified')
