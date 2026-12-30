import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r64.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=145,full=145,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(449,451,1356,1333,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_field_yield'] is None and w[1]['actual_efficiency_denominator'] is None and w[2]['actual_independent_loss_measure'] is None and w[3]['actual_potability'] is None and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert v[1]['wide_bound_peak_bits']==17 and v[2]['wide_bound_peak_bits']==664 and v[2]['first_preoperation_denial_bound_bits']==131 and not v[2]['cap128_admitted'] and d['full_vector']['physical_memory_peak'] is None and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert g[0]['certified_id']=='b' and all(x['certified_id'] is None for x in g[1:]) and g[1]['bounds']==g[2]['bounds'] and d['gte']['model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['content_consistent'] and not d['range_receipt']['cases'][1]['expect']['expected_bytes']
assert d['kc']['actual'] is None and not d['kc']['cases'][2]['expect']['kc_efficacy']
s=d['cooperative']['synthetic'];assert s['conditional_capital_allocation']!=s['conditional_transaction_allocation'] and s['actual_surplus'] is None
print('R64 24 pinned scope checks passed')
