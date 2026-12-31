import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r127.json').read_text())
assert d['round']=='R127' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==41 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR']
assert all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==8 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; assert [[r['weighted_num'],r['weighted_den']] for r in s['actual_host']['rows']]==s['synthetic_block_bias']['actual'] and s['declared_grid_bound']==[.0625,.75] and s['fair_only']==[.25,.5] and not s['objective']['orientationUnknownAccepted'] and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['water']['accepted'] is None and d['navigation']['actual_ci_tests']==2266 and d['navigation']['packets']==760
assert d['pangola']['entries'][0]['accepted_atmospheric_crop_N'] is None and d['pangola']['entries'][1]['actual_qualified_fuel'] is None and d['pangola']['entries'][2]['human_clearance'] is None
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==69 and d['dataset']['releases']==20 and d['dataset']['prior_release_blobs_preserved']==19 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R127 exact structures and five separate evidence deltas; no empirical deployment')
