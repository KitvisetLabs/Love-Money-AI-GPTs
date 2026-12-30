import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r63.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=139,full=139,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(444,446,1341,1318,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_field_area_yield'] is None and w[1]['actual_peak_min_coincidence'] is None and w[2]['actual_collected_retention'] is None and w[3]['actual_potability'] is None and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert v[1]['max_observed_rational_component_bits']==12 and v[2]['max_observed_rational_component_bits']==663 and not v[2]['cap128_admitted'] and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert g[0]['top1_certified'] and all(not x['top1_certified'] for x in g[1:]) and not d['gte']['actual_miracl_benchmark']
assert d['range_receipt']['cases'][1]['expect']['partial_verified'] and not d['range_receipt']['cases'][1]['expect']['full_verified']
assert d['kc']['actual'] is None and not d['kc']['cases'][2]['expect']['kc_efficacy']
s=d['reserves']['synthetic'];assert s['free_reserves']==20 and s['actual_fund_reserves'] is None
print('R63 24 pinned scope checks passed')
