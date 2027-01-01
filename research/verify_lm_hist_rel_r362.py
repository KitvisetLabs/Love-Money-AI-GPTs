import json
from pathlib import Path
from datetime import date
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R362.json').read_text());e={k:date.fromisoformat(v) for k,v in x['events'].items()};d=lambda a,b:(e[b]-e[a]).days;assert x['intervals']=={'prior_effective_to_replacement':d('prior_effective','effective'),'signature_to_exchange':d('signed','ratifications_exchanged'),'exchange_to_effective':d('ratifications_exchanged','effective'),'effective_to_registration':d('effective','registered')};assert len(x['sources'])==5 and all(v is None for v in x['limits'].values());print('R362 historical treaty chronology, no observed transfers')
