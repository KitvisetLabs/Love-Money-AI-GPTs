import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-COOPERATIVE-VOTE-TRANSACTION-SCOPE-R64.json').read_text());s=r['synthetic']
assert s['members']==len(s['votes'])==3 and len(set(s['votes']))==1
assert sum(s['capital'])==sum(s['transactions'])==100
assert s['conditional_transaction_allocation']==[x*s['assumed_allocatable_surplus']//100 for x in s['transactions']]
assert s['conditional_capital_allocation']==[x*s['assumed_allocatable_surplus']//100 for x in s['capital']]
assert s['conditional_transaction_allocation']!=s['conditional_capital_allocation'] and all(s[k] is None for k in ('actual_votes','actual_surplus','actual_legal_form'))
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r64.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==24
print('R64 cooperative weights and screened coverage controls passed')
