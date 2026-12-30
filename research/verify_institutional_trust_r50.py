import json
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-INSTITUTIONAL-TRUST-R50.json').read_text())
b=d['balanced_18'];assert b['years']==[2021,2023,2025]
for k in ('voice','participation_confidence','education'):
 x=b[k]; assert [a-c for a,c in zip(x['high'],x['low'])]==x['gap']
f=b['financial_concern']; assert [a-c for a,c in zip(f['less'],f['more'])]==f['gap']
a=b['age']; assert [x-y for x,y in zip(a['older'],a['young'])]==a['gap_older_minus_young']
assert b['voice']['gap'][-1]-b['voice']['gap'][0]==4 and f['gap'][-1]-f['gap'][0]==0 and a['gap_older_minus_young'][-1]-a['gap_older_minus_young'][0]==-8
for k in ('overlapping_29_voice','all_wave_voice'):
 x=d[k]; assert [a-b for a,b in zip(x['high'],x['low'])]==x['gap']
assert d['all_wave_voice']['gap'][-1]-d['all_wave_voice']['gap'][-2]==-1 and d['overlapping_29_voice']['gap'][-1]-d['overlapping_29_voice']['gap'][-2]==0
assert all(d[k] is None for k in ('actual_causal_effect','actual_KC_outcome','actual_Thailand_population','individual_transition'))
print('R50 source arithmetic, comparable-country and counterexample checks passed; no causal result.')
