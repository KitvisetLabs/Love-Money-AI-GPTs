import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r234.json').read_text());a=json.loads((p/'core_research_round_r234.json').read_text());b=json.loads((p/'special_research_round_r234.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];r=z['shared_case_radii'];old=json.loads((p/'cross_project_integration_r233.json').read_text())['independent_checks']['asymmetric_rows']
assert len(r)==len(old)==96 and all(q['radii']==q['prior']==v['radii'] for q,v in zip(r,old))
checks=0
for q in z['shared_profiles']:
    cohort=q['cohort'];cases=[(x['i'],tuple(map(F,x['radii']))) for x in r if cohort=='all' or (abs(F(x['weight_endpoints'][0])-F(x['weight_endpoints'][1]))==(F(3,5) if cohort=='wide' else F(1,5)))]
    L={F(0)}|{v[0] for _,v in cases};U={F(0)}|{v[1] for _,v in cases};cl,cu=q['unit_costs']
    grid=[(cl*a+cu*b,a,b,[i for i,(x,y) in cases if x<=a and y<=b]) for a in L for b in U]
    assert len(cases)==q['case_count'] and len(grid)==q['candidate_count']
    c,a,b,ids=min(x for x in grid if len(x[3])==len(cases))
    assert c==F(q['full_recovery_cost']) and [a,b]==list(map(F,q['full_recovery_radii']))
    for t in q['budget_results']:
        g=[x for x in grid if x[0]<=F(t['budget'])];m=max(len(x[3]) for x in g);win=[x for x in g if len(x[3])==m];cost,a,b,ids=min(win)
        assert (m,cost,[a,b],ids,len(win))==(t['maximum_covered'],F(t['minimum_cost_for_max']),list(map(F,t['radii'])),t['covered_indices'],t['tied_max_candidates']) and t['verified'];checks+=1
assert checks==150 and len(z['shared_profiles'])==15 and z['shared_budget_mismatch']==0 and z['prior_asymmetry_exact'] and z['scm_frozen_margins_exact']
assert z['fiscal_scope_n']==[5,6] and z['pg_conditional_mean_days']==51 and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1383,1385,4158)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3040,64,2976,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R234 exact 150 shared budget outcomes, separate A/B and noncoercion')
