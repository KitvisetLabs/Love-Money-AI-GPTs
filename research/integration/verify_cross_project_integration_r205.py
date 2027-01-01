import json,re,pathlib
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r205.json').read_text());a=json.loads((p/'core_research_round_r205.json').read_text());b=json.loads((p/'special_research_round_r205.json').read_text())
assert d['schema_version']==2 and d['round']=='R205' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==45 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==120 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert len(s['rows'])==1184 and sum(x['result']=='accepted' for x in s['rows'])==64 and len(s['source_margins'])==96
assert d['independent_checks']['scm_null_tails']==[[1,70],[1,16],[9,256]] and not s['actual_sensing'] and not s['actual_communication']
assert d['navigation']['actual_ci_tests']==3614 and d['aw_metadata_correction']['success']
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
print('R205 independent A11/B5, 45 exact current pointers, immutable prior 120, SCM null assignment scope and GitHub-first')
