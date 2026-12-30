import json
from pathlib import Path
p=Path(__file__).with_name('LM-COMMUNICATION-LAYERS-R54.json')
d=json.loads(p.read_text())
rows={x['id']:x for x in d['rows']}
def score(vec,w):
 if len(vec)!=len(w) or any(x is None for x in vec): return None
 return sum(x*y for x,y in zip(vec,w))
a,b=rows['balanced_A']['vector'],rows['balanced_B']['vector']
assert sum(a)==sum(b)==8
w=d['weight_scenarios']
assert (score(a,w['objective_heavy']),score(b,w['objective_heavy']))==(29,14)
assert (score(a,w['review_heavy']),score(b,w['review_heavy']))==(11,26)
assert all(score(rows[k]['vector'],w['objective_heavy']) is None for k in ('objective_only','all_missing'))
assert all(x['complete']==all(y is not None for y in x['vector']) for x in d['rows'])
assert d['actual_model_runs']==0 and d['actual_human_review'] is None and d['actual_moral_capacity'] is None and not d['operational_authority']
print('R54 synthetic layer control: tie and conditional rank reversal; unknown remains unknown.')
