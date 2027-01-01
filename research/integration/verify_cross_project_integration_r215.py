import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r215.json').read_text());a=json.loads((p/'core_research_round_r215.json').read_text());b=json.loads((p/'special_research_round_r215.json').read_text())
assert d['schema_version']==2 and d['round']=='R215' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(1824,64,1760,96)
z=d['independent_checks'];assert len(z['scm_population_mix_rows'])==24 and z['scm_mix_match'] and z['scm_frozen_margins_exact']
inv=lambda q,r:q/(q+r*(1-q))
mix=lambda w,a,b:w*a+(1-w)*b
bounds=lambda x:[min(x),max(x)]
for r in z['scm_population_mix_rows']:
 q,t=map(F,r['q']);m,n=map(F,r['mass']);ws=list(map(F,r['population_weight']));a,b=[list(map(F,x)) for x in r['ratios']]
 rw=[w*m/mix(w,m,n) for w in ws]
 assert r['match'] and list(map(F,r['reported_weight']))==bounds(rw)
 assert list(map(F,r['reported_tail']))==bounds([mix(w,q,t) for w in rw])
 assert list(map(F,r['independent_population_tail']))==bounds([mix(w,inv(q,ra),inv(t,rb)) for w in ws for ra in a for rb in b])
 if r['shared'] is None: assert r['shared_population_tail'] is None
 else: assert list(map(F,r['shared_population_tail']))==bounds([mix(w,inv(q,rr),inv(t,rr)) for w in ws for rr in map(F,r['shared'])])
assert sum(r['shared'] is None for r in z['scm_population_mix_rows'])==4
assert z['scm_theory_information_bits']=={'M_Y':0,'M_Y_given_T':1,'M_Y_T':1,'M_Y_Z':0,'M_T':0}
assert z['lm_four_year_means']==[8068.25,7708.75,5330.25,401.5]
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests'] is None or d['navigation']['actual_ci_tests']>=3776
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R215 46 current/46 prior exact, population-mixture bounds and conditional information')
