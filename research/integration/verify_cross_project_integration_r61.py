import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r61.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=128,full=128,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(434,436,1311,1288,0)
assert d['dataset']['screened']==58 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['actual_collected_mass'] is None and d['water'][2]['actual_field_lifetime'] is None and d['water'][3]['actual_missing_isotope_values'] is None and d['water'][4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert len(v)==2 and v[0]['separate_forward_1e12_pass'] and not v[0]['global_bound_certifies_1e12'] and not v[1]['canonical_residual_1e3_pass'] and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert g[0]['metrics']==g[1]['metrics'] and not g[2]['bound_rows_accepted'] and g[2]['metrics']['recall_at100']==g[0]['metrics']['recall_at100'] and g[2]['metrics']['ndcg_at10']<g[0]['metrics']['ndcg_at10'] and not d['gte']['actual_miracl_benchmark']
assert all(x['expect']['same_bytes'] and not x['expect']['observed'] for x in d['range_receipt']['cases'][1:])
assert d['kc']['actual'] is None and d['kc']['cases'][0]['expect']['equal_or_paired'] is False and not d['kc']['cases'][1]['expect']['kc_efficacy']
s=d['scale']['synthetic'];o=F(s['old']['cost_per_accepted']);a=[F(x['cost_per_accepted']) for x in s['expanded']['cases']];assert a[0]>o>a[1] and a[2]>o and s['actual_accepted_mass'] is None
assert d['prior_ci_resolution']['conclusion']=='success'
print('R61 24 exact source pins and conditional evidence gates checked')
