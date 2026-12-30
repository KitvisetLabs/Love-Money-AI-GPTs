import json
from fractions import Fraction as F
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-DIGITAL-WELFARE-SCOPE-R56.json').read_text())
for r in d['rows']:
 assert 0<=r['delivered']<=r['enrolled']
 assert F(r['delivered'],r['enrolled'])==F(r['conditional_delivery'])
 if r['eligible'] is None: assert r['eligible_delivery'] is None
 else:
  assert r['enrolled']<=r['eligible']
  assert F(r['delivered'],r['eligible'])==F(r['eligible_delivery'])
assert d['kenya_reported_shares']['long']!=d['kenya_reported_shares']['short']
assert d['actual_eligibility'] is None and d['actual_exclusion_rate'] is None and d['actual_identity_records']==d['actual_payments']==0 and not d['operational_authority']
print('R56 inclusive denominator distinction; no real people, payments or authority.')
