from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R405.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R328_FPO_DLA_GRANT_SCOPE.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r328-mask-mixture-loss.json').read_text());m=json.loads(Path(s['source']).read_text())['rows']
assert [a+b for a,b in zip(h['row2001_h1'],h['row2001_h2'])]==h['row2001'] and [b-a for a,b in zip(h['row2001'],h['row2002'])]==h['year_delta']
for n in (h['row2001'],h['row2002'],h['row2001_h1'],h['row2001_h2']):assert sum(n[:3])==n[3]
assert not h['matched_reserve_flow'] and h['actual_gold_mass'] is None
assert sum(g['components_2545'])==g['total_2545'] and F(g['total_2545'],g['net_government_2545'])==F(g['conditional_ratio']) and round(100*g['total_2545']/g['net_government_2545'],2)==g['printed_ratio_pct']
assert [round(a) for a in g['dla_budget_2544_2545']]==g['fpo_grant_display'] and F(str(g['total_2545']))-F(str(g['transfer_function_budget_2545']))==F(str(g['conditional_removed'])) and F(str(g['total_2545']))+F(str(g['transfer_function_budget_2545']))==F(str(g['conditional_added']))
assert g['footnote_conflict_retained'] and g['actual_local_cash'] is None
for r,x in zip(s['rows'],m):
 q=F(r['q']);d=x['weights_over96'];a=sum(F(abs(int(k)),6)*F(v,96) for k,v in d.items());b=sum(F(abs(int(k)),6)*F(v,96)*(2 if int(k)>0 else 1) for k,v in d.items())
 assert a==F(r['mean_abs'])==(5+7*q)/18 and b==F(r['asymmetric_loss'])==(3*a+F(x['mean']))/2
assert len(s['rows'])==10 and s['actual_effect'] is None
print('R328 fiscal scope, BOP and loss verified')
