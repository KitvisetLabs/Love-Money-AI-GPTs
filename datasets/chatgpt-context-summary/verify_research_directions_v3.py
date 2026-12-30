import json,re
from pathlib import Path
p=Path(__file__).parent
def rows(name):
    return [json.loads(s) for s in (p/name).read_text(encoding='utf-8').splitlines() if s]
m=json.loads((p/'research_directions_v3_manifest.json').read_text(encoding='utf-8'))
a,b,c=rows('chatgpt_available_context_dataset.jsonl'),rows('research_directions_v2.jsonl'),rows('research_directions_v3.jsonl')
assert len(a)==12 and len(b)==16 and len(c)==m['records']==8
assert len(a+b+c)==m['combined_records']==36
assert len({x['record_id'] for x in a+b+c})==36
assert len({x['topic'] for x in b+c})==24
assert all(set(x)==set(m['fields']) and x['kind'] in ('owner_directive','owner_concept') for x in c)
assert all(x['publication']=='owner-approved screened research summary only' and 'not externally verified' in x['evidence_status'] and 'no automatic training' in x['license'] for x in c)
assert all(not re.search(r'https?://|@|[0-9]{10,}',x['summary']+x['boundary']+x['next']+x['source_scope']) for x in c)
assert m['coverage']['complete_account_export'] is False
print('8 screened supplemental records; 36 combined, incomplete account coverage; no raw conversation.')
