import json,re
from pathlib import Path
p=Path(__file__).parent
def read(n): return [json.loads(s) for s in (p/n).read_text(encoding='utf-8').splitlines() if s]
a,b,c,d=[read(n) for n in ('chatgpt_available_context_dataset.jsonl','research_directions_v2.jsonl','research_directions_v3.jsonl','research_directions_v4.jsonl')]
m=json.loads((p/'research_directions_v4_manifest.json').read_text(encoding='utf-8'))
assert [len(x) for x in (a,b,c,d)]==[12,16,8,6] and len(a+b+c+d)==m['combined_records']==42
assert len({r['record_id'] for r in a+b+c+d})==42 and len({r['topic'] for r in b+c+d})==30
assert all(set(r)==set(m['fields']) and r['kind'] in ('owner_directive','owner_concept') for r in d)
assert all(r['publication']=='owner-approved screened research summary only' and 'not externally verified' in r['evidence_status'] and 'no automatic training' in r['license'] for r in d)
assert all(not re.search(r'https?://|@|[0-9]{10,}',r['summary']+r['boundary']+r['next']+r['source_scope']) for r in d)
assert m['coverage']['complete_account_export'] is False
print('6 screened supplemental records; 42 combined, incomplete account coverage; no raw chat.')
