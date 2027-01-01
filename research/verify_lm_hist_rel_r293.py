import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R293.json').read_text());t=x['table'];d=x['derived']
assert sum(t['national_qual'])==8224 and sum(t['local_qual'])==7843
assert [a-b for a,b in zip(t['national_qual'],t['local_qual'])]==d['conditional_other']==[185,72,124]
assert sum(d['conditional_other'])==381
assert math.isclose(d['local_no_qual_rate'],1682/7843) and math.isclose(d['local_share_of_national_no_qual'],1682/1806)
assert 1682-sum(t['local_unqualified_subtypes'])==15
assert sum(t['national_late'])==168 and sum(t['local_late'])==153 and [a-b for a,b in zip(t['national_late'],t['local_late'])]==[2,2,2,9]
assert sum(t['local_missing_subtypes'])==6 and d['figure5_local_missing_label']==0 and d['figure5_total_missing_label']==6
assert all(v is None for v in x['limits'].values());print('R293 denominators and conflicting display scope verified')
