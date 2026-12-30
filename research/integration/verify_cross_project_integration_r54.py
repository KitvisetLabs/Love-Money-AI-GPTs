import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r54.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=86,full=86,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(399,401,1206,1183,0)
assert d['dataset']['screened']==54 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['short_events']==8 and d['water'][3]['actual_cause'] is None and d['water'][4]['actual_LCOW'] is None
assert len(d['replication']['rows'])==2 and all(x['prior_observation_match'] for x in d['replication']['rows']) and sum(x['scope_and_input_negatives'] for x in d['replication']['rows'])==12 and d['replication']['archive_tamper_denied'] and not d['replication']['external_authority']
assert len(d['quote']['rows'])==9 and sum(x['strict_total_minor'] is not None for x in d['quote']['rows'])==3 and all(not x['real_quote_authorized'] for x in d['quote']['rows'])
assert not d['range_receipt']['cases'][1]['expect']['synthetic_consistency'] and not d['range_receipt']['cases'][2]['expect']['synthetic_consistency']
assert d['kc']['actual'] is None and not d['kc']['cases'][0]['expect']['matched_months'] and not d['kc']['cases'][-1]['expect']['additional_randomized']
assert d['communication']['record']=='CTX9-001' and d['communication']['actual_human_review'] is None and d['communication']['actual_model_runs']==0 and not d['communication']['operational_authority']
print('R54 24 exact pins and evidence scopes checked; no actual promotion')
