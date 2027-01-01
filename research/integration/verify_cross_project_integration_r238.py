import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r238.json').read_text());a=json.loads((p/'core_research_round_r238.json').read_text());b=json.loads((p/'special_research_round_r238.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r236.json').read_text())['independent_checks'];r=old['case_radii'];assert len(r)==96
L={F(x['radii'][0]) for x in r}|{F(0)};U={F(x['radii'][1]) for x in r}|{F(0)};wide={x['i'] for x in r if abs(F(x['weight_endpoints'][0])-F(x['weight_endpoints'][1]))==F(3,5)}
def states(c1,c2,k):
    ss=set()
    for a in range(min(c1,k)+1):
        for b in range(min(48-c1,k-a)+1):
            for c in range(min(c2,k-a-b)+1):
                for d in range(min(48-c2,k-a-b-c)+1):ss.add((48-a-b+c+d,48+a+b-c-d,c1-a+c,c2+a-c))
    return ss
grid=[]
for a in L:
    for b in U:
        ids={x['i'] for x in r if F(x['radii'][0])<=a and F(x['radii'][1])<=b};c1=len(ids&wide);c2=len(ids-wide)
        grid.append((a,b,c1,c2,{k:states(c1,c2,k) for k in (0,2,4)}))
strict=lower=above=0
for q in z['band_profiles']:
    cl,cu=q['unit_costs'];k=q['move_cap'];f1,f2=map(F,q['floors']);possible=[];robust=[]
    for a,b,c1,c2,ss0 in grid:
        ss=ss0[k];ok={v for v in ss if F(v[2],v[0])>=f1 and F(v[3],v[1])>=f2};t=(cl*a+cu*b,-c1-c2,a,b,c1,c2,ss,ok)
        if ok:possible.append(t)
        if ok==ss:robust.append(t)
    P=min(possible,key=lambda v:v[:6]);Q=min(robust,key=lambda v:v[:6])
    for t,y in [(P,q['possible']),(Q,q['robust'])]:
        cost,_,a,b,c1,c2,ss,ok=t
        assert (cost,[a,b],[c1,c2],len(ss),len(ok),[min(v[0] for v in ss),max(v[0] for v in ss)],list(min(ok)))==(F(y['cost']),list(map(F,y['radii'])),y['nominal_counts'],y['state_count'],y['satisfying_state_count'],y['denominator1_range'],y['possible_witness'])
        assert [min(F(v[2],v[0]) for v in ss),min(F(v[3],v[1]) for v in ss)]==list(map(F,y['worst_rates']))
        m,n,o,d=y['possible_moves'];assert min(m,n,o,d)>=0 and sum([m,n,o,d])<=k and m<=c1 and n<=48-c1 and o<=c2 and d<=48-c2
        assert y['possible_witness']==[48-m-n+o+d,48+m+n-o-d,c1-m+o,c2+m-o]
    nom=next(F(v['minimum_budget']) for v in old['floor_profiles'] if v['partition']=='width' and v['unit_costs']==q['unit_costs'] and v['floor_label']==q['floor_label'])
    assert nom==F(q['nominal_budget']) and P[0]<=nom<=Q[0] and q['strict_budget_band']==(P[0]<Q[0]) and q['verified']
    strict+=P[0]<Q[0];lower+=P[0]<nom;above+=Q[0]>nom
assert len(z['band_profiles'])==105 and (strict,lower,above)==(30,30,0) and z['bands_mismatch']==0 and z['scm_frozen_margins_exact']
assert z['root_price_regions']==[3,4,10,10] and z['fiscal_scope_n']==[5,6] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1407,1409,4230)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3296,64,3232,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and not any(x['new_consent'] for x in n['KC']['independent_checks']) and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R238 105 exact unbalanced state bands, 30 gaps; distinct lanes')
