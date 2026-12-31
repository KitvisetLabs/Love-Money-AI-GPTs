import json,pathlib,re
root=pathlib.Path(__file__).parent
d=json.loads((root/'cross_project_integration_r152.json').read_text()); A=json.loads((root/'core_research_round_r152.json').read_text()); B=json.loads((root/'special_research_round_r152.json').read_text())
assert d['round']=='R152' and A==d['core_queue'] and B==d['special_queue'] and len(A['tracks'])==11 and len(B['tracks'])==5 and A['all_primary'] and B['all_primary']
assert len(d['pins'])==43 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
def keys(q): return {(p['repo'],p['path'],p['blob']) for x in q['tracks'] for p in x['source_pins']}
assert not (keys(A)&keys(B)) and all(x['accepted_endpoint'] is None for x in A['tracks']+B['tracks'])
assert len(d['independent_arithmetic'])==10 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm'];r=s['actual_host']['rows'];assert len(r)==96 and sum(x['some_weight_feasible'] for x in r)==59 and sum(x['all_declared_weights_feasible'] for x in r)==19 and sum(bool(x['certified_grid_gap_widths']) for x in r)==20 and s['objective']['independentMeasurementCount']==0 and s['actual_host']['actual_covariance'] is None and not s['actual_host']['actual_sensing'] and not s['actual_host']['actual_communication']
e=s['additional_counter_skew'];assert e['independent']['observations']==5440 and e['independent']['singletons']==2752 and e['pin']['blob']=='d677fe8cd33a4908c021d530f7f0cfceb9e8eeaa'
assert d['navigation']['actual_ci_tests']==2660 and d['navigation']['packets']==891 and [x['partition'] for x in d['water']['packets']]==['original_machine']*4+['special_applied_agriculture']*2 and all(x['accepted'] is None for x in d['water']['packets'])
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['prior_release_blobs_preserved']==25 and not d['dataset']['raw_publication']
assert d['lmh_peace_finance']['actual'] is None and d['lmh_peace_finance']['empirical_peace_effect'] is None and len(d['lmh_peace_finance']['synthetic_outcomes'])==3 and len(A['tracks'][-1]['sublanes'])==2
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R152 two queues, SCM finite grid union and added oracle, LMH R02 distinct; no physical or actual finance claim')
