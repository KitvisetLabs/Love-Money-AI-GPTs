import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r58.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=110,full=110,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(419,421,1266,1243,0)
assert d['dataset']['screened']==57 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==0
assert all(x['accepted'] is None for x in d['water']) and d['water'][2]['actual_array_output'] is None and not d['water'][3]['paired_events'] and d['water'][4]['actual_full_energy'] is None
assert len(d['replay']['rows'])==4 and d['replay']['ledger_rows']==4 and all(not x['real_permission'] and x['stale_denied'] for x in d['replay']['rows']) and not d['replay']['power_loss_tested']
assert all(x['prior_plan_key_same'] and x['changed_bytes_with_old_pin_denied'] and not x['real_cache_authorized'] for x in d['dory']['rows']) and d['dory']['actual_model_inference']==0
assert d['range_receipt']['cases'][1]['expect']['timeout'] and not d['range_receipt']['cases'][1]['expect']['partial_observed']
assert d['kc']['actual'] is None and d['kc']['cases'][-1]['expect']['harm_hold'] and d['kc']['cases'][-1]['expect']['endpoint_n'] is None
assert d['edict']['dataset_audit']['new_records']==0 and d['edict']['synthetic']['actual_paid_amount'] is None and d['edict']['synthetic']['actual_concord'] is None
print('R58 24 exact source pins and research boundaries checked')
