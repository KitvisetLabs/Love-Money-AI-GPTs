import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'/'LM-PEACE-PLACE-SCOPE-R73.json'
d=json.loads(p.read_text()); q=d['public_source']; s=d['synthetic']
assert q['ban_du_listed_rai']+q['si_sawang_listed_rai']==q['district_listed_rai']
assert F(q['ban_du_listed_rai'],q['district_listed_rai'])==F(q['conditional_ban_du_share'])
for x in s['sites']:
    result='comparative_review_only' if x['public_admin_row'] and x['parcel_verified'] and x['independent_consent'] else 'hold'
    assert result==x['expected']
assert all(s[k] is None for k in ['actual_site_rights','actual_construction_permission','actual_peace_effect'])
print('R73 site transfer scope controls pass')
