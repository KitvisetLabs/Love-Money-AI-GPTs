import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-FAIR-METADATA-ACCESS-SCOPE-R67.json').read_text());s=r['synthetic']
for x in s['cases']:
 assert (x['metadata'] and x['bytes'] and x['rights']=='declared' and x['scope'])==x['expected']
assert sum(x['expected'] for x in s['cases'])==1 and all(s[k] is None for k in ('actual_user_data_access','actual_training_rights','actual_redistribution_rights'))
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r67.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==17 and c['partial_queries']==1
print('R67 FAIR scope and screened coverage checks passed')
