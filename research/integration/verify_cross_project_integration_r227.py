import json,pathlib
from fractions import Fraction as F
from itertools import combinations,product
p=pathlib.Path(__file__).parent;d=json.loads((p/'cross_project_integration_r227.json').read_text());a=json.loads((p/'core_research_round_r227.json').read_text());b=json.loads((p/'special_research_round_r227.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==d['core_queue'] and b==d['special_queue']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
z=d['independent_checks'];sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2592,64,2528,96)
assert z['scm_frozen_margins_exact'] and z['frontier_warning_count']==0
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
def high_hull(v):
 by={}
 for x,y in v:by[x]=max(by.get(x,y),y)
 out=[]
 for t in sorted(by.items()):
  while len(out)>=2:
   a,b=out[-2:];c=t
   if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])<0:break
   out.pop()
  out.append(t)
 return out
rows=z['scm_frontier_rows'];n=segments=prior=0
for r in rows:
 q,t=map(F,r['q']);w=F(r['w']);A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1])
 h=high_hull({(w*x+(1-w)*y,w*m+(1-w)*v) for (x,m),(y,v) in product(A,B)})
 expected=[tuple(map(F,x)) for x in r['upper_frontier']];assert h==expected
 assert [F((b[1]-a[1]),(b[0]-a[0])) for a,b in zip(h,h[1:])]==list(map(F,r['slopes']))
 for (s,m),witness in zip(h,r['vertex_witnesses']):
  x,y,a,b=map(F,witness);assert va(x,a) and vb(y,b) and w*x+(1-w)*y==s and w*a+(1-w)*b==m
 lower=F(r['lower_mass']);assert lower==w*F(r['rectangle'][0][0])+(1-w)*F(r['rectangle'][1][0])
 def upper(s):
  for a,b in zip(h,h[1:]):
   if a[0]<=s<=b[0]:return a[1]+(s-a[0])*(b[1]-a[1])/(b[0]-a[0])
  raise ValueError(s)
 for c in r['priorFixedPopulation']:
  s=F(c['population']);assert [lower,upper(s)]==list(map(F,c['mass_interval']));prior+=1
 for c in r['priorFixedMass']:
  m=F(c['mass'])
  for s in map(F,c['population_interval']):assert lower<=m<=upper(s)
  prior+=1
 n+=len(h);segments+=len(h)-1
assert len(rows)==18 and n==84 and segments==66 and prior==180
assert len(z['scm_reweight_cases'])==12 and all(len(r['weights'])==4 for r in z['scm_reweight_cases'])
assert z['fiscal_type_populations']==[3611,27699] and z['fiscal_type_printed_revenue']==[6541,24080]
assert z['warehouse_rent_reported']==120000 and z['warehouse_period']=='ambiguous' and z['warehouse_payment'] is None
assert d['navigation']['packets']==1341 and d['navigation']['json_records']==1343 and d['navigation']['blob_paths']==4032
assert d['dataset']['screened']==74 and not d['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
for key in ('owner_parami','owner_practice_supplement','owner_dignity_clarification'):
 f=d[key];assert len(f['repo_crosslinks'])==11 and len({x['repo'] for x in f['repo_crosslinks']})==11 and all(x['exact'] and x['owner'] and len(x['blob'])==40 for x in f['repo_crosslinks'])
assert all(x['central_link'] for x in d['owner_dignity_clarification']['repo_crosslinks'])
print('R227 upper frontier exact 84/66, 180 prior conditions, A11/B5, all three ethics 11/11')
