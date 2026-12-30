import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r65.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=150,full=150,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(454,456,1371,1348,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_area_basis'] is None and w[1]['actual_collected_rate_ratio'] is None and w[2]['actual_temporal_migration'] is None and w[3]['actual_potability'] is None and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert [x['denial_stage'] for x in v]==[None,None,'decode','decode','residual'] and v[2]['cap128_max_attempted_bound_bits']==1075 and v[4]['cap128_max_attempted_bound_bits']==136 and d['full_vector']['physical_memory_peak'] is None and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'];assert [x['certified_id'] for x in g]==['b',None,None,'b',None,None] and g[1]['signed_squared_cosine_interval']==g[2]['signed_squared_cosine_interval'] and d['gte']['model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['digest_match'] and not d['range_receipt']['cases'][1]['expect']['eligible']
assert d['kc']['actual_site'] is None and d['kc']['peace_efficacy'] is None
s=d['event_scope']['synthetic'];assert s['actual_causal_effect'] is None and s['raw_A']==[91,110] and s['raw_B']==[39,120]
print('R65 24 pinned scope checks passed')
