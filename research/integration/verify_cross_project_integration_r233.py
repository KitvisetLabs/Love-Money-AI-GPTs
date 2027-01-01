import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r233.json').read_text());a=json.loads((p/'core_research_round_r233.json').read_text());b=json.loads((p/'special_research_round_r233.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r232.json').read_text())['independent_checks']['scm_recovery_rows']
k=lambda x:json.dumps([x['pair'],x['direction_endpoints'],x['route'],x['weight_endpoints']])
m={k(x):x for x in old};hist={};saved=0
for x in z['asymmetric_rows']:
    y=m[k(x)];ds=[F(t['w'])-F(t['center']) for t in y['thresholds']]
    assert all(t['candidate_count']==1 for t in y['thresholds'])
    radii=[max([F(0)]+[-d for d in ds]),max([F(0)]+ds)]
    assert list(map(F,x['radii']))==radii==list(map(F,x['prior']))
    assert F(x['minimum_total_radius'])==sum(radii) and F(x['symmetric_total_radius'])==2*max(radii)
    saving=sum(radii)<2*max(radii);assert saving==x['strict_total_width_saving'];saved+=saving
    h=','.join(x['radii']);hist[h]=hist.get(h,0)+1
assert len(m)==len(z['asymmetric_rows'])==96 and saved==56 and hist==z['asymmetric_histogram'] and z['asymmetric_mismatch']==0 and z['scm_frozen_margins_exact']
assert [x['counts'][2]['feasible'] for x in z['root_scm_budgets']]==[0,3,5]
assert z['fiscal_scope_n']==[5,6] and z['pg_conditional_area']==76 and z['pg_conditional_t_year']==594.3275 and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1377,1379,4140)
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication']
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2976,64,2912,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict']==sum(x['strict'] for x in n['KC']['independent_checks'])==2 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R233 96 asymmetric profiles, 56 width savings; separate A/B and noncoercion scope')
