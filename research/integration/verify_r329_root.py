from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R406.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R329_FPO_2546_REVENUE_MIX.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r329-mask-mixture-regret.json').read_text());m=json.loads(Path(s['source']).read_text())['rows']
assert [b-a for a,b in zip(h['row2001'],h['row2002'])]==h['delta']
for n in (h['row2001'],h['row2002']):assert sum(n[:3])==n[3]
assert not h['matched_flows'] and h['actual_gold_mass'] is None
assert [b-a for a,b in zip(g['components_2545'],g['components_2546'])]==g['component_delta'] and sum(g['component_delta'])==g['total_delta']
assert sum(g['components_2545'])==g['total_2545'] and sum(g['components_2546'])==g['total_2546'] and g['government_2546']-g['government_2545']==g['government_delta']
assert round(100*g['total_2546']/g['government_2546'],2)==g['printed_ratio2546'] and g['actual_local_cash'] is None
for r,x in zip(s['rows'],m):
 p={F(int(k),6):F(v,96) for k,v in x['weights_over96'].items()};mean=sum(k*v for k,v in p.items());var=sum((k-mean)**2*v for k,v in p.items());assert var==F(r['optimal_risk'])
 for a,key in [(F(0),'zero'),(F(2,3),'positive')]:
  risk=sum((k-a)**2*v for k,v in p.items());assert risk==F(r[key+'_risk']) and risk-var==F(r[key+'_regret'])==(a-mean)**2
assert len(s['rows'])==10 and s['actual_effect'] is None
print('R329 sector scope fiscal composition and squared regret verified')
