import json,sys
from pathlib import Path
from fractions import Fraction as F
from math import lcm
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r274.json').read_text());a=json.loads((p/'core_research_round_r274.json').read_text());b=json.loads((p/'special_research_round_r274.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r273.json').read_text())['independent_checks']['rows'];assert len(old)==15;upper=lcm(*(t['minimum_denominator'] for t in old));assert upper==z['LCM_upper']==1680;scan=[]
for N in range(1,upper+1):
    nums=[]
    for t in old:
        lo,hi=map(F,t['open_interval']);k=lo.numerator*N//lo.denominator+1;nums.append(k if F(k,N)<hi else None)
    count=sum(k is not None for k in nums);scan.append(dict(N=N,coverage=count,numerators=nums))
    if count==15:break
assert scan==z['scan'] and N==z['minimum_common_N']==16 and z['excluded_smaller']==15;rows=[]
for t,k in zip(old,nums):
    w=F(k,N);lo,hi=map(F,t['open_interval']);assert lo<w<hi;rows.append(dict(target_min=t['target_min'],target_max=t['target_max'],open_interval=t['open_interval'],individual_minimum=t['minimum_denominator'],common_N=N,numerator=k,reduced_weight=str(w)))
assert rows==z['rows'] and len(set(nums))>1
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5600,64,5536,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1623,1625,4878);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_common_strict_mixture_grid'];assert all(raw[k]==z[k] for k in raw)
print('R274 minimum common denominator16;15 smaller excluded; distinct numerators')
