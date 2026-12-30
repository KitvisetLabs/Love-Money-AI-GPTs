import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r70.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=187,full=187,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(479,481,1446,1423,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==19
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_target_machine'] is None and w[1]['source_conflict'] and w[1]['conditional_last_delta_L']>10 and w[2]['actual_annual_qualified_water'] is None and w[3]['actual_potability'] is None and w[4]['actual_cost'] is None
v=d['full_vector'];assert len(v['samples'])==6 and all(x['residual_pass'] and x['forward_pass'] for x in v['samples']) and v['route_allocation_delta_not_identified'] and not v['physical_cap_enforced'] and not v['strict_inverse_gate_relaxed']
g=d['gte'];assert sum(x['orders'] for x in g['rows'])==36 and g['rows'][0]['certified_orders']==0 and g['rows'][4]['nonpositive_intermediate_holds']==6 and g['model_inference']==0
assert not d['range_receipt']['cases'][1]['expect']['fixture_match'] and d['kc']['site'] is None and d['kc']['peace_efficacy'] is None
assert d['uncertainty']['synthetic']['actual_coverage_probability'] is None and F(d['uncertainty']['synthetic']['rows'][0]['nu_eff'])==25 and F(d['uncertainty']['synthetic']['rows'][1]['nu_eff'])==F(625,91)
print('R70 24 exact scope checks passed')
