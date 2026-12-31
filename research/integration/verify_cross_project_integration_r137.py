import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r137.json').read_text())
assert d['round']=='R137' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==43 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR'] and all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==9 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; assert [[r['joint_feasible'],r['support_feasible'],*r['score_bounds']] for r in s['actual_host']['rows']]==s['synthetic_signed_covariance']['actual'] and s['actual_host']['actual_covariance'] is None and s['actual_host']['actual_selection_rates'] is None
assert s['unknown_mix'] is None and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None and s['objective']['entityEvidence'] is None and s['objective']['communicationEvidence'] is None and not any(x['acceptedEvidence'] for x in s['objective']['tested'])
assert d['water']['accepted'] is None and d['water']['crop']['local_marginal_AWG_service'] is None and d['navigation']['actual_ci_tests']==2420 and d['navigation']['packets']==811
c=d['water']['source_locator_correction']; assert d['water']['prior_supplement']['round']=='R133' and c['correct_locator'].startswith('Table4') and not c['source_packet_correction_pending'] and c['numeric_data_unchanged'] and c['changed_machine_fields']==['publisher'] and c['final_ci_success'] and all(x['accepted'] is None for x in d['pangola']['entries'])
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['releases']==25 and d['dataset']['new_records']==0 and d['dataset']['prior_release_blobs_preserved']==25 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R137 exact structure, five priority advances and corrected locator scope, no physical efficacy')
