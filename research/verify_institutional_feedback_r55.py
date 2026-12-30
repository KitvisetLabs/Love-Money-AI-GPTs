import json
from fractions import Fraction as F
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-INSTITUTIONAL-FEEDBACK-R55.json').read_text())
for r in d['rows']:
 a,b,x=map(F,(r['a'],r['b'],r['x0']))
 for _ in range(4): x=a*x+b
 assert x==F(r['expected_x4'])
 assert (b/(1-a) if a!=1 else None)==(F(r['fixed_point']) if r['fixed_point'] else None)
 if abs(a)<1: assert abs(a*(F(3)-F(2)))<abs(F(3)-F(2))
assert d['sources'][0]['endpoint']!=d['sources'][1]['endpoint']
assert d['actual_parameter_estimate'] is None and d['actual_institution_prediction'] is None
assert not any(d[k] for k in ('individual_claims','proven_supernatural_mechanism','operational_authority'))
print('R55 conditional feedback arithmetic, unlike empirical endpoints, no individual claims.')
