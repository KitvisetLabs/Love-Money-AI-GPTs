import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r57.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=104,full=104,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(414,416,1251,1228,0)
assert d['dataset']['screened']==57 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][2]['actual_fraction'] is None and not d['water'][3]['paired_events'] and d['water'][4]['actual_paid_market_cost'] is None
assert len(d['replay']['rows'])==6 and d['replay']['ledger_rows']==4 and all(not x['real_permission'] for x in d['replay']['rows']) and not d['replay']['external_authority']
rows=d['dory']['rows'];assert len({x['synthetic_cache_key'] for x in rows if x['synthetic_cache_key']})==4 and len({x['naive_prompt_key'] for x in rows})==1 and all(not x['actual_device_eligible'] for x in rows)
assert all(not x['expect']['partial_observed'] for x in d['range_receipt']['cases'][1:])
assert d['kc']['actual'] is None and not d['kc']['cases'][0]['expect']['dimension_match'] and not d['kc']['cases'][1]['expect']['causal_claim']
s=d['institution']['synthetic'];assert s['aggregate_ratio_A']==s['aggregate_ratio_B']==1 and s['composition_absolute_deviation_A']==0 and s['composition_absolute_deviation_B']==.6 and s['actual_service_outcomes'] is None
print('R57 24 exact pins and distinct evidence scopes; no actual promotion')
