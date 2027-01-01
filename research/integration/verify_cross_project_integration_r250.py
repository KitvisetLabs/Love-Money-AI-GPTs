import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r250.json').read_text());a=json.loads((p/'core_research_round_r250.json').read_text());b=json.loads((p/'special_research_round_r250.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r249.json').read_text());prev=json.loads((p/'cross_project_integration_r247.json').read_text());z=l['independent_checks'];key=lambda q:tuple(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));d={key(t):t['intervals'] for t in prev['independent_checks']['envelopes']};rows=[];checks=0
for q in old['independent_checks']['radius_rows']:
    c=F(q['center']);rad=F(q['radius']);iv=[(F(a),F(b),x,y,F(lo),F(hi)) for a,b,x,y,lo,hi in d[key(q)]];opt=[(min(c/lo,hi/c),hi-lo,-x-y,l0,r,x,y,lo,hi) for l0,r,x,y,lo,hi in iv if lo<=c<=hi];factor=max(v[0] for v in opt);_,_,_,l0,r,x,y,lo,hi=min(v for v in opt if v[0]==factor);assert lo<=c/factor<=c*factor<=hi and (factor==1)==(rad==0) and c*(1-1/factor)<=rad<c and factor>=1+rad/c;checks+=3
    chosen=[str(l0),str(r),x,y];rows.append(dict(floor_label=q['floor_label'],total_move_cap=q['total_move_cap'],down_cap=q['down_cap'],up_cap=q['up_cap'],mode=q['mode'],center=str(c),factor=str(factor),band=list(map(str,(c/factor,c*factor))),chosen=chosen,optimal_interval=list(map(str,(lo,hi))),additive_radius=str(rad),additive_chosen=q['chosen'],changed_choice=chosen!=q['chosen'],domain_limited=factor==min(c/F(1,4),F(4)/c),tie_count=sum(v[0]==factor for v in opt)))
assert rows==z['factor_rows'] and (len(rows),checks,sum(F(t['factor'])==1 for t in rows),sum(t['domain_limited'] for t in rows),sum(t['tie_count']>1 for t in rows),sum(t['changed_choice'] for t in rows))==(2940,8820,231,2699,231,0)
assert z['factor_exact'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1479,1481,4446)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4064,64,4000,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(q['unmerged'] for q in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R250 2940 multiplicative widths,8820 exact comparator checks,0 changed choices')
