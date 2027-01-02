import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r304-scm-asymmetric-error-budget.json').read_text());assert len(r['rows'])==125
for x in r['rows']:
 g,A,B=x['gamma'],x['delta_A'],x['delta_B'];events={F(-g),F(g)}
 for rec in (40,60):
  for d in (A,B):
   for k in (45,55):
    for s in (-1,1):
     v=F(k-rec+s*d)
     if -g<=v<=g:events.add(v)
 xs=sorted(events);probes=sorted(events|{(a+b)/2 for a,b in zip(xs,xs[1:])});assert len(probes)==x['breakpoint_probes']
 for typ in ('closed','open'):
  def arm(t,d):
   intervals=[(rec+t-d,rec+t+d) for rec in r['recorded']]
   return (sum((a>=45 and b<=55) if typ=='closed' else (a>45 and b<55) for a,b in intervals),sum((a<=55 and b>=45) if typ=='closed' else (a<55 and b>45) for a,b in intervals))
  vals={t:(arm(t,B)[0]-arm(t,A)[1],arm(t,B)[1]-arm(t,A)[0]) for t in probes};lo=min(v[0] for v in vals.values());hi=max(v[1] for v in vals.values());assert x[typ]['bounds']==[lo,hi]
  a,b=map(F,x[typ]['g_witness']);assert vals[a][0]==lo and vals[b][1]==hi
assert r['actual_gamma'] is r['actual_delta_A'] is r['actual_delta_B'] is r['actual_sensing'] is None
print('R304 125 synthetic signed interval profiles passed')
