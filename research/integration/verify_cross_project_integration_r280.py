import json,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r280.json').read_text());a=json.loads((p/'core_research_round_r280.json').read_text());b=json.loads((p/'special_research_round_r280.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];rows=[];checks=0
for N in range(1,41):
    masks={k:{i for i,(lo,hi) in enumerate(intervals) if lo<F(k,N)<hi} for k in range(1,N)}
    for K in range(1,4):
        best=-1;nums=[]
        for ks in combinations(range(1,N),K):
            checks+=1;v=len(set().union(*(masks[k] for k in ks)))
            if v>best:best=v;nums=list(ks)
        rows.append(dict(N=N,K=K,max_coverage=max(best,0),numerators=nums))
assert rows==z['rows'] and len(rows)==120 and checks==z['triples_pairs_single_checks']==102050;targets=[]
for target in range(1,16):
    frontier=[dict(N=t['N'],K=t['K'],coverage=t['max_coverage'],numerators=t['numerators']) for t in rows if t['max_coverage']>=target and not any(v['max_coverage']>=target and v['N']<=t['N'] and v['K']<=t['K'] and (v['N']<t['N'] or v['K']<t['K']) for v in rows)];targets.append(dict(target=target,frontier=frontier))
assert targets==z['targets'] and sum(len(t['frontier']) for t in targets)==z['frontier_points']==18
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5984,64,5920,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1659,1661,4986);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_grid_cardinality_coverage_frontier'];assert all(raw[k]==z[k] for k in raw)
print('R280 120 exact restricted grid/cardinality profiles 102050 checks18 frontiers')
