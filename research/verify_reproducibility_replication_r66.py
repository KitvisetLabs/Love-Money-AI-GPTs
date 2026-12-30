import json
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-REPRODUCIBILITY-REPLICATION-SCOPE-R66.json').read_text());s=r['synthetic'];a=s['original'];b=s['new_synthetic_sample'];t=F(s['declared_mean_tolerance'])
assert F(sum(a['values']),len(a['values']))==a['mean'] and F(sum(b['values']),len(b['values']))==b['mean']
assert s['computational_replay']['same_data'] and s['conditional_replay_pass']==(abs(a['mean']-s['computational_replay']['mean'])<=t)
assert s['conditional_new_sample_pass']==(abs(a['mean']-b['mean'])<=t)==False and s['actual_replication'] is None and s['actual_real_effect'] is None
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r66.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['partial_queries']==1
print('R66 reproducibility and screened coverage checks passed')
