import json
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-CHARTER-LEGITIMACY-R52.json').read_text())
r={x['id']:x for x in d['rows']};assert len(r)==7 and all(x['actual_execution'] is None for x in r.values())
assert r['1215-12']['exception_count']==3 and r['1215-14']['notice_days_floor']==40 and not r['1215-14']['universal_population_vote']
assert r['1297-21']['pence_per_day_3horse']/r['1297-21']['pence_per_day_2horse']==1.4
assert r['1297-37']['ratio']==[1,15] and d['derived']['synthetic_movable_units']/15==10
assert d['derived']['actual_received_revenue'] is None and d['derived']['actual_equivalent_modern_rate'] is None
assert r['1297-36']['kind']!=r['1297-37']['kind']
print('R52 historical charter roles, rates and negative settlement scope passed; no actual receipt.')
