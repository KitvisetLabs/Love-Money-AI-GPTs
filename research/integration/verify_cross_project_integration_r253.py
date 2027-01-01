import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r253.json').read_text());a=json.loads((p/'core_research_round_r253.json').read_text());b=json.loads((p/'special_research_round_r253.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r251.json').read_text());c0=json.loads((p/'cross_project_integration_r246.json').read_text());c=[(F(a),F(b),x,y) for a,b,x,y in c0['independent_checks']['candidates']];s0=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in s0['independent_checks']['summary']};z=l['independent_checks'];stats={n:[0,0,0,0] for n in (2,4,8,16)};checks=0
for q in old['independent_checks']['mixed_rows']:
    label,k,dl,du,mode=(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));j=('net_possible','gross_possible','net_robust','gross_robust').index(mode);e=[(a,b,x,y) for a,b,x,y in c if d[x,y,k,dl,du,label][4+j]];lo,hi=map(F,q['ratio_band']);ol=min(lo*a+b for a,b,_,_ in e);oh=min(hi*a+b for a,b,_,_ in e);loss=[(int(20*(lo*a+b-ol)),int(20*(hi*a+b-oh))) for a,b,_,_ in e];l1,u1=map(F,q['first'][:2]);l2,u2=map(F,q['second'][:2]);p0=F(q['first_probability']);v=F(q['mixed_regret']);a,b=map(F,q['endpoint_expected_regrets']);d1=lo*(l1-l2)+u1-u2;d2=hi*(l1-l2)+u1-u2;lip=max(abs(d1),abs(d2))
    for n in (2,4,8,16):
        # Exact independently enumerated finite two-candidate grid in integer twentieths.
        opts=[max(t)*n for t in loss]
        for i,j in itertools.combinations(range(len(loss)),2):
            A,B=loss[i];C,D=loss[j]
            for k0 in range(1,n):opts.append(max(k0*A+(n-k0)*C,k0*B+(n-k0)*D))
        actual=F(min(opts),20*n);j=(p0*n).numerator//(p0*n).denominator;nearest={F(j,n),F(min(n,j+1),n)};rounded=min(max(a+(q0-p0)*d1,b+(q0-p0)*d2) for q0 in nearest);gap=actual-v;bound=lip/(2*n)
        assert v<=actual<=rounded<=v+bound and gap<=bound and ((p0*n).denominator!=1 or gap==0);checks+=3;u=stats[n];u[0]+=1;u[1]+=gap>0;u[2]+=gap>0 and gap==bound;u[3]+=actual!=rounded
assert stats=={2:[2940,452,0,0],4:[2940,452,0,0],8:[2940,452,0,0],16:[2940,452,0,0]} and checks==35280 and z['grid_exact'] and z['scm_frozen_margins_exact'] and len(z['denominator_pins'])==4
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1497,1499,4500)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4256,64,4192,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R253 exact finite grid quantization,11760 rows,35280 checks and zero rounded comparator differences')
