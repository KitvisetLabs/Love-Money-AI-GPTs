import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r122.json').read_text())
assert d['round']=='R122' and d['research_owner']=='Kanutsanan Pongpanna'
assert len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR']
assert all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
assert d['scm']['synthetic_counts']['actual']==[13825,9527,6251,3997,2765] and not d['scm']['actual_sensing'] and not d['scm']['actual_communication'] and d['scm']['measured_false_positive_rate'] is None
assert d['water']['accepted'] is None and d['navigation']['actual_ci_tests']==2191
assert d['pangola']['entries'][0]['accepted_local_crop_retained_N'] is None and d['pangola']['entries'][1]['accepted_gasoline_diesel_mass'] is None and d['pangola']['entries'][2]['human_clearance'] is None
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==66 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R122 five substantive source deltas, exact pin structure and evidence boundaries; no physical validation')
