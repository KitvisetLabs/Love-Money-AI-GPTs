import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r254.json').read_text());a=json.loads((p/'core_research_round_r254.json').read_text());b=json.loads((p/'special_research_round_r254.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r251.json').read_text());c0=json.loads((p/'cross_project_integration_r246.json').read_text());c=[(F(a),F(b),x,y) for a,b,x,y in c0['independent_checks']['candidates']];s0=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in s0['independent_checks']['summary']};z=l['independent_checks'];stats={w:[0,0,0] for w in ((1,1),(1,2),(2,1))};checks=0
for q in old['independent_checks']['mixed_rows']:
    label,k,dl,du,mode=(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));j=('net_possible','gross_possible','net_robust','gross_robust').index(mode);e=[(a,b,x,y) for a,b,x,y in c if d[x,y,k,dl,du,label][4+j]];lo,hi=map(F,q['ratio_band']);ol=min(lo*a+b for a,b,_,_ in e);oh=min(hi*a+b for a,b,_,_ in e)
    for wl,wh in stats:
        loss=[(wl*(lo*a+b-ol),wh*(hi*a+b-oh)) for a,b,_,_ in e];pure=min(map(max,loss));opts=[max(v) for v in loss];cross=0
        for (a,b),(c1,d1) in itertools.combinations(loss,2):
            den=(a-b)-(c1-d1)
            if den:
                t=(d1-c1)/den
                if 0<t<1:opts.append(t*a+(1-t)*c1);cross+=1
        value=min(opts);L,H=F(0),F(1)
        for a,b in loss:
            slope=a-b;rhs=value-b
            if slope>0:L=max(L,rhs/slope)
            elif slope<0:H=min(H,rhs/slope)
            else:assert b>=value
        assert L<=H and min(L*a+(1-L)*b for a,b in loss)==value and value<=pure
        if wl==wh==1:assert pure==F(q['pure_regret']) and value==F(q['mixed_regret'])
        u=stats[wl,wh];u[0]+=1;u[1]+=value<pure;u[2]+=cross;checks+=cross
assert stats=={(1,1):[2940,673,3723],(1,2):[2940,673,2737],(2,1):[2940,673,6270]} and checks==12730 and z['weighted_exact'] and z['scm_frozen_margins_exact'] and len(z['weight_pins'])==3
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1503,1505,4518)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4320,64,4256,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R254 exact 8820 asymmetric endpoint profiles,12730 pair crossings,8820 dual certificates')
