import json,re
from pathlib import Path
p=Path(__file__).parent
m=json.loads((p/'research_directions_v2_manifest.json').read_text(encoding='utf-8'))
rows=[json.loads(x) for x in (p/'research_directions_v2.jsonl').read_text(encoding='utf-8').splitlines() if x]
assert len(rows)==m['records']==16 and m['combined_records']==28
assert len({r['record_id'] for r in rows})==len(rows)
assert all(set(r)==set(m['fields']) and r['kind'] in ('owner_directive','owner_concept') for r in rows)
assert all(r['publication']=='owner-approved screened research summary only' and 'not externally verified' in r['evidence_status'] for r in rows)
assert all(not re.search(r'https?://|@|[0-9]{10,}',r['summary']+r['boundary']+r['next']) for r in rows)
assert m['coverage']['complete_account_export'] is False
assert len((p/'chatgpt_available_context_dataset.jsonl').read_text(encoding='utf-8').splitlines())==12
print('16 reviewed research direction records; 28 combined, incomplete coverage; no raw transcript.')
