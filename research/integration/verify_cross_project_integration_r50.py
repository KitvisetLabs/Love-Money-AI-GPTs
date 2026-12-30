import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r50.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=64,full=61,abbreviated=3,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert d['navigation']==dict(packets=379,records=381,paths=1146,actual_ci_tests=1123,fail=0)
assert d['dataset']==dict(screened=52,complete_account_export=False,raw_publication=False,training_license=False)
assert all(x['accepted'] is None for x in d['water']) and d['water'][4]['derived_outdoor_accepted_USD_L']>d['water'][4]['derived_gross_indoor_USD_L']
assert [x['diagnostic_cap_fits']['streamed'] for x in d['cap']['rows']]==[True,False,False] and all(x['same_output'] for x in d['cap']['rows']) and not d['cap']['cap_enforced']
assert sum(x['synthetic_value'] is not None for x in d['selector']['rows'])==3 and all(not x['real_answer_authorized'] for x in d['selector']['rows'])
assert [x['expect']['route_match'] for x in d['route']['cases']]==[True,False,False] and all(not x['expect']['authority'] for x in d['route']['cases'])
assert d['kc']['actual'] is None and d['kc']['cases'][0]['expect']['conditional_high_pct']==18
assert d['trust']['balanced_18']['financial_concern']['gap']==[18,18,18] and d['trust']['balanced_18']['age']['gap_older_minus_young']==[10,4,2] and d['trust']['actual_causal_effect'] is None
print('R50 24 exact pins and scope counterexamples checked; no actual promotion')
