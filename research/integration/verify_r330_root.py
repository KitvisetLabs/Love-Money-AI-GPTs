from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R407.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R330_FPO_2547_ROUNDING.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r330-minimax-regret.json').read_text())
for k in ('private','bank'):
 a=h[k+'2001'];b=h[k+'2002'];assert sum(a[:2])==a[2] and sum(b[:2])==b[2] and [y-x for x,y in zip(a,b)]==h[k+'_delta']
assert h['private_delta'][0]==h['bank_delta'][2] and not h['matched_transaction'] and h['actual_gold_mass'] is None
assert sum(g['components2547'])==g['component_sum'] and g['reported_total']-g['component_sum']==g['rounding_residual'] and round(100*g['reported_total']/g['net_government'],2)==g['printed_ratio_pct'] and g['actual_local_cash'] is None
for a,r in zip(s['candidate_actions'],s['worst_regret']):
 x=F(a);assert max(x*x,(x-F(2,3))**2)==F(r)
assert F(s['minimax_action'])==F(1,3) and F(s['minimax_regret'])==F(1,9) and s['actual_effect'] is None
print('R330 bank, fiscal rounding, minimax verified')
