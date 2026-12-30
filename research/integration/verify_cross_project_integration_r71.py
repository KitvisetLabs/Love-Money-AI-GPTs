import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r71.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=197,full=197,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(484,486,1461,1438,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==18
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_matched_area'] is None and w[1]['conditional_weighted_location_mean_mL']!=w[1]['reported_mean_mL'] and w[2]['actual_full_paid_LCOW'] is None and w[3]['actual_qualified_water'] is None and w[4]['actual_LCOW'] is None
assert abs(w[4]['conditional_discounted_cost_SAR']/w[4]['conditional_discounted_output_m3']-w[4]['conditional_LCOW_SAR_m3'])<1e-8
v=d['full_vector'];assert v['rows'][0]['shortcut_divisions']==741426 and all(x['exact_result_equal'] and x['exact_new_budget_replays'] and x['one_less_denied'] for x in v['rows']) and v['operand_checks_retained'] and v['physical_memory_peak'] is None and not v['strict_inverse_gate_relaxed']
g=d['gte'];assert sum(x['orders'] for x in g['rows'])==48 and g['rows'][0]['certified_joint_orders']==6 and g['rows'][6]['missing_interval_holds']==6 and g['no_native_or_model_inference']
assert not d['range_receipt']['cases'][1]['expect']['fixture_match'] and d['kc']['actual_site'] is None and d['kc']['peace_efficacy'] is None
assert d['uncertainty']['synthetic']['actual_coverage_probability'] is None and F(d['uncertainty']['synthetic']['rows'][0]['variance_mean'])==F(7,16) and F(d['uncertainty']['synthetic']['rows'][2]['variance_mean'])==F(33,16)
print('R71 24 exact scope checks passed')
