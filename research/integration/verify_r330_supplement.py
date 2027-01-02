from pathlib import Path
from fractions import Fraction as F
import json
w=json.loads(Path('research/integration/LM_STRATEGY_G4_R330_FEEDBACK_COVERAGE.json').read_text());z=json.loads(Path('research/integration/scm/2027-01-02-r330-fixed-marginal-dependence.json').read_text());assert not w['ratings_required_for_service'] and w['offline_assisted_fallback'] and w['actual_local_access'] is None
for r in w['hypothetical']:assert r['bounds']==[r['positive'],r['positive']+r['cases']-r['rated']]
x=[1,1,0,0];sa=lambda m:sum(v for i,v in enumerate(x) if m>>i&1)
assert [i for i,a in enumerate(z['A_masks']) if sa(a)==0]==[5] and [j for j,b in enumerate(z['B_masks']) if sa(b)==2]==[0,1]
for key,value in [('lower',F(0)),('upper',F(1,6))]:
 m=z[key];assert all(sum(row)==10 for row in m) and all(sum(row[j] for row in m)==15 for j in range(4));assert F(sum(m[5][j] for j in z['high_B_columns']),60)==value
assert max(0,F(1,6)+F(1,2)-1)==F(z['bound'][0]) and min(F(1,6),F(1,2))==F(z['bound'][1]) and F(1,6)*F(1,2)==F(z['independent']) and z['actual_effect'] is None
print('R330 optional feedback and fixed marginal dependence verified')
