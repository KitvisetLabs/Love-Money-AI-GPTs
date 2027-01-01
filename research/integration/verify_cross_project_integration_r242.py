import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r242.json').read_text());a=json.loads((p/'core_research_round_r242.json').read_text());b=json.loads((p/'special_research_round_r242.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r241.json').read_text())['independent_checks']['band_profiles']
K=lambda x:(tuple(x['unit_costs']),x['floor_label'],x['total_move_cap'])
prior={(K(x),x['down_cap'],x['up_cap']):(F(x['possible']),F(x['robust'])) for x in old};G={};ep=sp=sr=0
for q in z['band_profiles']:
    k=K(q);d,u=q['down_cap'],q['up_cap'];P,R=F(q['possible']),F(q['robust']);np,nr=prior[k,d,u]
    assert (np,nr)==tuple(map(F,q['net_costs'])) and np<=P<=R<=nr and q['verified']
    for c in [(d-1,u),(d,u-1)]:
        if c in G.get(k,{}):
            a,b=G[k][c];assert P<=a<=b<=R
    G.setdefault(k,{})[d,u]=(P,R)
    assert q['endpoint_check']==(d==u==k[2])
    if q['endpoint_check']:assert (P,R)==(np,nr);ep+=1
    assert q['strict_possible_rise']==(P>np) and q['strict_robust_drop']==(R<nr);sp+=P>np;sr+=R<nr
nonzero=multi=0
for q in z['certificates']:
    k=K(q);g=G[k];i=0 if q['mode']=='possible' else 1;target=g[k[2],k[2]][i];ok={x for x,v in g.items() if v[i]==target};mi=sorted(x for x in ok if not any(y!=x and y[0]<=x[0] and y[1]<=x[1] for y in ok))
    assert F(q['target'])==target and [list(x) for x in mi]==q['minimal_caps'] and q['verified']
    nonzero+=any(a or b for a,b in mi);multi+=len(mi)>1
assert (len(z['band_profiles']),ep,sp,sr,len(z['certificates']),nonzero,multi)==(1225,105,90,0,210,30,19) and z['bands_mismatch']==z['certificate_mismatch']==0 and z['scm_frozen_margins_exact']
assert z['root_expected_timing_strict']==15 and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1431,1433,4302)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3552,64,3488,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R242 gross/net 1225 profiles,105 endpoints,210 exact certificates')
