import json
from fractions import Fraction as F
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-EVENT-CONFOUNDING-STRATA-SCOPE-R65.json').read_text());s=r['synthetic'];rows=s['strata']
for k in ('A','B'):
 assert s['raw_'+k]==[sum(row[k][i] for row in rows) for i in range(2)]
 assert F(s['equal_stratum_mean_'+k])==sum(F(*row[k]) for row in rows)/len(rows)
assert F(*s['raw_A'])>F(*s['raw_B']) and all(F(*row['A'])<F(*row['B']) for row in rows)
assert F(s['equal_stratum_mean_A'])<F(s['equal_stratum_mean_B']) and all(s[k] is None for k in ('actual_assignment_mechanism','actual_causal_effect','actual_real_policy'))
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r65.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==15
print('R65 synthetic stratum falsification and screened coverage checks passed')
