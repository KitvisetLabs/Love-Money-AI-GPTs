import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r245.json').read_text());a=json.loads((p/'core_research_round_r245.json').read_text());b=json.loads((p/'special_research_round_r245.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r244.json').read_text());z=l['independent_checks'];summary={};checks=less=0
floors=[('uniform_'+str(f),f,f) for f in [F(0),F(1,4),F(1,2),F(3,4),F(1)]]+[('wide_high',F(3,4),F(1,4)),('narrow_high',F(1,4),F(3,4))]
for c1,c2,k,dl,du,t,n,g,nc,gc,loss in old['independent_checks']['compact_rows']:
    for label,f1,f2 in floors:
        def select(bounds):return [x for x in range(bounds[0],bounds[1]+1) if F(c1+x,48+t)>=f1 and F(c2-x,48-t)>=f2] if bounds is not None else []
        ns,gs=select(n),select(g);lo=-(-(f1*(48+t)).numerator//(f1*(48+t)).denominator)-c1;hi=c2-(-(-(f2*(48-t)).numerator//(f2*(48-t)).denominator))
        def intersect(bounds):return [x for x in range(bounds[0],bounds[1]+1) if lo<=x<=hi] if bounds is not None else []
        assert ns==intersect(n) and gs==intersect(g);checks+=2;less+=len(ns)>len(gs)
        m=summary.setdefault((c1,c2,k,dl,du,label),[0,0,0,0])
        for i,v in enumerate([nc,len(ns),gc,len(gs)]):m[i]+=v
packed=[]
for q,(n,ns,g,gs) in sorted(summary.items()):packed.append([*q,n,ns,g,gs,ns>0,gs>0,ns==n,gs==g])
assert packed==z['summary'] and len(packed)==2205 and checks==19278 and less==1020
assert (sum(v[10] and not v[11] for v in packed),sum(not v[12] and v[13] for v in packed),sum(v[7]>v[9] for v in packed))==(36,0,520)
assert z['raw_row_match'] and z['raw_summary_match'] and z['scm_frozen_margins_exact'] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1449,1451,4356,4334)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3744,64,3680,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==1 and n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success'] and len(l['textual_ethics_additive']['pins'])==2
print('R245 exact 9639 floor slices, 19278 comparisons, 2205 decision summaries')
