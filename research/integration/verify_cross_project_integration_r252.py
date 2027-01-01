import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r252.json').read_text());a=json.loads((p/'core_research_round_r252.json').read_text());b=json.loads((p/'special_research_round_r252.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r251.json').read_text());c0=json.loads((p/'cross_project_integration_r246.json').read_text());c=[(F(a),F(b),x,y) for a,b,x,y in c0['independent_checks']['candidates']];s0=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in s0['independent_checks']['summary']};z=l['independent_checks'];stats={n:[0,0,0,0] for n in (2,4,8,16)};checks=0
for q in old['independent_checks']['mixed_rows']:
    label,k,dl,du,mode=(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));j=('net_possible','gross_possible','net_robust','gross_robust').index(mode);e=[(a,b,x,y) for a,b,x,y in c if d[x,y,k,dl,du,label][4+j]];lo,hi=map(F,q['ratio_band']);ol=min(lo*a+b for a,b,_,_ in e);oh=min(hi*a+b for a,b,_,_ in e);loss=[(int(20*(lo*a+b-ol)),int(20*(hi*a+b-oh))) for a,b,_,_ in e];pure=F(q['pure_regret']);mixed=F(q['mixed_regret']);assert F(min(max(x) for x in loss),20)==pure;previous=pure
    for n in (2,4,8,16):
        opts=[(max(x)*n,max(x),i,i,n,x[0]*n,x[1]*n) for i,x in enumerate(loss)]
        for i,j in itertools.combinations(range(len(loss)),2):
            a,b=loss[i];c1,d1=loss[j]
            for t in range(1,n):
                x=t*a+(n-t)*c1;y=t*b+(n-t)*d1;opts.append((max(x,y),max(a,b,c1,d1),i,j,t,x,y));checks+=1
        v,r,i,j,t,x,y=min(opts);value=F(v,20*n);real=F(r,20);assert mixed<=value<=previous and real>=pure and F(min(q[1] for q in opts),20)==pure;previous=value
        u=stats[n];u[0]+=1;u[1]+=value<pure;u[2]+=value>mixed;u[3]+=real>pure
assert stats=={2:[2940,221,452,0],4:[2940,442,452,221],8:[2940,663,452,442],16:[2940,673,452,452]} and checks==670722
assert z['grid_exact'] and z['scm_frozen_margins_exact'] and len(z['denominator_pins'])==4 and z['pair_grid_evaluations']==checks
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1491,1493,4482)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4192,64,4128,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(q['unmerged'] for q in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R252 exact 11760 grid profiles and 670722 pair evaluations; expected vs realized distinction')
