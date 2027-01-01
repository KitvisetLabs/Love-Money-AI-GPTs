import json,pathlib
from fractions import Fraction as F
from itertools import combinations
p=pathlib.Path(__file__).parent;d=json.loads((p/'cross_project_integration_r228.json').read_text());a=json.loads((p/'core_research_round_r228.json').read_text());b=json.loads((p/'special_research_round_r228.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==d['core_queue'] and b==d['special_queue']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
z=d['independent_checks'];sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2656,64,2592,96)
assert z['scm_frozen_margins_exact'] and z['support_warning_count']==0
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
rows=z['scm_support_rows'];checks=count=0
for r in rows:
 q,t=map(F,r['q']);u,v=r['direction'];dot=lambda x:u*x[0]+v*x[1]
 A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1])
 h0=max(map(dot,A));h1=max(map(dot,B));assert [h0,h1]==list(map(F,r['stratum_supports'])) and h0-h1==F(r['weight_slope'])
 p0,p1=[list(map(F,x)) for x in r['stratum_witnesses']];assert va(*p0) and vb(*p1) and dot(p0)==h0 and dot(p1)==h1
 for wrow in r['values']:
  w=F(wrow['w']);h=w*h0+(1-w)*h1;witness=[w*x+(1-w)*y for x,y in zip(p0,p1)];assert h==F(wrow['support']) and witness==list(map(F,wrow['witness'])) and dot(witness)==h;count+=1
 for prev in r['prior']:
  w=F(prev['w']);upper=[tuple(map(F,x)) for x in prev['upper']];m=w*F(r['rectangle'][0][0])+(1-w)*F(r['rectangle'][1][0]);verts=upper+[(upper[0][0],m),(upper[-1][0],m)]
  assert max(map(dot,verts))==w*h0+(1-w)*h1;checks+=1
assert len(rows)==48 and count==336 and checks==144
assert len(z['scm_threshold_cases'])==12 and sum(r['scope']=='lambda>threshold' and r['break_even']=='83/567' for r in z['scm_threshold_cases'])==1
assert z['pg_later_rai']==60 and z['pg_later_members']==35 and z['pg_historical_present_members'] is None and z['pg_actual'] is None
assert d['navigation']['packets']==1347 and d['navigation']['json_records']==1349 and d['navigation']['blob_paths']==4050
assert d['dataset']['screened']==74 and not d['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
for key in ('owner_parami','owner_practice_supplement','owner_dignity_clarification'):
 f=d[key];assert len(f['repo_crosslinks'])==11 and len({x['repo'] for x in f['repo_crosslinks']})==11 and all(x['exact'] and x['owner'] and len(x['blob'])==40 for x in f['repo_crosslinks'])
print('R228 support 336 exact values, 144 frontier checks, independent queues and ethics retained')
