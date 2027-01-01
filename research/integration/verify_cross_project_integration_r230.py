import json,pathlib
from fractions import Fraction as F
from itertools import combinations
p=pathlib.Path(__file__).parent;ledger=json.loads((p/'cross_project_integration_r230.json').read_text());a=json.loads((p/'core_research_round_r230.json').read_text());b=json.loads((p/'special_research_round_r230.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==ledger['core_queue'] and b==ledger['special_queue']
assert len(ledger['pins'])==46 and len({x['repo'] for x in ledger['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in ledger['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and ledger['prior']['historical_pins_reread']==46 and ledger['prior']['mismatch']==0
z=ledger['independent_checks'];sc=ledger['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2784,64,2720,96)
assert z['scm_frozen_margins_exact'] and z['coupled_warning_count']==0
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
dot=lambda a,b:sum(x*y for x,y in zip(a,b));rows=z['scm_coupled_rows'];con=mins=maxs=stat=0
for r in rows:
 q,t=map(F,r['q']);A,va=poly(q,r['rectangle'][0],r['external_ratios'][0]);B,vb=poly(t,r['rectangle'][1],r['external_ratios'][1]);d0,d1=r['direction_endpoints'];delta=[b-a for a,b in zip(d0,d1)];w0,w1=map(F,r['weight_endpoints']);dw=w1-w0
 lin=lambda V:{(dot(d0,v),dot(delta,v)) for v in V}
 la,lb=lin(A),lin(B);kn={F(0),F(1)}
 for L in la,lb:
  for (a,b),(c,e) in combinations(L,2):
   if b!=e:
    k=F(c-a,b-e)
    if 0<k<1:kn.add(k)
 knots=sorted(kn);cand=set(kn);stationary=set()
 sp=lambda L,t:max(a+t*b for a,b in L)
 act=lambda L,t:max(L,key=lambda z:z[0]+t*z[1])
 w=lambda t:w0+t*dw
 f=lambda t:w(t)*sp(la,t)+(1-w(t))*sp(lb,t)
 for l,h in zip(knots,knots[1:]):
  mid=(l+h)/2;a,b=act(la,mid);c,e=act(lb,mid);Bcoef=e+w0*(b-e)+dw*(a-c);Ccoef=dw*(b-e)
  if Ccoef:
   k=-Bcoef/(2*Ccoef)
   if l<k<h:cand.add(k);stationary.add(k)
 lo,hi=min(map(f,cand)),max(map(f,cand));assert [lo,hi]==list(map(F,r['interval']))
 rlo,rhi=map(F,r['rectangle_interval']);assert rlo<=lo<=hi<=rhi
 for name,val in [('minimum',lo),('maximum',hi)]:
  v=r[name];t=F(v['t']);assert 0<=t<=1 and w(t)==F(v['w']);di=[a+t*b for a,b in zip(d0,delta)];a,b=[list(map(F,y)) for y in v['stratum_witnesses']]
  assert va(*a) and vb(*b) and dot(di,a)==sp(la,t) and dot(di,b)==sp(lb,t) and f(t)==val==F(v['support'])
 for k in map(F,r['stationary_points']):assert k in stationary or k in kn
 contraction=lo>rlo or hi<rhi;imin=lo<min(f(F(0)),f(F(1)));imax=hi>max(f(F(0)),f(F(1)))
 assert contraction==r['strict_rectangle_contraction'] and imin==r['strict_interior_min'] and imax==r['strict_interior_max']
 con+=contraction;mins+=imin;maxs+=imax;stat+=len(r['stationary_points'])
assert len(rows)==96 and (con,mins,maxs,stat)==(74,9,3,7)
assert len(z['scm_joint90_cases'])==12 and sum(r['decisivePositiveMajority'] for r in z['scm_joint90_cases'])==6
assert z['fiscal_rounding_rows']==6 and z['pg_dated_nominal_rai']==10 and z['pg_actual'] is None
assert ledger['navigation']['packets']==1359 and ledger['navigation']['json_records']==1361 and ledger['navigation']['blob_paths']==4086
assert ledger['dataset']['screened']==74 and not ledger['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(ledger['review'])==4 and all(x['unmerged'] for x in ledger['review']) and ledger['prior_ci']['success']
n=ledger['noncoercion_additive'];assert n['KC']['expected']['strict']==1 and n['KC']['expected']['cases']==8 and n['LMH']['actual_people']==0 and n['LMH']['adverse_holds']==10
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R230 96 exact coupled paths; independent A/B lanes and review ethics')
