import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'/'LM-PEACE-PARTICIPATION-DENOMINATOR-SCOPE-R72.json'
d=json.loads(p.read_text()); q=d['public_source']; s=d['synthetic']
assert F(q['confirmed'],q['eligible'])==F(q['conditional_eligible_confirmed_ratio'])
assert F(q['baseline']-q['endline'],q['baseline'])==F(q['conditional_baseline_attrition'])
assert F(q['any_intervention_session'],q['complete_intervention'])==F(q['conditional_complete_intervention_attendance'])
for r in s['rows']:
    assert 0<=r['attended']<=r['confirmed']<=r['eligible']
    assert F(r['attended'],r['confirmed'])==F(r['attended_over_confirmed'])
    assert F(r['attended'],r['eligible'])==F(r['attended_over_eligible'])
assert F(s['rows'][0]['attended_over_confirmed'])>F(s['rows'][1]['attended_over_confirmed'])
assert F(s['rows'][0]['attended_over_eligible'])<F(s['rows'][1]['attended_over_eligible'])
assert all(s[k] is None for k in ['actual_KC_reach','actual_KC_capacity','actual_peace_effect'])
print('R72 peace participation denominator scope controls pass')
