from pathlib import Path
from fractions import Fraction as F
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R404.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R327_FPO_TARGET_FOOTNOTE_CONFLICT.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r327-mask-mixture-total-variation.json').read_text());m=json.loads(Path(s['source']).read_text())['rows']
assert h['bop2000_later']-h['bop2000_prior']==h['revision'] and not h['stock_flow_matched'] and h['actual_gold_mass'] is None
assert sum(g['components_2544'])==g['total_2544'] and F(g['total_2544'],g['government_net_revenue'])==F(g['conditional_ratio']) and round(100*g['total_2544']/g['government_net_revenue'],2)==g['printed_ratio_pct']
assert F(str(g['total_2544']))-F(str(g['transfer_function_budget']))==F(str(g['conditional_excluding_held'])) and F(str(g['total_2544']))+F(str(g['transfer_function_budget']))==F(str(g['conditional_adding_held']))
assert g['footnote_conflict'] and g['actual_local_cash'] is None
for i,r in enumerate(s['rows']):
 q=F(r['q']);d=m[2*i]['weights_over96'];z=m[2*i+1]['weights_over96'];u=m[0]['weights_over96'];tv=lambda a,b:F(sum(abs(a[k]-b[k]) for k in a),192)
 assert tv(d,z)==F(r['directed_vs_symmetric'])==q/2 and tv(d,u)==F(r['directed_vs_uniform'])==11*q/12 and tv(z,u)==F(r['symmetric_vs_uniform'])==5*q/6
assert len(s['rows'])==5 and s['actual_effect'] is None
print('R327 historical vintage, fiscal footnote and TV verified')
