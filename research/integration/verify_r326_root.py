from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R403.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R326_DECENTRALIZATION_DENOMINATOR.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r326-mask-mixture-probability.json').read_text())
assert [b-a for a,b in zip(h['bot_display'],h['imf_display'])]==h['rounding_residual'] and all(-50<=n<50 for n in h['rounding_residual'])
assert not h['classification_equivalent'] and not h['matched_transaction'] and h['actual_gold_mass'] is None
assert F(g['central_cash_revenue'],5)==g['conditional_twenty_percent_of_cash'] and F(g['imf_local_revenue'],g['central_cash_revenue'])==F(g['conditional_local_to_cash_ratio'])
assert not g['denominator_matched'] and g['actual_local_revenue'] is None
x=[1,1,0,0];base=Counter(2*sum(x[i] for i in b)-3*sum(x[i] for i in a) for a in combinations(range(4),2) for b in combinations(range(4),3))
for r in s['rows']:
 q=F(r['q']);d={i:(1-q)*F(n,24)+q*(F(i==4) if r['type']=='directed' else F(abs(i)==4,2)) for i,n in base.items()};assert sum(d.values())==1
 assert {str(i):int(p*96) for i,p in d.items()}==r['weights_over96']
 m=sum(F(i,6)*p for i,p in d.items());z=sum(F(i,6)**2*p for i,p in d.items());assert m==F(r['mean']) and z==F(r['second_moment']) and z-m*m==F(r['variance'])
 assert d[4]==F(r['p_positive_extreme']) and d[4]+d[-4]==F(r['p_absolute_extreme'])==F(1+5*q,6)
 assert m==(2*q/3 if r['type']=='directed' else 0)
assert len(s['rows'])==10 and s['actual_effect'] is None
print('R326 scope and mask mixture verified')
