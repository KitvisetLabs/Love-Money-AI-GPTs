import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads((Path(__file__).parent/'datasets/LM-SCALE-COST-ACCEPTANCE-R61.json').read_text());s=r['synthetic'];o=s['old'];e=s['expanded']
def check(cfg,c):
 raw=cfg['capacity']*F(c['utilization']); accepted=raw*F(c['accepted_fraction']); cost=cfg['fixed']+F(cfg['variable_per_raw'])*raw
 assert (raw,accepted,cost)==(c['raw'],c['accepted'],c['total_cost'])
 assert cost/accepted==F(c['cost_per_accepted'])
 return cost/accepted
old=check(o,o); new=[check(e,c) for c in e['cases']]
assert new[0]>old and new[1]<old and new[2]>old
assert all(s[k] is None for k in ('actual_current_cost','actual_accepted_mass','actual_contract','actual_financing'))
print('R61 fixed/variable costs and accepted-unit denominator separate; no actual outcome')
