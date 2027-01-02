from pathlib import Path
from itertools import product
from collections import Counter
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R395.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R318_FY1992_1993_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r318-joint-cell-attrition.json').read_text());p=json.loads(Path('research/integration/LM_STRATEGY_G4_R318_PUBLIC_ACCESS_SCORECARD.json').read_text())
assert h['bop_monetary_1995']==h['bop_monetary_1996'] and [b-a for a,b in zip(h['bop_other_1995'],h['bop_other_1996'])]==h['bop_other_vintage_delta'] and sum(h['bop_other_vintage_delta'])==0
assert [b-a for a,b in zip(g['row199293_1995'],g['row199293_1996'])]==g['vintage_delta']
for n,b in zip([g['row199293_1995'],g['row199293_1996']],g['balance_excluding_transfer']): assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5] and n[5]-n[1]==b
cs=Counter();os=Counter();zero=0
for f in product((0,1),repeat=4):
 for a,b in product(range(4),repeat=2):
  d=f[a]-f[b];cs[str(d)]+=1;os[4-len({a,b})]+=1;zero+=d-1<=0<=d+1
assert dict(cs)==s['observed_difference_counts_thirds'] and os[2]==s['overlap2']==192 and os[3]==s['overlap3']==64 and zero==s['bounds_contain_zero']==256 and s['actual_effect'] is None
assert p['khon_kaen_model']['PFFM_NPV_THB']-p['khon_kaen_model']['LAM_NPV_THB']==p['khon_kaen_model']['difference_THB']==130000
assert all(v is None for d in p['local_scorecard'].values() for v in d.values()) and p['kanchanaburi_report']['verified_ridership'] is None and p['base_gold_revenue_THB']==0 and not p['contact']
print('R318 verified 256 attrition controls and distinct public access/cash/model fields')
