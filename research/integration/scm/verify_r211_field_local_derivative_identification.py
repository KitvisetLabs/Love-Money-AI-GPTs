import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r211-field-local-derivative-identification.json').read_text())
for r in x['toy']['rows']:
 z=r['charges'];assert sum(q for _,q in z)==r['net']==0
 E=lambda t:sum(F(q)*(t-F(a))/abs(t-F(a))**3 for a,q in z)
 slope=lambda t:sum(-2*F(q)/abs(t-F(a))**3 for a,q in z)
 assert E(F(0))==F(*r['field_center']) and slope(F(0))==F(*r['first_axial_derivative_center'])
 assert E(F(1,2))==F(*r['field_at_half'])
a,b=x['toy']['rows'];assert a['field_center']==b['field_center']==[-2,1] and a['first_axial_derivative_center']==b['first_axial_derivative_center']==[0,1]
assert a['field_at_half']==[-40,9] and b['field_at_half']==[-544,225]
assert all(v is None for v in x['limits'].values());print('R211 equal local field and slope, distinct off-center fields, no physical measurement')
