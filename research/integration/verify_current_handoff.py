"""Validate current machine handoff against its exact local source ledger, not runtime."""
import hashlib,json,re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
m=json.loads((root/'CURRENT_RESEARCH_HANDOFF.json').read_text())
p=m['latest_integration']; path=root/p['path']; raw=path.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==p['blob']
d=json.loads(raw)
assert m['round']==d['round'] and m['owner']==d['research_owner']
assert len(d['pins'])==p['source_pins'] and len({x['repo'] for x in d['pins']})==p['repos']==11
assert re.fullmatch('[0-9a-f]{40}',p['commit'])
assert len(m['canonical_directions'])==11
for x in m['model_registries']:
 assert any(y['repo']==x['repo'] and y['sha']==x['commit'] and y['path']==x['path'] and y['blob']==x['blob'] for y in d['pins'])
assert len({x['blob'] for x in m['model_registries']})==1 and len(m['model_registries'])==2
c=m['model_counts']; obs=d['model']['observed']; assert (c['models'],c['full'],c['abbreviated_held'],c['code'])==(obs['models'],obs['full'],obs['abbreviated'],obs['code'])
assert not c['actual_native'] and not d['model']['authorization']
s=m['screened_dataset'];assert s['combined']==d['dataset']['screened'] and not any(s[k] for k in ('complete_account_export','raw_publication','training_rights'))
if 'coverage_audit' in s:
 a=s['coverage_audit']; assert any(y['sha']==a['commit'] and y['path']==a['path'] and y['blob']==a['blob'] for y in d['pins'])
 ar=(root/a['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(ar)).encode()+bytes([0])+ar).hexdigest()==a['blob']
 ac=json.loads(ar); assert ac['combined_records']==s['combined'] and ac['releases']==s['releases'] and ac['new_records']==a['new_records']==0 and not ac['complete_account_export']
 mr=(root/s['path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(mr)).encode()+bytes([0])+mr).hexdigest()==s['blob']
 assert json.loads(mr)['combined_records']==s['combined'] and not json.loads(mr)['coverage']['complete_account_export']
 assert ac['previous_dataset_commit']==s['commit']
else:
 assert any(y['sha']==s['commit'] and y['path']==s['path'] and y['blob']==s['blob'] for y in d['pins'])
print('Current machine handoff exact local ledger, model and screened dataset pointers passed; no runtime claim')
