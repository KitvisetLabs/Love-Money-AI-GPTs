import json,re,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r210.json').read_text());a=json.loads((p/'core_research_round_r210.json').read_text());b=json.loads((p/'special_research_round_r210.json').read_text())
assert d['schema_version']==2 and d['round']=='R210' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(1504,64,1440,96)
z=d['independent_checks'];assert z['scm_missing_tie_counts']==[[70,1,5,1],[16,1,2,1],[36,1,3,1],[256,2,16,2],[70,0,8,2],[16,0,2,2],[36,0,4,2],[256,0,28,4]]
assert z['scm_missing_tie_match'] and z['scm_frozen_margins_exact'] and z['scm_theory_field']==[0,2,-2] and z['lm_republished_recorded_cells']==136
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3704
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R210 A11/B5 independent, 46 current and 46 prior pins, missing/tie sensitivity and field-scope theory')
