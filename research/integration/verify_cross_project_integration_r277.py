import json,sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r277.json').read_text());a=json.loads((p/'core_research_round_r277.json').read_text());b=json.loads((p/'special_research_round_r277.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r276.json').read_text())['independent_checks'];cells=[t for t in old['cells'] if t['indices']];assert len(cells)==15;checks=[];covers=[]
for k in range(1,4):
    combos=0;maximum=0;full=0
    for selection in combinations(cells,k):
        combos+=1;c=set().union(*(set(t['indices']) for t in selection));maximum=max(maximum,len(c))
        if len(c)==15:full+=1;covers.append(dict(weights=[t['witness'] for t in selection],coverage=[t['indices'] for t in selection]))
    checks.append(dict(k=k,combos=combos,max_coverage=maximum,full_covers=full))
assert checks==z['checks'] and covers==z['optimal_covers'] and z['minimum_distinct_weights']==3;assert [t['max_coverage'] for t in checks]==[7,11,15];intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];di=z['disjoint_interval_indices'];assert len(di)==3 and all(max(intervals[i][0],intervals[j][0])>=min(intervals[i][1],intervals[j][1]) for i,j in combinations(di,2));assert all(any(set(t['indices'])<=set(c['indices']) for c in cells) or not t['indices'] for t in old['points'])
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5792,64,5728,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1641,1643,4932);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_minimum_shared_weight_cover'];assert all(raw[k]==z[k] for k in raw)
print('R277 exact minimum three shared weights and disjoint interval certificate')
