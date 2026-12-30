import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-PROVENANCE-ENTITY-ACTIVITY-SCOPE-R68.json').read_text());s=r['synthetic']
for x in s['cases']:
 observed=x['input']==s['input_entity'] and x['output']==s['output_entity'] and x['input']!=x['output'] and x['activity']==s['activity'] and x['attributed_agent']==s['agent']
 assert observed==x['expected']
assert sum(x['expected'] for x in s['cases'])==1 and all(s[k] is None for k in ('actual_provenance_authority','actual_training_rights','actual_external_agent_access'))
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r68.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==15
print('R68 typed provenance and screened coverage checks passed')
