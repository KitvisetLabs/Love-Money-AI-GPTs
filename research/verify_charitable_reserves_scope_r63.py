import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-CHARITABLE-RESERVES-SCOPE-R63.json').read_text());s=r['synthetic']
assert s['total_assets']==s['restricted']+s['unrestricted']
assert s['free_reserves']==s['unrestricted']-s['operational_fixed']-s['designated_essential']-s['unprovided_commitments']
assert s['conditional_months']==s['free_reserves']/s['eligible_monthly_burden']==2
assert s['naive_months']==s['total_assets']/s['eligible_monthly_burden']==10
assert s['actual_fund_reserves'] is None and s['actual_legal_status'] is None
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r63.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==26
print('R63 reserve and screened coverage controls passed')
