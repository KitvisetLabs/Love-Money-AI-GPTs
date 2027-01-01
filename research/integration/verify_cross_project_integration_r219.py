import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r219.json').read_text());a=json.loads((p/'core_research_round_r219.json').read_text());b=json.loads((p/'special_research_round_r219.json').read_text())
assert d['schema_version']==2 and d['round']=='R219' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(2080,64,2016,96)
z=d['independent_checks'];assert len(z['scm_ratio_grid_rows'])==18 and z['scm_grid_match'] and z['scm_frozen_margins_exact']
from itertools import product
mix=lambda w,a,b:w*a+(1-w)*b
bounds=lambda x:[min(x),max(x)] if x else None
inv=lambda q,r:q/(q+r*(1-q))
for r in z['scm_ratio_grid_rows']:
 w=F(r['w']);q,t=map(F,r['q']);m,n=map(F,r['mass']);lo,hi=map(F,r['mass_interval']);ext=[list(map(F,x)) for x in r['external_ratios']]
 rect=[[m/2,min(F(1),3*m/2)],[n/2,min(F(1),3*n/2)]]
 actual=[];tails=[];shared=[]
 for a,b in product(r['grid'],repeat=2):
  a0,b0=F(a),F(b)
  if not (ext[0][0]<=a0<=ext[0][1] and ext[1][0]<=b0<=ext[1][1]):continue
  p1,p2=inv(q,a0),inv(t,b0)
  u1=min(rect[0][1],p1/q,(1-p1)/(1-q));u2=min(rect[1][1],p2/t,(1-p2)/(1-t))
  if u1<rect[0][0] or u2<rect[1][0] or mix(w,u1,u2)<lo or mix(w,rect[0][0],rect[1][0])>hi:continue
  actual.append([a,b]);p=mix(w,p1,p2);tails.append(p)
  if a==b:shared.append(p)
 assert r['match'] and actual==r['feasible_ratio_pairs'] and len(actual)==r['independent_grid_pass'] and len(shared)==r['shared_grid_pass']
 assert list(map(F,r['independent_grid_population_tail']))==bounds(tails)
 if not shared:assert r['shared_grid_population_tail'] is None
 else:assert list(map(F,r['shared_grid_population_tail']))==bounds(shared)
assert sum(r['shared_grid_pass']==0 for r in z['scm_ratio_grid_rows'])==3
assert z['scm_theory_bounds']==[['3/8','7/8'],['1/8','5/8']] and z['lm_resource_spans']==[9,6]
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3866
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R219 46 current/46 prior exact, finite ratio-grid and retained agreement')
