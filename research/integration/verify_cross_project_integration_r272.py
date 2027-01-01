import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r272.json').read_text());a=json.loads((p/'core_research_round_r272.json').read_text());b=json.loads((p/'special_research_round_r272.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r271.json').read_text())['independent_checks']['rows'];rows=[]
for t in old:
    if t['supported']:continue
    group=[r for r in old if (r['target_min'],r['target_max'])==(t['target_min'],t['target_max']) and r['supported']];n=int(t['absolute_cap']);r=F(t['ratio_cap']);left=[v for v in group if int(v['absolute_cap'])<n][-1];right=next(v for v in group if int(v['absolute_cap'])>n);ln=int(left['absolute_cap']);rn=int(right['absolute_cap']);lr=F(left['ratio_cap']);rr=F(right['ratio_cap']);hi=F(n-ln,rn-ln);lo=(lr-r)/(lr-rr);mixedr=lr+hi*(rr-lr);mixedn=ln+lo*(rn-ln);assert 0<lo<hi<1 and mixedr<r and mixedn<n;mid=(lo+hi)/2;assert ln+mid*(rn-ln)<n and lr+mid*(rr-lr)<r
    rows.append(dict(target_min=t['target_min'],target_max=t['target_max'],point=[str(n),str(r)],left=[str(ln),str(lr)],right=[str(rn),str(rr)],right_weight_at_equal_N=str(hi),mixed_ratio=str(mixedr),ratio_improvement=str(r-mixedr),right_weight_at_equal_ratio=str(lo),mixed_N=str(mixedn),N_improvement=str(n-mixedn),strict_both_weight_interval=[str(lo),str(hi)],deterministic_cap_certified=False))
assert rows==z['rows'] and len(rows)==z['exact_certificates']==15
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5472,64,5408,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1611,1613,4842);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_unsupported_convex_certificates'];assert all(raw[k]==z[k] for k in raw)
print('R272 15 exact convex certificates, strict open intervals and no deterministic feasibility')
