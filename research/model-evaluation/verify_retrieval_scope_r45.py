import json,re,math
from pathlib import Path
p=Path(__file__).with_name('retrieval_scope_fixture_r45.json')
d=json.loads(p.read_text(encoding='utf-8')); docs=d['docs']; qs=d['queries']; assert len(docs)==8 and len(qs)==12
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) and x['primary']['url'].startswith('https://') for x in docs)
def tok(s): return re.findall('[a-z0-9]+',s.lower())
arr=[tok(x['summary']+' '+x['tags']) for x in docs]; avg=sum(map(len,arr))/len(arr)
def rank(q):
    scored=[]
    for item,words in zip(docs,arr):
        score=0.0
        for t in sorted(set(tok(q))):
            df=sum(t in w for w in arr); tf=words.count(t)
            if tf: score+=math.log(1+(len(arr)-df+.5)/(df+.5))*tf*2.2/(tf+1.2*(.25+.75*len(words)/avg))
        if score>0: scored.append((score,item['id']))
    return sorted(scored,key=lambda r:(-r[0],r[1]))
by_id={x['id']:x for x in docs}; actual=[]
for q in qs:
    r=rank(q['text']); top=r[0][1] if r else None
    a=q['anchor']; gate='held_no_anchor' if a is None else 'held_no_match' if top is None else 'held_anchor_mismatch' if top!=a else 'held_source' if by_id[a]['state']=='held' else 'scope_only'
    if q['expected_top'] is not None: assert top==q['expected_top']
    assert gate==q['expected_gate']; actual.append(dict(id=q['id'],top=top,gate=gate,authority=False))
assert actual==d['actual_v8']; assert sum(r['gate']=='scope_only' for r in actual)==8 and not any(r['authority'] for r in actual)
print('R45 lexical scope baseline: 12/12 gate outcomes match, 8 scope-only and 4 held, no model inference.')
