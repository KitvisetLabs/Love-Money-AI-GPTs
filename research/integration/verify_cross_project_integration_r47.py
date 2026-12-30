import json,re,math
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r47.json').read_text(encoding='utf-8'))
p=d['pins'];assert len(p)==22 and len({x['repo'] for x in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in p)
assert all(y['conclusion']=='success' for x in p[:20] for y in x['ci'])
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
n=d['navigation'];assert (n['packets'],n['records'],n['paths'],n['actual_ci_tests'],n['fail'])==(364,366,1101,1078,0)
w=d['water'];f=w['braid'];assert f['best_frame']['volume_ml']>f['best_cover']['volume_ml'] and f['best_frame']['cover_flux']<f['best_cover']['cover_flux'] and f['best_frame']['cover']==f['same_cover_comparator']['cover'] and math.isclose(f['derived']['frame_area_m2'],.05)
t=w['tec'];assert t['abstract_measured_W']>t['highlight_power_upper_W'] and math.isclose(t['derived']['conditional_day_kWh'],1.2144) and t['actual_calendar_day_L'] is None
r=w['radiative'];assert r['annual_gain_pct'][1]>r['annual_gain_pct'][0] and r['derived']['synthetic_enhanced_L'][1]<r['derived']['synthetic_enhanced_L'][0]
q=w['quality'];assert q['derived']['conditional_organic_residual_mg_L']==[.01,1] and q['actual_viable_count'] is None
c=w['cost'];assert c['derived']['synthetic_cost_per_accepted_ratio_equal']<1<c['derived']['synthetic_cost_per_accepted_ratio_80'] and all(x['accepted'] is None for x in w.values())
u=d['streamed'];assert sum(x['adverse_rejected'] for x in u['rows'])==12 and all(x['largest_parser_read']==16 and x['saved_moment_sets']==16 and x['same_selected_output'] and x['streamed_route_traced_peak']<x['packed_route_traced_peak'] for x in u['rows']) and u['fixture_buffers_retained_outside_trace'] and u['physical_memory_peak'] is None and u['qpu_runs']==0
t=d['thai'];assert len(t['rows'])==7 and sum(x['value'] is not None for x in t['rows'])==1 and all(not x['real_answer_authorized'] for x in t['rows'])
g=d['qgr']['points'];assert min(x['W'] for x in g)==36<min(g[0]['W'],g[-1]['W']) and all(x['D']>0 and x['shiftedHankel']>=1 for x in g)
c=d['cp']['results'];assert [x['epsilon'] for x in c]==[.1,.25,.5] and all(x['tested']==8568 and x['witness'] is None for x in c[:2]) and c[2]['witness'] is not None
a=d['aisu'];assert a['actual'] is None and [x['expect']['reads'] for x in a['cases']]==[1,0,0,0,1] and a['cases'][-1]['expect']['incomplete'] and not a['cases'][-1]['expect']['observed'] and all(not x['expect']['authority'] for x in a['cases'])
k=d['kc'];assert k['actual'] is None and sum(k['cases'][0]['building_counts'])==808 and k['cases'][0]['class_a']/808==.25 and all(x['expect']['peace'] is None for x in k['cases'])
g=d['pg'];assert math.isclose(g['installed_area']*g['rate'],174262) and math.isclose(g['modeled_volume']/g['model_height']*g['rate'],173745) and math.isclose(g['installed_area']*g['model_height']*.9/g['volume_per_tonne'],73.11692307692308) and g['actual_usable_capacity'] is None
a=d['events'];assert len(a['actual'])==7 and all(x['physical_settlement'] is None for c in a['actual'] for x in c['actual']) and a['boundary']['cross_unit_total'] is None and not a['boundary']['held_out_claim']
s=d['dataset'];assert sum(s['previous'])+s['added']==s['combined']==50 and not s['coverage']['complete_account_export']
r=d['registry'];assert r['snapshot_equal'] and (r['entries'],r['full'],r['abbreviated'])==(55,43,12) and len(r['new_rows'])==5 and all(x['admission']=='research-reference-only' and len(x['revision'])==40 for x in r['new_rows']) and r['actual_inference']==0
print('R47: 22 exact pins across 11 repositories; typed evidence, conditional controls and 50 screened records.')
