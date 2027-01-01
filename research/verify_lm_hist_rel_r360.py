import json
from pathlib import Path
from datetime import date
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R360.json').read_text());d=[date.fromisoformat(a['date']) for a in x['sources']];t=x['intervals'];assert t=={'initial_to_followup':(d[1]-d[0]).days,'inquiry_to_mail_instruction':(d[2]-d[0]).days,'mail_to_telegram':(d[3]-d[2]).days,'telegram_to_further_request':(d[4]-d[3]).days,'mail_to_acknowledgment':(d[4]-d[2]).days};assert len(d)==5 and x['entity_count_of_requesting_firms_reported']==2 and all(v is None for v in x['limits'].values());print('R360 documentary chronology, no realized transactions')
