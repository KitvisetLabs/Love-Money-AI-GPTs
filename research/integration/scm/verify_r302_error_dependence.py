import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r302-scm-error-dependence.json').read_text())
for z in r['rows']:
 e=F(z['epsilon']);assert z['common']==[0,0]
 for typ,active in [('closed',e>=5),('open',e>5)]:
  assert z[typ+'_arm']==([-2,2] if active else [0,0]) and z[typ+'_row']==([-4,4] if active else [0,0])
assert r['closed_offset_intervals_60'][1]<r['closed_offset_intervals_40'][0]
y=lambda x:int(45<=x<=55);a=r['recorded_A'];w=r['witness_closed_arm'];assert sum(y(x+w['offset_B'])-y(x+w['offset_A']) for x in a)==2
assert r['actual_error_dependence'] is r['actual_threshold'] is r['actual_sensing'] is None
print('R302 common/arm/row synthetic bounds passed')
