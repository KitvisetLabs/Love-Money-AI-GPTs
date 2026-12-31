import json,re,pathlib,math
p=pathlib.Path(__file__).with_name('cross_project_integration_r121.json')
d=json.loads(p.read_text())
assert d['round']=='R121' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==41 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert [x['id'] for x in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR'] and all(x['accepted_endpoint'] is None for x in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
s=d['scm']['actual_host'];assert s['training_pass']==2765 and s['training_scenarios']==4096 and s['independent_both_pass']==13825 and s['paired_scenarios']==65536 and s['measured_false_positive_rate'] is None and not any(s[k] for k in ('actual_sensing','actual_communication','entity_identified'))
a=d['water']['crop'];assert a['conditional_pangola_cycle_L_rai']==192000 and a['rice_AWD_L_rai']==[651752,672120] and a['actual_local_demand'] is None and d['water']['accepted'] is None
n,f,h=d['pangola']['entries'];assert n['accepted_atmospheric_origin_kg_ha'] is None and f['combined_yield'] is None and f['finished_fuel_yield'] is None and h['source_hay']['starch_kg'] is None and h['human_clearance'] is None
assert all(math.isclose(x['computed'],x['expected'],abs_tol=1e-9) if isinstance(x['computed'],(int,float)) else x['computed']==x['expected'] for x in d['independent_arithmetic'])
assert d['navigation']['actual_ci_tests']==2176 and d['model']['observed']['models']==364 and d['model']['observed']['code']==16 and not d['model']['authorization']
assert d['dataset']['screened']==65 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R121 structural integration and evidence boundaries; not empirical validation.')
