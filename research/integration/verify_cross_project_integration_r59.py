import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r59.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=117,full=117,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(424,426,1281,1258,0)
assert d['dataset']['screened']==57 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==0 and d['dataset']['current_pass']['continued_cursor_queries']==7
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['actual_number_days'] is None and d['water'][2]['actual_matched_hours'] is None and all(x is None for x in d['water'][3]['actual_independent_results']) and d['water'][4]['actual_LCOW'] is None
assert len(d['replay']['rows'])==2 and all(x['retained_witness_detects_rollback'] and x['co_rollback_allows_new'] and not x['real_permission'] for x in d['replay']['rows']) and not d['replay']['protected_witness']
assert sum(x['synthetic_value_eligible'] for x in d['dory']['rows'])==2 and not any(x['actual_cache_authorized'] for x in d['dory']['rows'])
assert d['range_receipt']['cases'][1]['expect']['status']==416 and not d['range_receipt']['cases'][1]['expect']['partial_observed']
assert d['kc']['actual'] is None and all(x['expect']['prediction_spans_zero'] and not x['expect']['kc_efficacy'] for x in d['kc']['cases'][1:])
s=d['regional']['synthetic'];assert d['regional']['dataset_audit']['new_records']==0 and F(s['local_value_added_total'])+F(s['import_input_total'])==s['net_final_demand'] and s['actual_employment'] is None
print('R59 24 exact source pins and research boundaries checked')
