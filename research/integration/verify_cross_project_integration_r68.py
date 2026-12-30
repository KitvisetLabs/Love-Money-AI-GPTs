import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r68.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=173,full=173,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(469,471,1416,1393,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[1]['aggregate']['era5']['shifted']==29 and w[1]['aggregate']['power']['shifted']==21 and w[4]['aggregate']['era5']['post1']==25 and w[4]['aggregate']['power']['post1']==18 and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert v[0]['wide_divisions']==800952 and all(x['exact_division_budget_replay_pass'] and x['one_less_denied'] for x in v) and not d['full_vector']['strict_inverse_gate_relaxed'] and d['full_vector']['physical_memory_peak'] is None
g=d['gte']['rows'];assert g[4]['nonpositive_norm_lower_holds']==6 and g[5]['certified_orders']==6 and d['gte']['model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['corrected_age']==10 and not d['range_receipt']['cases'][1]['expect']['fixture_fresh']
assert d['kc']['actual_site'] is None and d['kc']['peace_efficacy'] is None
assert d['provenance']['synthetic']['actual_training_rights'] is None
print('R68 24 exact pinned scope checks passed')
