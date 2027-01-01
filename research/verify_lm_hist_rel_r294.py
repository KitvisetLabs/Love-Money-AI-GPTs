import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R294.json').read_text());t=x['table'];d=x['derived']
assert sum(t['modified_national'])==375 and sum(t['modified_local'])==267
assert [a-b for a,b in zip(t['modified_national'],t['modified_local'])]==d['conditional_other_modified']==[95,8,5]
assert sum(d['conditional_other_modified'])==108 and t['national_opinion']-t['local_opinion']==381
assert [3*v for v in t['recurrence_three_year_national']]==d['conditional_recurrence_min_events_national']
assert [3*v for v in t['recurrence_three_year_local']]==d['conditional_recurrence_min_events_local']
assert t['recommendation_yes']+t['recommendation_no']==8218 and 8218+t['missing']==8224
assert round(593/8218*100,2)==d['figure_pct']==7.22 and round(593/8224*100,2)==d['table_pct']==7.21
assert all(v is None for v in x['limits'].values());print('R294 annual denominators and recurrence scope')
