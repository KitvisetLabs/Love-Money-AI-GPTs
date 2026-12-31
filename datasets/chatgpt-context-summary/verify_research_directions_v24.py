import json,re,hashlib
from pathlib import Path
p=Path(__file__).parent
m=json.loads((p/'research_directions_v24_manifest.json').read_text(encoding='utf-8'))
r=[]
for item in m['previous']:
    b=(p/item['path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()==item['blob']
    rows=[json.loads(s) for s in b.decode('utf-8').splitlines() if s]
    assert len(rows)==item['records']
    r.append(rows)
new=[json.loads(s) for s in (p/'research_directions_v24.jsonl').read_text(encoding='utf-8').splitlines() if s]
assert list(map(len,r))==[12,16,8,6,5,3,2,1,1,1,1,1,1,1,1,5,1,1,1,1,1,1,1]
assert len(new)==1==m['records'] and sum(map(len,r))+len(new)==m['combined_records']==73
assert len({x['record_id'] for a in r+[new] for x in a})==73
assert len({x['topic'] for a in r[1:]+[new] for x in a})==61
assert all(set(x)==set(m['fields']) and x['kind']=='owner_concept' and 'not externally verified' in x['evidence_status'] and 'no automatic training' in x['license'] for x in new)
assert all(not re.search(r'https?://|@|[0-9]{10,}',x['summary']+x['boundary']+x['next']+x['source_scope']) for x in new)
assert m['coverage']['complete_account_export'] is False
print('1 screened direction; 73 total; prior 23 releases byte-pinned; no full-account export.')
