import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r241.json').read_text());a=json.loads((p/'core_research_round_r241.json').read_text());b=json.loads((p/'special_research_round_r241.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r240.json').read_text())['independent_checks']['band_profiles']
K=lambda x:(tuple(x['unit_costs']),x['floor_label'],x['total_move_cap'])
prior={(K(x),x['denominator_deviation_cap']):(F(x['possible']['cost']),F(x['robust']['cost'])) for x in old}
G={};diag=0
for q in z['band_profiles']:
    k=K(q);d,u=q['down_cap'],q['up_cap'];P,R=F(q['possible']),F(q['robust'])
    assert 0<=d<=k[2] and 0<=u<=k[2] and P<=R and q['verified']
    for c in [(d-1,u),(d,u-1)]:
        if c in G.get(k,{}):
            a,b=G[k][c];assert P<=a<=b<=R
    G.setdefault(k,{})[d,u]=(P,R)
    assert q['diagonal_check']==(d==u)
    if d==u:assert prior[k,d]==(P,R);diag+=1
nonzero=0
for q in z['certificates']:
    k=K(q);g=G[k];i=0 if q['mode']=='possible' else 1;target=g[k[2],k[2]][i];ok={x for x,v in g.items() if v[i]==target};minimal=sorted(x for x in ok if not any(y!=x and y[0]<=x[0] and y[1]<=x[1] for y in ok))
    assert F(q['target'])==target and [list(x) for x in minimal]==q['minimal_caps'] and q['verified']
    nonzero+=any(a or b for a,b in minimal)
assert (len(z['band_profiles']),diag,len(z['certificates']),nonzero)==(1225,315,210,11) and z['bands_mismatch']==z['certificate_mismatch']==0 and z['scm_frozen_margins_exact']
assert z['root_strict_timing']==[True]*5+[False] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1425,1427,4284)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3488,64,3424,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R241 exact 1225 compact asymmetric costs,315 diagonal,210 certificates')
