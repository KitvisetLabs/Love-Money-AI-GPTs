import json,re,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r208.json').read_text());a=json.loads((p/'core_research_round_r208.json').read_text());b=json.loads((p/'special_research_round_r208.json').read_text())
assert d['schema_version']==2 and d['round']=='R208' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==48 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(1376,64,1312,96)
assert d['independent_checks']['scm_shared_counts']==[[70,1,1,1,1],[16,1,1,1,1],[36,1,1,1,1],[256,9,9,9,9],[70,1,5,1,5],[16,1,2,1,2],[36,1,3,1,3],[256,9,9,2,16],[70,1,1,0,2],[16,1,1,0,2],[36,1,1,0,2],[256,9,9,2,16]]
assert d['independent_checks']['scm_shared_count_match'] and d['independent_checks']['scm_frozen_margins_exact']
assert d['independent_checks']['scm_theory_contrast']==[[1,4],[0,1]] and d['independent_checks']['scm_pali_exact_source']['blob']=='6da2874dbff8b33d882ed2c6ee535b9e0a254b99'
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3668
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['lkl_initial_failure']['corrected_run']==53106799465 and d['lkl_initial_failure']['run']==53106364740
print('R208 48 current pins, 46 prior exact, independent A11/B5, SCM shared null and direct Pali scope')
