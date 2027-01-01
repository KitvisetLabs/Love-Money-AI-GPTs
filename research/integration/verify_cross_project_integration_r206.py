import json,re,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r206.json').read_text());a=json.loads((p/'core_research_round_r206.json').read_text());b=json.loads((p/'special_research_round_r206.json').read_text())
assert d['schema_version']==2 and d['round']=='R206' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==44 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==48 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert len(s['rows'])==1248 and sum(x['result']=='accepted' for x in s['rows'])==64 and len(s['source_margins'])==96
assert d['independent_checks']['scm_null_tails']==[[[1,70],[1,16],[1,36]],[[1,70],[0,16],[0,36]]] and not s['actual_sensing'] and not s['actual_communication']
assert d['navigation']['actual_ci_tests']==3632 and d['r205_handoff_correction']['actual_guard_success']
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
print('R206 independent A11/B5, 44 exact current pointers, immutable prior 48, SCM null assignment scope and GitHub-first')
