import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r66.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=156,full=156,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(459,461,1386,1363,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_time_resolved_field_yield'] is None and w[2]['actual_vapor_uptake_rate'] is None and w[3]['actual_potability'] is None and w[4]['actual_accepted_LCOW'] is None
assert w[1]['stats']['era5']['joint']==7 and w[1]['stats']['nasa']['joint']==0 and w[1]['stats']['era5_shifted']['joint']==6 and w[1]['actual_machine_dispatch'] is None and w[1]['actual_same_hour_physical_window'] is None
assert all(re.fullmatch('[0-9a-f]{64}',x) for x in w[1]['raw_sha256'].values())
v=d['full_vector']['comparison_rows'];assert v[0]['cross_product_upper_bits']==201 and v[3]['euclidean_divisions']==184 and v[3]['denial']=='iteration cap' and v[4]['denial']=='operand width' and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert [x['rank_matches_exact'] for x in g]==[False,True,True,True] and d['gte']['model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['bytes_match'] and not d['range_receipt']['cases'][1]['expect']['fixture_match']
assert d['kc']['actual_site'] is None and d['kc']['peace_efficacy'] is None
s=d['reproduction']['synthetic'];assert s['conditional_replay_pass'] and not s['conditional_new_sample_pass'] and s['actual_replication'] is None
print('R66 24 pinned scope checks passed')
