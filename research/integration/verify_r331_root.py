from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R408.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R331_FPO_2548_TARGET_SCOPE.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r331-asymmetric-regret-minimax.json').read_text())
assert [b-a for a,b in zip(h['row2002_prior'],h['row2002_later'])]==h['revision']
for n in (h['row2002_prior'],h['row2002_later']):assert sum(n[:3])==n[3]
assert not h['matched_reserve_flow'] and h['actual_gold_mass'] is None
assert sum(g['components2548'])==g['reported_total'] and F(g['reported_total'],g['net_government'])*100==F(str(g['ratio_pct'])) and g['actual_local_cash'] is None
lo,hi=map(F,s['action_bracket']);d=lambda a:2*a*a-(F(2,3)-a)**2
assert 0<lo<hi<F(2,3) and d(lo)<0<d(hi) and s['actual_effect'] is None
print('R331 revised BOP and asymmetric minimax verified')
