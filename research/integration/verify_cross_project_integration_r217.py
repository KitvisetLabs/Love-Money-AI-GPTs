import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r217.json').read_text());a=json.loads((p/'core_research_round_r217.json').read_text());b=json.loads((p/'special_research_round_r217.json').read_text())
assert d['schema_version']==2 and d['round']=='R217' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(1952,64,1888,96)
z=d['independent_checks'];assert len(z['scm_aggregate_slice_rows'])==18 and z['scm_slice_match'] and z['scm_frozen_margins_exact']
mix=lambda w,a,b:w*a+(1-w)*b
bounds=lambda x:[min(x),max(x)]
for r in z['scm_aggregate_slice_rows']:
 w=F(r['population_weight']);q,t=map(F,r['q']);m,n=map(F,r['mass']);M=mix(w,m,n);rect=[[m/2,min(F(1),3*m/2)],[n/2,min(F(1),3*n/2)]]
 lo=max(rect[0][0],(M-(1-w)*rect[1][1])/w);hi=min(rect[0][1],(M-(1-w)*rect[1][0])/w)
 assert r['match'] and F(r['aggregate_report_mass'])==M and list(map(F,r['feasible_m1']))==[lo,hi]
 assert list(map(F,r['feasible_m2']))==bounds([(M-w*x)/(1-w) for x in [lo,hi]])
 rw=[w*x/M for x in [lo,hi]]
 assert list(map(F,r['reported_weight']))==rw and list(map(F,r['reported_tail']))==bounds([mix(x,q,t) for x in rw])
 for k,j in [('reported_weight','prior_reported_weight'),('reported_tail','prior_reported_tail')]:
  p0,p1=map(F,r[j]);a0,a1=map(F,r[k]);assert p0<=a0<=a1<=p1
 assert 'outer' in r['scope']
assert z['scm_theory_all_retained'][0]==0 and math.isclose(z['scm_theory_all_retained'][1],0.18872187554086717)
assert z['lm_recurrence_events']==[414,51,15] and z['lm_modified_residue']==[95,8,5]
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3830
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R217 46 current/46 prior exact, aggregate mass slices and selection-only information')
