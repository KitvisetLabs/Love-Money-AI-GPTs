import json
from datetime import date
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R282-SIAM-COMMERCIAL-RECIPROCITY.json').read_text()); e=[date.fromisoformat(a[0]) for a in x['events']]; d=x['elapsed_days']; assert (e[4]-e[0]).days==d['inquiry_to_instruction']==218; assert (e[3]-e[2]).days==d['reported_reply_to_despatch']==4; assert (e[4]-e[3]).days==d['despatch_to_instruction']==105; assert all(t is None for t in x['limits'].values()); print('Historical correspondence chronology verified')
