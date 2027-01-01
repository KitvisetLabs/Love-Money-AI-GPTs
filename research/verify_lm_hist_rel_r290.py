import json
from datetime import date
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R290.json').read_text())
d={k:date.fromisoformat(v) for k,v in x['dates'].items()}
e=x['derived_calendar']
assert e['planned_suspension_inclusive_days']==(d['planned_end']-d['planned_start']).days+1==17
assert e['scheduled_reopen_to_separate_closure_days']==(d['separate_closure_start']-d['planned_reopen']).days==37
assert e['opening_balance_to_planned_start_days']==(d['planned_start']-d['opening_balance']).days==124
assert e['indexed_close_cohort_inclusive_days']==(d['close_cohort_end']-d['close_cohort_start']).days+1==80
assert e['indexed_correction_inclusive_days']==(d['correction_end']-d['correction_start']).days+1==3
assert set(x['limits'].values())=={None}
print('R290 calendar and publication scope: actual outage and reconciliation unknown')
