import json
from pathlib import Path
r=json.loads((Path(__file__).parent/'datasets/LM-EDICT-INSTITUTION-SCOPE-R58.json').read_text());a=r['dataset_audit']
assert a['new_records']==0 and a['screened_records']==57 and not a['raw_publication'] and not a['training_rights']
for c in r['synthetic']['cases']:
 role=c['documentary_role']; claim='synthetic-transfer-only' if role=='synthetic_ledger' and c['has_amount'] and c['independent_receipt'] else {'royal_statement':'claim-only','translation_with_lacuna':'textual-hold','normative_prescription':'norm-only'}.get(role,'hold')
 assert claim==c['expected'] and not c['measured_outcome']
assert all(r['synthetic'][k] is None for k in ('actual_paid_amount','actual_office_delivery','actual_concord'))
print('R58 source roles and preservation bounded; no new dataset record or verified transfer')
