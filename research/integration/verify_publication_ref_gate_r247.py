import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'PUBLICATION_REF_GATE_R247.json').read_text());bad,good,aw=x['checks'];assert bad['ref']==good['blob']==x['expected_blob'] and not bad['success'] and bad['blob'] is None and good['success'] and good['ref']!=good['blob'] and aw['success'] and aw['ref']!=aw['blob'];assert x['external_doi'].startswith('https://doi.org/')
print('R247 archived negative and positive ref preflight evidence; live lookup required each send')
