import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r149.json').read_text())
assert d['round']=='R149' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==43 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR'] and all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==10 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; r=s['actual_host']['rows']
assert [[x['joint_budget'],x['compulsory_negative_B'],x['minimum_support'],x['marginal_tolerance'],x['joint_polygon_vertices'],len(x['weight_components'])] for x in r]==s['synthetic_joint_continuous']['actual'] and len(r)==30
assert sum(bool(x['joint_polygon_vertices']) for x in r)==24 and sum(len(x['weight_components'])==1 for x in r)==21 and sum(len(x['weight_components'])==2 for x in r)==3 and sum(x['gap_certified'] for x in r)==3 and s['synthetic_joint_continuous']['verified_root_score_brackets']==9
assert s['historical_extra_target_record']['pin']['blob']=='7b6766ddf36e3634f045858b7f1e2fd12f4c3046'
assert s['actual_host']['actual_covariance'] is None and s['actual_host']['actual_selection_rates'] is None and not s['actual_host']['actual_sensing'] and not s['actual_host']['actual_communication']
assert s['unknown_mix'] is None and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None and s['objective']['entityEvidence'] is None and s['objective']['communicationEvidence'] is None and not any(x['acceptedEvidence'] for x in s['objective']['checks']) and s['objective']['independentMeasurementCount']==0
assert d['water']['accepted'] is None and d['water']['crop']['local_marginal_service'] is None and d['navigation']['actual_ci_tests']==2606 and d['navigation']['packets']==873 and all(x['accepted'] is None for x in d['water']['packets'])
assert d['water']['prior_supplement']['round']=='R133' and not d['water']['prior_source_locator_correction']['source_packet_correction_pending'] and all(x['accepted'] is None for x in d['pangola']['entries'])
c=d['lkl_source_title_correction']; assert c['prior_failed_run']==52943004249 and c['evidence_unchanged'] and c['actual_root_title_check']['actual']==c['actual_root_title_check']['expected'] and len(c['verifiers'])==2
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['releases']==25 and d['dataset']['new_records']==0 and d['dataset']['prior_release_blobs_preserved']==25 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
g=d['owner_grass_flour_source_lead']; assert g['accepted'] is None and len(g['team'])==4 and g['owner_video'].startswith('https://youtu.be/') and any(p['blob']==g['current_followup_pin']['blob'] for p in d['pins']) and g['institutional_corroboration']['accepted'] is None
z=d['historical_r129_long_ci']; assert z['run']==52929546833 and z['all_jobs']==z['successful_jobs']==15 and not z['physical_hardware']
print('R149 exact structure, continuous joint covariance polygons, five priority deltas, historical corrections; no physical efficacy')
