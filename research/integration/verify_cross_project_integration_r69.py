import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r69.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=179,full=179,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(474,476,1431,1408,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_air_only_fraction'] is None and w[1]['conditional_hour_gap']==23 and w[2]['actual_energy_boundary'] is None and w[3]['actual_potability'] is None and w[4]['actual_common_accounting_annual_delta'] is None and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert v[0]['guarded_divisions']==800960 and all(x['one_less_denied_in_final_gate'] for x in v) and d['full_vector']['tracemalloc_not_process_rss_or_physical_cap'] and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert g[0]['direct_rank']!=g[0]['exact_rank'] and g[1]['direct_rank']==g[1]['exact_rank'] and d['gte']['model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['computed_age'] is None and d['kc']['site'] is None and d['kc']['peace_efficacy'] is None
assert d['uncertainty']['synthetic']['actual_coverage_probability'] is None
print('R69 24 exact scope checks passed')
