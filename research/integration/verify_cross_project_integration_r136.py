import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r136.json').read_text())
assert d['round']=='R136' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==41 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR']
assert all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==8 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; assert [r['score_bounds'] for r in s['actual_host']['rows']]==s['synthetic_profile_covariance_band']['actual'] and s['actual_host']['actual_covariance'] is None and s['actual_host']['actual_selection_rates'] is None
assert s['unknown_mix'] is None and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None and s['objective']['entityEvidence'] is None and s['objective']['communicationEvidence'] is None and not any(x['accepted'] for x in s['objective']['receipts'])
assert d['water']['accepted'] is None and d['water']['crop']['local_aw_increment'] is None and d['navigation']['actual_ci_tests']==2405 and d['navigation']['packets']==806
assert d['water']['prior_supplement']['round']=='R133' and d['water']['source_locator_correction']['correct_locator'].startswith('Table4') and d['water']['source_locator_correction']['source_packet_correction_pending'] and all(x['accepted'] is None for x in d['pangola']['entries'])
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['releases']==25 and d['dataset']['new_records']==0 and d['dataset']['prior_release_blobs_preserved']==25 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R136 exact structure, five priority advances and profile covariance scope, no physical efficacy')
