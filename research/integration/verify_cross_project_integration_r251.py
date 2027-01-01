import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r251.json').read_text());a=json.loads((p/'core_research_round_r251.json').read_text());b=json.loads((p/'special_research_round_r251.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r248.json').read_text());c0=json.loads((p/'cross_project_integration_r246.json').read_text());c=[(F(a),F(b),x,y) for a,b,x,y in c0['independent_checks']['candidates']];s0=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in s0['independent_checks']['summary']};z=l['independent_checks'];rows=[];checks=0
for q in old['independent_checks']['regret_rows']:
    label,k,dl,du,mode=(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));j=('net_possible','gross_possible','net_robust','gross_robust').index(mode);e=[(a,b,x,y) for a,b,x,y in c if d[x,y,k,dl,du,label][4+j]];lo,hi=map(F,q['ratio_band']);ol=min(lo*a+b for a,b,_,_ in e);oh=min(hi*a+b for a,b,_,_ in e);loss=[(lo*a+b-ol,hi*a+b-oh) for a,b,_,_ in e];pure=min(map(max,loss));assert pure==F(q['regret']);opts=[(max(v),i,i,F(1),*v) for i,v in enumerate(loss)]
    for i,j in itertools.combinations(range(len(loss)),2):
        a,b=loss[i];c1,d1=loss[j];den=(a-b)-(c1-d1)
        if den:
            t=(d1-c1)/den
            if 0<t<1:x=t*a+(1-t)*c1;y=t*b+(1-t)*d1;assert x==y;opts.append((x,i,j,t,x,y));checks+=1
    value,i,j,t,x,y=min(opts);L,H=F(0),F(1)
    for a,b in loss:
        slope=a-b;rhs=value-b
        if slope>0:L=max(L,rhs/slope)
        elif slope<0:H=min(H,rhs/slope)
        else:assert b>=value
    assert L<=H and min(L*a+(1-L)*b for a,b in loss)==value
    wire=lambda v:[str(v[0]),str(v[1]),v[2],v[3]]
    rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=q['ratio_band'],pure_regret=str(pure),mixed_regret=str(value),improvement=str(pure-value),first=wire(e[i]),second=wire(e[j]),first_probability=str(t),endpoint_expected_regrets=list(map(str,(x,y))),dual_endpoint_weight=str(L),eligible_count=len(e),candidate_pair_crossings=len(opts)-len(loss)))
assert rows==z['mixed_rows'] and (len(rows),checks,sum(F(q['improvement'])>0 for q in rows))==(2940,3723,673)
assert z['mixed_exact'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1485,1487,4464)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4128,64,4064,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(q['unmerged'] for q in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R251 exact 2940 randomized ratio minimax profiles,3723 crossings,2940 dual certificates,673 strict improvements')
