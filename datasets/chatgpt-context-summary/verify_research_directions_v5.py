import json,re
from pathlib import Path
p=Path(__file__).parent
def read(n): return [json.loads(s) for s in (p/n).read_text(encoding='utf-8').splitlines() if s]
a,b,c,d,e=[read(n) for n in ('chatgpt_available_context_dataset.jsonl','research_directions_v2.jsonl','research_directions_v3.jsonl','research_directions_v4.jsonl','research_directions_v5.jsonl')]
m=json.loads((p/'research_directions_v5_manifest.json').read_text(encoding='utf-8'))
assert [len(x) for x in (a,b,c,d,e)]==[12,16,8,6,5] and len(a+b+c+d+e)==m['combined_records']==47
assert len({r['record_id'] for r in a+b+c+d+e})==47 and len({r['topic'] for r in b+c+d+e})==35
assert all(set(r)==set(m['fields']) and r['kind'] in ('owner_directive','owner_concept') for r in e)
assert all(r['publication']=='owner-approved screened research summary only' and 'not externally verified' in r['evidence_status'] and 'no automatic training' in r['license'] for r in e)
assert all(not re.search(r'https?://|@|[0-9]{10,}',r['summary']+r['boundary']+r['next']+r['source_scope']) for r in e)
assert m['coverage']['complete_account_export'] is False
print('5 screened supplemental records; 47 combined, incomplete account coverage; no raw chat.')
