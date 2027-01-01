import json,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r278.json').read_text());a=json.loads((p/'core_research_round_r278.json').read_text());b=json.loads((p/'special_research_round_r278.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];old=json.loads((p/'cross_project_integration_r277.json').read_text())['independent_checks'];cells=json.loads((p/'cross_project_integration_r276.json').read_text())['independent_checks']['cells'];selected=[tuple(map(F,t['open_interval'])) for t in cells if t['witness'] in old['optimal_covers'][0]['weights']];assert len(selected)==3;direct=[];scan=[]
for N in range(1,23):
    masks={k:{i for i,(lo,hi) in enumerate(intervals) if lo<F(k,N)<hi} for k in range(1,N)};checked=0;maxcov=0;full=[]
    for ks in combinations(range(1,N),3):
        checked+=1;v=set().union(*(masks[k] for k in ks));maxcov=max(maxcov,len(v))
        if len(v)==15:full.append(list(ks))
    direct.append(dict(N=N,triples_checked=checked,max_coverage=maxcov,full_covers=full));scan.append(dict(N=N,full_cell_triples=int(all(F(lo.numerator*N//lo.denominator+1,N)<hi for lo,hi in selected))))
assert direct==z['direct'] and scan==z['scan'] and sum(t['triples_checked'] for t in direct)==7315 and z['minimum_common_N']==22 and z['weights']==[str(F(k,22)) for k in [2,7,13]];assert all(not t['full_covers'] for t in direct[:-1]) and direct[-1]['full_covers']==[[2,7,13]] and z['analytic_width_upper']==40
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5856,64,5792,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1647,1649,4950);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_three_weight_common_grid'];assert all(raw[k]==z[k] for k in raw)
print('R278 minimum common three weight grid22, 7315 exact triples, unique witness')
