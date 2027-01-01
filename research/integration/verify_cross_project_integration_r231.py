import json,pathlib
from fractions import Fraction as F
from itertools import combinations
p=pathlib.Path(__file__).parent;ledger=json.loads((p/'cross_project_integration_r231.json').read_text());a=json.loads((p/'core_research_round_r231.json').read_text());b=json.loads((p/'special_research_round_r231.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==ledger['core_queue'] and b==ledger['special_queue']
assert len(ledger['pins'])==46 and len({x['repo'] for x in ledger['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in ledger['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and ledger['prior']['historical_pins_reread']==46 and ledger['prior']['mismatch']==0
z=ledger['independent_checks'];sc=ledger['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2848,64,2784,96)
assert z['scm_frozen_margins_exact'] and z['corridor_warning_count']==0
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
dot=lambda a,b:sum(x*y for x,y in zip(a,b));rows=z['scm_corridor_rows'];ex=co=0
for r in rows:
 q,t=map(F,r['q']);A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1]);d0,d1=r['direction_endpoints'];delta=[b-a for a,b in zip(d0,d1)];w0,w1=map(F,r['weight_endpoints']);dw=w1-w0;epsilon=F(r['epsilon']);L,H=min(w0,w1),max(w0,w1)
 lin=lambda V:{(dot(d0,v),dot(delta,v)) for v in V}
 la,lb=lin(A),lin(B);kn={F(0),F(1)}
 for X in la,lb:
  for (a,b),(c,e) in combinations(X,2):
   if b!=e:
    k=F(c-a,b-e)
    if 0<k<1:kn.add(k)
 for k in [(L+epsilon-w0)/dw,(H-epsilon-w0)/dw]:
  if 0<k<1:kn.add(k)
 knots=sorted(kn);sp=lambda X,t:max(a+t*b for a,b in X);act=lambda X,t:max(X,key=lambda z:z[0]+t*z[1])
 edge=lambda t,e:max(L,w0+dw*t-epsilon) if e=='lower' else min(H,w0+dw*t+epsilon)
 f=lambda t,e:edge(t,e)*sp(la,t)+(1-edge(t,e))*sp(lb,t)
 vals=[]
 for ed in ('lower','upper'):
  cand=set(kn)
  for l,h in zip(knots,knots[1:]):
   t=(l+h)/2;a,b=act(la,t);c,e=act(lb,t);inter=w0-epsilon if ed=='lower' else w0+epsilon
   raw=inter+dw*t;clipped=raw<L if ed=='lower' else raw>H
   W=(L if ed=='lower' else H) if clipped else inter;S=0 if clipped else dw
   Bcoef=e+W*(b-e)+S*(a-c);Ccoef=S*(b-e)
   if Ccoef:
    z0=-Bcoef/(2*Ccoef)
    if l<z0<h:cand.add(z0)
  vals.extend(f(t,ed) for t in cand)
 lo,hi=min(vals),max(vals);assert [lo,hi]==list(map(F,r['interval']))
 pl,ph=map(F,r['path_interval']);rl,rh=map(F,r['rectangle_interval']);assert rl<=lo<=pl<=ph<=hi<=rh
 for name,target in [('minimum',lo),('maximum',hi)]:
  v=r[name];t=F(v['t']);ed=v['edge'];assert 0<=t<=1 and F(v['w'])==edge(t,ed)
  di=[a+t*b for a,b in zip(d0,delta)];a,b=[list(map(F,y)) for y in v['stratum_witnesses']]
  assert va(*a) and vb(*b) and dot(di,a)==sp(la,t) and dot(di,b)==sp(lb,t) and f(t,ed)==target==F(v['support'])
 expands=lo<pl or hi>ph;contracts=lo>rl or hi<rh
 assert expands==r['strict_path_expansion'] and contracts==r['strict_rectangle_contraction'];ex+=expands;co+=contracts
assert len(rows)==192 and (ex,co)==(148,148)
assert len(z['scm_coverage_grid'])==12 and all(len(r['thresholds'])==4 for r in z['scm_coverage_grid'])
assert z['fiscal_aggregate_range']==[30618,30624] and z['pg_district_participants']==42 and z['pg_district_rai']==283 and z['pg_actual'] is None
assert ledger['navigation']['packets']==1365 and ledger['navigation']['json_records']==1367 and ledger['navigation']['blob_paths']==4104
assert ledger['dataset']['screened']==74 and not ledger['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(ledger['review'])==4 and all(x['unmerged'] for x in ledger['review']) and ledger['prior_ci']['success']
n=ledger['noncoercion_additive'];assert n['KC']['expected']['strict']==2 and n['KC']['expected']['cases']==8 and n['LMH']['actual_people']==0 and n['LMH']['adverse_holds']==11
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R231 clipped corridor exact 192 profiles and nested bounds; independent source queues')
