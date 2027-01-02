import json
from pathlib import Path
h=json.loads(Path('research/datasets/LM-HIST-REL-R392.json').read_text())
g=json.loads(Path('research/integration/LM_STRATEGY_G0_R315_FY89_BUDGET_STATUS.json').read_text())
s=json.loads(Path('research/integration/scm/2027-01-02-r315-weighted-parity.json').read_text())
assert [b-a for a,b in zip(h['row1991'],h['row1992'])]==[2725,113,4,-76,2766]
assert sum(h['component_delta'][:4])==2766 and not h['matched_flow_identity']
assert h['stock_vs_overall']==2766-h['bop']['overall'] and h['actual_gold_mass'] is None
assert g['row1989_status']=='budget figures, not actual'
assert [b-a for a,b in zip(g['row1988'],g['row1989'])]==g['delta']
for x in (g['row1988'],g['row1989']): assert x[0]==x[1]+x[2]==x[3]+x[4]+x[5]
checks=pairs=0
for profile in s['profiles']:
 n=profile['N']; count=0
 for a in range(n+1):
  for b in range(n+1):
   vals=[(b-a)*((m&1)+((m>>3)&1)+((m>>5)&1)+((m>>6)&1)-((m>>1)&1)-((m>>2)&1)-((m>>4)&1)-((m>>7)&1)) for m in range(256)]
   assert min(vals)==-4*abs(b-a) and max(vals)==4*abs(b-a)
   count+=256; pairs+=1
 assert count==profile['maps_checked']; checks+=count
assert pairs==s['ordered_pairs'] and checks==s['stable_map_checks'] and s['actual_effect'] is None
print('R315 verified',pairs,checks)
