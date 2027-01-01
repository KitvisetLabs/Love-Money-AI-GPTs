import json
from datetime import date
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R296.json').read_text());m=x['metadata'];d=x['derived']
assert m['fpo_id']=='FIT_D118' and d['catalog_span_inclusive']==m['current_dla_income_years'][1]-m['current_dla_income_years'][0]+1==9
assert d['pdf_declared_span_inclusive']==m['income_pdf_declared_years'][1]-m['income_pdf_declared_years'][0]+1==6
assert m['income_annual_spreadsheet_count']+1==9 and d['old_own_span_inclusive']==6
a=[date.fromisoformat(y) for y in m['pdf_dates']+[m['catalog_updated']]]
assert [(y-x).days for x,y in zip(a,a[1:])]==d['date_gaps_calendar']==[30,43,69]
assert all(v is None for v in x['limits'].values());print('R296 metadata not data rows; version scopes held')
