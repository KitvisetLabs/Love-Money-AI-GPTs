import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r141.json').read_text())
assert d['round']=='R141' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==41 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR'] and all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==10 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; r=s['actual_host']['rows']; keys=('support_feasible','some_weight_can_satisfy','every_weight_has_feasible_joint','every_admitted_joint_satisfies','lower_feasible_boundary_bracket','upper_feasible_weight','selected_score_conservative_outer_bounds','selected_score_exact_if_marginal_zero')
assert [[x[k] for k in keys] for x in r]==s['synthetic_marginal_tolerance']['actual'] and len(r)==45 and [sum(x[k] for x in r) for k in keys[:4]]==[25,23,19,5]
assert s['actual_host']['actual_covariance'] is None and s['actual_host']['actual_selection_rates'] is None and s['actual_host']['bracket_bisections']==20 and not s['actual_host']['actual_sensing'] and not s['actual_host']['actual_communication']
assert s['unknown_mix'] is None and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None and s['objective']['entityEvidence'] is None and s['objective']['communicationEvidence'] is None and not s['objective']['acceptedEvidence'] and s['objective']['independentMeasurementCount']==0
assert d['water']['accepted'] is None and d['water']['crop']['local_marginal_service'] is None and d['navigation']['actual_ci_tests']==2480 and d['navigation']['packets']==831 and all(x['accepted'] is None for x in d['water']['packets'])
assert d['water']['prior_supplement']['round']=='R133' and not d['water']['prior_source_locator_correction']['source_packet_correction_pending'] and all(x['accepted'] is None for x in d['pangola']['entries'])
c=d['lkl_source_title_correction']; assert c['prior_failed_run']==52943004249 and c['evidence_unchanged'] and c['actual_root_title_check']['actual']==c['actual_root_title_check']['expected'] and len(c['verifiers'])==2
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['releases']==25 and d['dataset']['new_records']==0 and d['dataset']['prior_release_blobs_preserved']==25 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R141 exact structure, quantifier controls, five priority deltas and historical corrections; no physical efficacy')
