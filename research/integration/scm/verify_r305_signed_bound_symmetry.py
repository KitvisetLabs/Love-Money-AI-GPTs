import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r305-scm-signed-bound-symmetry.json').read_text());rows=r['rows'];lookup={(x['gamma'],x['delta_A'],x['delta_B']):x for x in rows}
assert len(rows)==len(lookup)==125
for x in rows:
 y=lookup[x['gamma'],x['delta_B'],x['delta_A']]
 for k in ('closed','open'):
  assert x[k]==[-y[k][1],-y[k][0]] and [F(z,4) for z in x[k]]==list(map(F,x[k+'_normalized'])) and x['swap_'+k+'_match']
s=r['summary'];assert sum(x['closed'][0]!=-x['closed'][1] for x in rows)==s['closed_asym']==68 and sum(x['open'][0]!=-x['open'][1] for x in rows)==s['open_asym']==60 and sum(x['closed']!=x['open'] for x in rows)==s['closed_open_different']==65
assert r['actual_effect'] is r['actual_calibration'] is r['actual_sensing'] is None
print('R305 all125 closed/open signed arm-swap witnesses passed')
