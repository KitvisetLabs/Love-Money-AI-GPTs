import json
from pathlib import Path
from fractions import Fraction as F
from math import lcm,comb
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r284.json').read_text());a=json.loads((p/'core_research_round_r284.json').read_text());b=json.loads((p/'special_research_round_r284.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];base=lcm(*(v.denominator for row in intervals for v in row));rows=[];levels=0
for N in range(1,41):
    D=lcm(base,N);bounds=[(int(lo*D),int(hi*D)) for lo,hi in intervals];margins=[tuple(min(n*D//N-lo,hi-n*D//N) for lo,hi in bounds) for n in range(1,N)];opts=[[0]*15 for _ in range(4)];radii=sorted({v for m in margins for v in m if v>0});levels+=len(radii)
    for radius in radii:
        masks={sum(1<<i for i,v in enumerate(m) if v>=radius) for m in margins};masks.discard(0);dp={0:0}
        for mask in masks:
            for hit,k in list(dp.items()):
                if k<4:dp[hit|mask]=min(dp.get(hit|mask,5),k+1)
        for K in range(1,5):
            attained=max(hit.bit_count() for hit,k in dp.items() if k<=K)
            for j in range(attained):opts[K-1][j]=radius
    for K in range(1,5):rows.append(dict(N=N,K=K,radii=[str(F(v,D)) if v else None for v in opts[K-1]],combinations=comb(N-1,K) if N-1>=K else 0))
assert rows==z['rows'] and levels==1219 and sum(t['combinations'] for t in rows)==z['total_combinations']==760058 and sum(v is not None for t in rows for v in t['radii'])==z['positive_cells']==1607
fronts=[]
for target in range(1,16):
    opts=[dict(N=t['N'],K=t['K'],radius=t['radii'][target-1]) for t in rows if t['radii'][target-1] is not None];fronts.append(dict(target=target,frontier=[t for t in opts if not any(u['N']<=t['N'] and u['K']<=t['K'] and F(u['radius'])>=F(t['radius']) and (u['N']<t['N'] or u['K']<t['K'] or F(u['radius'])>F(t['radius'])) for u in opts)]))
assert fronts==z['frontiers'] and sum(len(t['frontier']) for t in fronts)==126
for t,raw in zip(fronts,z['agent_frontiers']):
    assert t['target']==raw['target'] and t['frontier']==[{k:w[k] for k in ('N','K','radius')} for w in raw['points']]
    for w in raw['points']:
        ns=w['numerators'];ws=[F(n,w['N']) for n in ns];assert len(ns)==len(set(ns))<=w['K'] and all(0<v<1 for v in ws);assert sum(max(min(v-lo,hi-v) for v in ws)>=F(w['radius']) for lo,hi in intervals)>=t['target']
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6240,64,6176,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1683,1685,5058,5036);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['historical_finance_r284']['source_count']==5
print('R284 exact bounded resource frontier:160 rows,126 Pareto points')
