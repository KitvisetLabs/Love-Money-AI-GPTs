import json,pathlib
from fractions import Fraction as F
from itertools import combinations
p=pathlib.Path(__file__).parent;ledger=json.loads((p/'cross_project_integration_r232.json').read_text());a=json.loads((p/'core_research_round_r232.json').read_text());b=json.loads((p/'special_research_round_r232.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==ledger['core_queue'] and b==ledger['special_queue']
assert len(ledger['pins'])==46 and len({x['repo'] for x in ledger['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in ledger['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and ledger['prior']['historical_pins_reread']==46 and ledger['prior']['mismatch']==0
z=ledger['independent_checks'];sc=ledger['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2912,64,2848,96)
assert z['scm_frozen_margins_exact'] and z['recovery_warning_count']==0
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
dot=lambda a,b:sum(x*y for x,y in zip(a,b));rows=z['scm_recovery_rows'];hist={};zeros=checks=0
for r in rows:
 q,t=map(F,r['q']);A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1]);d0,d1=r['direction_endpoints'];dd=[b-a for a,b in zip(d0,d1)];w0,w1=map(F,r['weight_endpoints']);ws=[min(w0,w1),max(w0,w1)]
 lin=lambda V:{(dot(d0,v),dot(dd,v)) for v in V}
 la,lb=lin(A),lin(B);kn={F(0),F(1)}
 for X in la,lb:
  for (a,b),(c,e) in combinations(X,2):
   if b!=e:
    t=F(c-a,b-e)
    if 0<t<1:kn.add(t)
 sp=lambda X,t:max(a+t*b for a,b in X)
 f=lambda t,w:w*sp(la,t)+(1-w)*sp(lb,t)
 center=lambda t:w0+t*(w1-w0)
 vals=[f(t,w) for t in kn for w in ws];targets={'min':min(vals),'max':max(vals)};eps=[]
 for e in r['thresholds']:
  target=targets[e['endpoint']];dist=[]
  for t in kn:
   v=[f(t,w) for w in ws]
   if v==[target,target]:dist.append(F(0))
   else:
    for w,h in zip(ws,v):
     if h==target:dist.append(abs(w-center(t)))
  # Fixed-weight level-set intervals are affine; endpoints suffice for distance from monotone center.
  minimum=min(dist);assert minimum==F(e['minimum_epsilon']) and F(e['target'])==target
  t,w=F(e['t']),F(e['w']);assert 0<=t<=1 and ws[0]<=w<=ws[1] and F(e['center'])==center(t) and abs(w-center(t))==minimum
  di=[a+t*b for a,b in zip(d0,dd)];a,b=[list(map(F,y)) for y in e['stratum_witnesses']]
  assert va(*a) and vb(*b) and dot(di,a)==sp(la,t) and dot(di,b)==sp(lb,t) and f(t,w)==target
  eps.append(minimum);zeros+=minimum==0
  for src in r['prior']:
   hit=F(src['interval'][0 if e['endpoint']=='min' else 1])==target
   assert hit==(F(src['epsilon'])>=minimum);checks+=1
 assert max(eps)==F(r['full_recovery_epsilon'])
 h=r['full_recovery_epsilon'];hist[h]=hist.get(h,0)+1
assert len(rows)==96 and zeros==100 and checks==384 and hist=={'0':22,'1/5':37,'3/5':37}
assert len(z['scm_joint_all_cases'])==12 and sum(r['jointAllMajorityPossible'] for r in z['scm_joint_all_cases'])==6
assert z['fiscal_scope_n']==[5,6] and z['pg_group_mean']==7.8875 and z['pg_actual'] is None
assert ledger['navigation']['packets']==1371 and ledger['navigation']['json_records']==1373 and ledger['navigation']['blob_paths']==4122
assert ledger['dataset']['screened']==74 and not ledger['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(ledger['review'])==4 and all(x['unmerged'] for x in ledger['review']) and ledger['prior_ci']['success']
n=ledger['noncoercion_additive'];assert n['KC']['expected']['strict']==2 and n['KC']['expected']['cases']==9 and n['LMH']['actual_people']==0 and n['LMH']['adverse_holds']==11
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R232 exact endpoint recovery thresholds, 384 prior checks and distinct A/B evidence')
