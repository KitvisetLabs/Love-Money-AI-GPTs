import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r249.json').read_text());a=json.loads((p/'core_research_round_r249.json').read_text());b=json.loads((p/'special_research_round_r249.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r248.json').read_text());prev=json.loads((p/'cross_project_integration_r247.json').read_text());z=l['independent_checks'];key=lambda q:tuple(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));d={}
for t in old['independent_checks']['regret_rows']:d.setdefault(key(t),[]).append(t)
rows=[];checks=0
for t in prev['independent_checks']['envelopes']:
    iv=[(F(a),F(b),c,d0,F(x),F(y)) for a,b,c,d0,x,y in t['intervals']]
    for v in d[key(t)]:
        lo,hi=map(F,v['ratio_band']);assert any(a<=lo and hi<=b for _,_,_,_,a,b in iv)==(F(v['regret'])==0);checks+=1
    for center in (F(1,2),F(1),F(2)):
        opt=[(min(center-a,b-center),b-a,-c1-c2,l0,r,c1,c2,a,b) for l0,r,c1,c2,a,b in iv if a<=center<=b];rad=max(v[0] for v in opt);_,_,_,l0,r,c1,c2,a,b=min(v for v in opt if v[0]==rad);domain=min(center-F(1,4),F(4)-center)
        rows.append(dict(floor_label=t['floor_label'],total_move_cap=t['total_move_cap'],down_cap=t['down_cap'],up_cap=t['up_cap'],mode=t['mode'],center=str(center),radius=str(rad),band=list(map(str,(center-rad,center+rad))),chosen=[str(l0),str(r),c1,c2],optimal_interval=list(map(str,(a,b))),domain_limited=rad==domain,tie_count=sum(v[0]==rad for v in opt)))
assert rows==z['radius_rows'] and (len(rows),checks,sum(F(t['radius'])==0 for t in rows),sum(t['domain_limited'] for t in rows),sum(t['tie_count']>1 for t in rows))==(2940,2940,231,2468,231)
assert z['radius_exact'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1473,1475,4428)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4000,64,3936,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(q['unmerged'] for q in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R249 exact 2940 radius profiles,2940 prior zero-regret checks,231 zeros and ties,2468 domain limits')
