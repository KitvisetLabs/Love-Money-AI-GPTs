import json
from pathlib import Path
from datetime import date
p=Path(__file__).parent/'datasets';x=json.loads((p/'LM-HIST-REL-R361.json').read_text());e={k:date.fromisoformat(v) for k,v in x['events'].items()};d=lambda a,b:(e[b]-e[a]).days;assert x['intervals']=={'request_to_notice':d('request','notice'),'notice_to_signature':d('notice','signed'),'counterproposal_to_signature':d('counterproposal','signed'),'signature_to_effective':d('signed','exchanged_effective'),'effective_to_proclamation':d('exchanged_effective','proclaimed')};assert len(x['sources'])==5 and x['requested_article_count']==4 and all(v is None for v in x['limits'].values());print('R361 documentary treaty chronology, no realized transactions')
