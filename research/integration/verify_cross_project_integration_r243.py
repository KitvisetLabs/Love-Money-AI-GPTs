import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r243.json').read_text());a=json.loads((p/'core_research_round_r243.json').read_text());b=json.loads((p/'special_research_round_r243.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];cache={};strict=zero=lost=0
for q in z['cardinality_profiles']:
    c1,c2=q['nominal_counts'];k=q['total_move_cap'];dl,du=q['down_cap'],q['up_cap'];K=(c1,c2,k)
    if K not in cache:
        paths={}
        for a in range(min(c1,k)+1):
            for b in range(min(48-c1,k-a)+1):
                for c in range(min(c2,k-a-b)+1):
                    for d in range(min(48-c2,k-a-b-c)+1):
                        v=(48-a-b+c+d,48+a+b-c-d,c1-a+c,c2+a-c);paths.setdefault(v,[]).append((a,b,c,d))
        cache[K]=paths
    paths=cache[K];net={v for v in paths if -dl<=v[0]-48<=du};gross={v for v in paths if any(a+b<=dl and c+d<=du for a,b,c,d in paths[v])};L=net-gross
    assert len(net)==q['net_states'] and len(gross)==q['gross_states'] and len(L)==q['lost_states'] and q['same_support']==(not L) and q['verified']
    def minima(v):
        dn=v[0]-48;dc=v[2]-c1;df=dn-dc
        return max(-dc,0)+max(-df,0),max(dc,0)+max(df,0)
    assert gross=={v for v in paths if minima(v)[0]<=dl and minima(v)[1]<=du}
    assert q['zero_net_lost']==sum(v[0]==48 for v in L) and q['largest_minimum_cancelling_pairs']==max((min(minima(v)) for v in L),default=0)
    if L:
        w=q['witness'];v=min(L);assert list(v)==w['state'] and list(minima(v))==w['minimal_gross'] and tuple(w['path']) in paths[v]
    else:assert q['witness'] is None
    strict+=bool(L);zero+=q['zero_net_lost']>0;lost+=len(L)
assert (len(z['cardinality_profiles']),strict,zero,lost,sum(len(x) for x in cache.values()))==(315,208,168,780,395) and z['cardinality_mismatch']==0 and z['scm_frozen_margins_exact']
assert (z['root_probability_regions'],z['root_continuity'])==(10,54) and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1437,1439,4320)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3616,64,3552,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==2 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R243 exact 315 state support/cancellation rows and 395 state minima')
