import json
from pathlib import Path
p=Path(__file__).parent/'datasets'/'LM-PEACE-PROCUREMENT-STAGE-SCOPE-R74.json'
d=json.loads(p.read_text()); s=d['synthetic']
for x in s['cases']:
    result='comparative_only' if x['tender_id']==x['award_id']==x['completion_id'] and x['access_confirmed'] else 'hold'
    assert result==x['expected']
assert all(s[k] is None for k in ['actual_completion','actual_site_access','actual_site_water_right','actual_permission'])
print('R74 procurement stage and site access scope controls pass')
