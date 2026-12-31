import json,re,hashlib
from pathlib import Path
p=Path(__file__).parent
m=json.loads((p/'research_directions_v16_manifest.json').read_text(encoding='utf-8'))
r=[]
for item in m['previous']:
    b=(p/item['path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()==item['blob']
    rows=[json.loads(s) for s in b.decode('utf-8').splitlines() if s]
    assert len(rows)==item['records']
    r.append(rows)
new=[json.loads(s) for s in (p/'research_directions_v16.jsonl').read_text(encoding='utf-8').splitlines() if s]
assert list(map(len,r))==[12,16,8,6,5,3,2,1,1,1,1,1,1,1,1]
assert len(new)==5==m['records'] and sum(map(len,r))+len(new)==m['combined_records']==65
assert len({x['record_id'] for a in r+[new] for x in a})==65
assert len({x['topic'] for a in r[1:]+[new] for x in a})==53
assert all(set(x)==set(m['fields']) and x['kind']=='owner_directive' and 'not externally verified' in x['evidence_status'] and 'no automatic training' in x['license'] for x in new)
assert all(not re.search(r'https?://|@|[0-9]{10,}',x['summary']+x['boundary']+x['next']+x['source_scope']) for x in new)
assert m['coverage']['complete_account_export'] is False and m['coverage']['current_pass_search_calls']==0
print('5 screened directions; 65 total; prior 15 releases byte-pinned; no full-account export.')
