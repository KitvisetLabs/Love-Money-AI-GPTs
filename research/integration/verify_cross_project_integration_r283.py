import json
from pathlib import Path
from fractions import Fraction as F
from math import lcm
from itertools import combinations
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r283.json').read_text());a=json.loads((p/'core_research_round_r283.json').read_text());b=json.loads((p/'special_research_round_r283.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and z['next_candidate_ok'];intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];base=lcm(*(v.denominator for row in intervals for v in row));assert len(z['raw_certificates'])==len(z['certs'])==32
count=0
for w,c in zip(z['raw_certificates'],z['certs']):
    N,K,target=c['N'],c['K'],c['target'];D=lcm(base,N);bounds=[(int(lo*D),int(hi*D)) for lo,hi in intervals];margins=[tuple(min(n*D//N-lo,hi-n*D//N) for lo,hi in bounds) for n in range(1,N)];best=-D;opt=None;cnt=0;positive=0;ties=0;next_cov=0;nc=w['next_candidate'];nt=F(nc) if nc is not None else None
    for ns in combinations(range(1,N),K):
        mm=[max(v) for v in zip(*(margins[n-1] for n in ns))];s=sorted(mm,reverse=True)[target-1];cnt+=1;positive+=s>0
        if s>best:best=s;opt=ns;ties=1
        elif s==best:ties+=1
        if nt is not None:next_cov=max(next_cov,sum(F(v,D)>=nt for v in mm))
    count+=cnt;assert F(best,D)==F(c['optimal_radius'])==F(w['maximum_radius']) and list(opt)==c['optimal_numerators'] and cnt==c['candidate_combinations'] and positive==c['positive'] and ties==c['ties'];mm=[max(v) for v in zip(*(margins[n-1] for n in w['numerators']))];covered=[i for i,v in enumerate(mm) if v>=best];assert covered==w['covered_at_radius'] and len(covered)>=target
    if nt is not None:assert next_cov==w['next_candidate_coverage']<target
assert count==z['combinations']==61140 and len(z['same_target_improvements'])==4
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6176,64,6112,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1677,1679,5040,5018);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['historical_finance_r283']['documents']==5
print('R283 independently enumerated 61,140 exact maximin combinations, 32 cases')
