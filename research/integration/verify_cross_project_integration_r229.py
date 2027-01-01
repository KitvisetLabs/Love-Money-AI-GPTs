import json,pathlib
from fractions import Fraction as F
from itertools import combinations
p=pathlib.Path(__file__).parent;d=json.loads((p/'cross_project_integration_r229.json').read_text());a=json.loads((p/'core_research_round_r229.json').read_text());b=json.loads((p/'special_research_round_r229.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==d['core_queue'] and b==d['special_queue']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
z=d['independent_checks'];sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2720,64,2656,96)
assert z['scm_frozen_margins_exact'] and z['uncertainty_warning_count']==0
def poly(q,ab,ext):
 a,b=map(F,ab);lo,hi=map(F,ext);pp=lambda r:q/(q+r*(1-q));L,U=pp(hi),pp(lo)
 lines=[(1,0,L),(1,0,U),(0,1,a),(0,1,b),(1,-q,0),(1,1-q,1)]
 def valid(x,m):return L<=x<=U and a<=m<=b and m*q<=x<=1-m*(1-q)
 vertices=set()
 for (A,B,C),(D,E,G) in combinations(lines,2):
  det=A*E-B*D
  if det:
   x=F(C*E-B*G,det);m=F(A*G-C*D,det)
   if valid(x,m):vertices.add((x,m))
 return vertices,valid
rows=z['scm_uncertain_rows'];checks=0
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
for r in rows:
 q,t=map(F,r['q']);A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1])
 d0,d1=r['direction_endpoints'];delta=[b-a for a,b in zip(d0,d1)];ls=lambda V:{(dot(d0,v),dot(delta,v)) for v in V}
 la,lb=ls(A),ls(B);kn={F(0),F(1)}
 for L in (la,lb):
  for (a,b),(c,e) in combinations(L,2):
   if b!=e:
    s=F(c-a,b-e)
    if 0<=s<=1:kn.add(s)
 sp=lambda L,t:max(a+t*b for a,b in L)
 f=lambda t,w:w*sp(la,t)+(1-w)*sp(lb,t)
 ws=list(map(F,r['weight_interval']));vals=[f(t,w) for t in kn for w in ws]
 lo,hi=min(vals),max(vals);assert [lo,hi]==list(map(F,r['support_interval']))
 for name,target in [('minimum',lo),('maximum',hi)]:
  x=r[name];t,w=F(x['t']),F(x['w']);assert 0<=t<=1 and ws[0]<=w<=ws[1]
  direction=[a+t*b for a,b in zip(d0,delta)];a,b=[list(map(F,y)) for y in x['stratum_witnesses']]
  assert va(*a) and vb(*b) and dot(direction,a)==sp(la,t) and dot(direction,b)==sp(lb,t)
  assert f(t,w)==target==F(x['support'])
 for c in r['priorCorners']:
  t=F(0) if c['direction']==d0 else F(1);assert c['direction'] in (d0,d1)
  assert f(t,F(c['w']))==F(c['support']);checks+=1
 assert not r['strict_interior_min'] and lo==min(f(t,w) for t in (F(0),F(1)) for w in ws)
assert len(rows)==48 and checks==192
assert len(z['scm_decisive_cases'])==12
for r in z['scm_decisive_cases']:
 for x in r['values']:assert F(x['allPositive'])==F(x['decisivePositive'])*F(x['coverage'])
assert sum(r['nonzeroMajorityAllWeights'] for r in z['scm_decisive_cases'])==6
assert z['pg_model_gross']==900000 and z['pg_budget']==167520 and z['pg_actual'] is None
assert d['navigation']['packets']==1353 and d['navigation']['json_records']==1355 and d['navigation']['blob_paths']==4068
assert d['dataset']['screened']==74 and not d['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
for key in ('owner_parami','owner_practice_supplement','owner_dignity_clarification'):
 o=d[key];assert len(o['repo_crosslinks'])==11 and len({x['repo'] for x in o['repo_crosslinks']})==11
n=d['noncoercion_additive'];assert n['KC']['expected']['strict']==1 and n['KC']['expected']['cases']==8 and n['LMH']['actual_people']==0
assert n['LMH']['eligible_fraction']==['1/20','1/20'] and n['LMH']['accessible_fraction']==['1/20','1/5']
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R229 48 uncertain support intervals/192 corners, decisive coverage, source queues and fictional noncoercion')
