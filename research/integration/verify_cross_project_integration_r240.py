import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r240.json').read_text());a=json.loads((p/'core_research_round_r240.json').read_text());b=json.loads((p/'special_research_round_r240.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r239.json').read_text())['independent_checks']['band_profiles']
prev={};drops=rises=checks=0
for q in z['band_profiles']:
    c=q['unit_costs'];f=q['floor_label'];k=q['total_move_cap'];d=q['denominator_deviation_cap'];K=(tuple(c),f,k);P=F(q['possible']['cost']);R=F(q['robust']['cost']);assert 0<=d<=k and P<=R and q['verified']
    prior=prev.get(K);assert (d==0)==(prior is None)
    if prior:assert P<=prior[0]<=prior[1]<=R
    dp=bool(prior and P<prior[0]);dr=bool(prior and R>prior[1]);assert dp==q['strict_possible_drop'] and dr==q['strict_robust_rise'];drops+=dp;rises+=dr
    last=next(x for x in old if x['unit_costs']==c and x['floor_label']==f and x['total_move_cap']==k)
    if d==0:assert [P,R]==[F(last['balanced_possible']['cost']),F(last['balanced_robust']['cost'])]
    if d==k:assert [P,R]==[F(last['unbalanced_possible']['cost']),F(last['unbalanced_robust']['cost'])]
    n=int(d==0)+int(d==k);assert n==q['endpoint_checks'];checks+=n
    for k2 in ('possible','robust'):
        lo,hi=q[k2]['denominator1_range'];assert 48-d<=lo<=hi<=48+d and lo<=q[k2]['witness'][0]<=hi
    prev[K]=(P,R)
assert (len(z['band_profiles']),drops,rises,checks)==(315,11,0,210) and z['bands_mismatch']==0 and z['scm_frozen_margins_exact']
assert (z['root_slope_checks'],z['root_strict_drops'])==(138,23) and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1419,1421,4266)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3424,64,3360,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==11
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R240 315 nested cap policies and 210 endpoint matches; separate lanes')
