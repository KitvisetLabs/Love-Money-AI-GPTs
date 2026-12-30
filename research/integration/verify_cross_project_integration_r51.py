import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r51.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=75,full=65,abbreviated=10,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(384,386,1161,1138,0)
assert d['dataset']==dict(screened=53,complete_account_export=False,raw_publication=False,training_license=False)
assert all(x['accepted'] is None for x in d['water']); assert d['water'][3]['derived_upper_comparator_ratio']==1.5
assert all(x['same_exact_output'] for x in d['cap']['rows']) and [x['diagnostic_cap_fits'] for x in d['cap']['rows']]==[True,False,True,True] and not d['cap']['cap_enforced']
assert len(d['quote']['rows'])==11 and all(not x['real_quote_authorized'] for x in d['quote']['rows']) and d['quote']['rows'][2]['synthetic_total_minor'] is None
assert d['method']['cases'][1]['expect']['body_bytes']==0 and not d['method']['cases'][1]['expect']['observed']
assert d['kc']['actual'] is None and d['kc']['cases'][0]['expect']['total_high']==30
assert d['trust']['rows'][4]['conditional_rounding_change_interval']==[-10,-6] and d['trust']['actual_sampling_interval'] is None
print('R51 24 exact pins and scope controls checked; no actual promotion')
