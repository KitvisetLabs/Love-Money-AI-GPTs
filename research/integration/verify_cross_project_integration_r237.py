import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r237.json').read_text());a=json.loads((p/'core_research_round_r237.json').read_text());b=json.loads((p/'special_research_round_r237.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r236.json').read_text())['independent_checks'];r=old['case_radii'];assert len(r)==96
L={F(x['radii'][0]) for x in r}|{F(0)};U={F(x['radii'][1]) for x in r}|{F(0)};wide={x['i'] for x in r if abs(F(x['weight_endpoints'][0])-F(x['weight_endpoints'][1]))==F(3,5)};assert len(wide)==48
strict=lower=above=0
for q in z['band_profiles']:
    cl,cu=q['unit_costs'];k=q['swap_cap'];w1,w2=q['required_counts'];possible=[];robust=[]
    assert [int(48*F(v)) for v in q['floors']]==[w1,w2]
    for a in L:
        for b in U:
            ids={x['i'] for x in r if F(x['radii'][0])<=a and F(x['radii'][1])<=b};c1=len(ids&wide);c2=len(ids-wide);shifts=set()
            for n in range(k+1):
                for i in range(max(0,n-(48-c1)),min(n,c1)+1):
                    for j in range(max(0,n-(48-c2)),min(n,c2)+1):shifts.add(j-i)
            ok={d for d in shifts if c1+d>=w1 and c2-d>=w2}
            t=(cl*a+cu*b,-len(ids),a,b,c1,c2,min(shifts),max(shifts),min(ok) if ok else 0,max(ok) if ok else 0)
            if ok:possible.append(t)
            if ok==shifts:robust.append(t)
    P,Q=min(possible),min(robust)
    for t,y in [(P,q['possible']),(Q,q['robust'])]:
        assert (t[0],list(t[2:4]),list(t[4:6]),list(t[6:8]),list(t[8:10]),[t[4]+t[6],t[5]-t[7]])==(F(y['cost']),list(map(F,y['radii'])),y['nominal_counts'],y['attainable_shift'],y['floor_satisfying_shift'],y['worst_counts'])
    nom=next(F(v['minimum_budget']) for v in old['floor_profiles'] if v['partition']=='width' and v['unit_costs']==q['unit_costs'] and v['floor_label']==q['floor_label'])
    assert nom==F(q['nominal_budget']) and P[0]<=nom<=Q[0] and q['strict_budget_band']==(P[0]<Q[0]) and q['verified']
    strict+=P[0]<Q[0];lower+=P[0]<nom;above+=Q[0]>nom
assert len(z['band_profiles'])==105 and (strict,lower,above)==(30,30,0) and z['bands_mismatch']==0 and z['scm_frozen_margins_exact']
assert [v['positive_crossing_count'] for v in z['root_crossings']]==[2,3,9,9] and z['fiscal_scope_n']==[5,6] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1401,1403,4212)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3232,64,3168,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['exact_replay']==sum(x['exact_replay'] for x in n['KC']['independent_checks'])==1 and not any(x['new_consent'] for x in n['KC']['independent_checks']) and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R237 compact evidence 105 exact balanced-swap bands, 30 gaps; distinct lanes')
