import json,pathlib,re
root=pathlib.Path(__file__).parent
d=json.loads((root/'cross_project_integration_r150.json').read_text())
A=json.loads((root/'core_research_round_r150.json').read_text())
B=json.loads((root/'special_research_round_r150.json').read_text())
assert d['round']=='R150' and A==d['core_queue'] and B==d['special_queue'] and len(A['tracks'])==11 and len(B['tracks'])==5 and A['all_primary'] and B['all_primary']
assert len(d['pins'])==48 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert len(d['governance']['repos'])==11 and len({p['repo'] for p in d['governance']['repos']})==11 and d['governance']['no_double_credit']
def keys(q): return {(p['repo'],p['path'],p['blob']) for x in q['tracks'] for p in x['source_pins']}
assert not keys(A)&keys(B) and all(x['accepted_endpoint'] is None for x in A['tracks']+B['tracks'])
assert len(d['independent_arithmetic'])==10 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; r=s['actual_host']['rows']
assert len(r)==48 and sum(bool(x['joint_polygon_vertices']) for x in r)==36 and sum(bool(x['weight_components']) for x in r)==27 and sum(x['gap_certified'] for x in r)==6 and s['synthetic_compulsory_band']['verified_root_score_brackets']==21
assert s['historical_extra_target_record']['pin']['blob']=='7b6766ddf36e3634f045858b7f1e2fd12f4c3046'
assert s['actual_host']['actual_covariance'] is None and not s['actual_host']['actual_sensing'] and not s['actual_host']['actual_communication'] and s['objective']['independentMeasurementCount']==0
assert d['navigation']['actual_ci_tests']==2624 and d['navigation']['packets']==879 and all(x['accepted'] is None for x in d['water']['packets']) and all(x['accepted'] is None for x in d['pangola']['entries'])
assert [x['partition'] for x in d['water']['packets']]==['original_machine']*4+['special_applied_agriculture']*2
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['prior_release_blobs_preserved']==25 and not d['dataset']['raw_publication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
assert d['love_money_focus']['main_axis']=='World financial systems and monetary history' and d['owner_grass_flour_source_lead']['dish_specific_gate']['accepted'] is None
print('R150 independent original 11 and special 5 ledgers, 11 governance pins, no duplicate credit or empirical efficacy')
