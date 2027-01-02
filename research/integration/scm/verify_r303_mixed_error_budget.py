import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r303-scm-mixed-error-budget.json').read_text());assert len(r['rows'])==36
for x in r['rows']:
 g,d=F(x['gamma']),F(x['delta']);c=0 if d==0 else 4 if d>=5 else 2 if g+d>=5 else 0;o=0 if d==0 else 4 if d>5 else 2 if g+d>5 else 0
 assert x['closed']==[-c,c] and x['open']==[-o,o]
for k in ('witness_closed_two','witness_closed_four','witness_open_four'):
 w=r[k];g=F(w['g']);assert abs(g)<=F(w['gamma']);a=[F(v)+g+F(e) for v,e in zip(r['recorded_A'],w['A_row_error'])];b=[F(v)+g+F(e) for v,e in zip(r['recorded_B'],w['B_row_error'])];assert all(abs(F(e))<=F(w['delta']) for e in w['A_row_error']+w['B_row_error']);f=lambda z:45<z<55 if k.startswith('witness_open') else 45<=z<=55;assert sum(map(f,b))-sum(map(f,a))==w['contrast']
assert r['actual_gamma'] is r['actual_delta'] is r['actual_sensing'] is None
print('R303 mixed error toy thresholds and witnesses passed')
