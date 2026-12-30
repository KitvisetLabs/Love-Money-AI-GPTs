import json,re
from pathlib import Path
p=Path(__file__).parent
names=['chatgpt_available_context_dataset.jsonl']+[f'research_directions_v{i}.jsonl' for i in range(2,16)]
r=[[json.loads(s) for s in (p/n).read_text(encoding='utf-8').splitlines() if s] for n in names]
m=json.loads((p/'research_directions_v15_manifest.json').read_text(encoding='utf-8'))
assert list(map(len,r))==[12,16,8,6,5,3,2,1,1,1,1,1,1,1,1] and sum(map(len,r))==m['combined_records']==60
assert len({x['record_id'] for a in r for x in a})==60
assert len({x['topic'] for a in r[1:] for x in a})==48
assert all(set(x)==set(m['fields']) and x['kind']=='owner_concept' and 'not externally verified' in x['evidence_status'] and 'no automatic training' in x['license'] for x in r[-1])
assert all(not re.search(r'https?://|@|[0-9]{10,}',x['summary']+x['boundary']+x['next']+x['source_scope']) for x in r[-1])
assert m['coverage']['complete_account_export'] is False and m['coverage']['truncated_windows']==1
print('1 additional screened direction; 60 combined; incomplete account coverage.')
