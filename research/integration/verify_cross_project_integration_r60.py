import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r60.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=123,full=123,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(429,431,1296,1273,0)
assert d['dataset']['screened']==57 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==0 and d['dataset']['current_pass']['continued_cursor_queries']==7
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['actual_complete_anova_scope'] is None and d['water'][2]['actual_low_row_uncertainty'] is None and d['water'][3]['unquantified_value'] is None and d['water'][4]['actual_accepted_LCOW'] is None
assert len(d['full_vector']['rows'])==2 and all(x['same_selected_receipt'] and not x['full_vector_controls'][1]['canonical_residual_1e3_pass'] for x in d['full_vector']['rows']) and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte'];assert len(g['rows'])==6 and sum(x['prior_axis_accepted'] for x in g['rows'])==2 and all(x['correct_rows']==x['batch'] and x['correct_width']==x['requested_width'] and x['stable_passage_ids'] for x in g['rows'])
assert sum(x['wrong_id_zero_nonfinite_denied'] for x in g['rows'])==18 and not g['external_metadata']['local_benchmark_ran'] and g['actual_model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['full_bytes'] and not d['range_receipt']['cases'][1]['expect']['partial_scope']
assert d['kc']['actual'] is None and d['kc']['cases'][-1]['expect']['overall_crime_change'] is None and not d['kc']['cases'][-1]['expect']['kc_efficacy']
s=d['material']['synthetic'];assert d['material']['dataset_audit']['new_records']==0 and s['conditional_outputs']==[45,54,72] and s['actual_material_qualification'] is None
print('R60 24 exact pins and evidence boundaries checked; no actual promotion')
