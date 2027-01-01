import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r273.json').read_text());a=json.loads((p/'core_research_round_r273.json').read_text());b=json.loads((p/'special_research_round_r273.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows'];rows=[]
for t in old:
    lo,hi=map(F,t['strict_both_weight_interval']);upper=lo.denominator+hi.denominator
    for m in range(1,upper+1):
        k=lo.numerator*m//lo.denominator+1;w=F(k,m)
        if w<hi:break
    assert lo<w<hi and w.denominator==m and all(F(lo.numerator*j//lo.denominator+1,j)>=hi for j in range(1,m));ln,lr=map(F,t['left']);rn,rr=map(F,t['right']);n,r=map(F,t['point']);mn=ln+w*(rn-ln);mr=lr+w*(rr-lr);assert mn<n and mr<r
    rows.append(dict(target_min=t['target_min'],target_max=t['target_max'],point=t['point'],open_interval=t['strict_both_weight_interval'],minimum_denominator=m,numerator=k,weight=str(w),earlier_denominators_excluded=m-1,mediant_upper=upper,mixed_N=str(mn),mixed_ratio=str(mr),N_improvement=str(n-mn),ratio_improvement=str(r-mr),deterministic_cap_certified=False))
assert rows==z['rows'] and len(rows)==z['exact_certificates']==15 and max(t['minimum_denominator'] for t in rows)==z['max_minimum_denominator']==16
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5536,64,5472,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1617,1619,4860);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_strict_mixture_denominators'];assert all(raw[k]==z[k] for k in raw)
print('R273 15 exact minimum rational denominators, max16, no deterministic feasibility')
