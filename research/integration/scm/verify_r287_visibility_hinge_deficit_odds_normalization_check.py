import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r286-visibility-hinge-recovered-complement-deficit.json').read_text());x=json.loads((p/'2027-01-02-r287-visibility-hinge-deficit-odds-normalization-check.json').read_text());q=F(r['recovered_deficit_from_odds']);assert 0<q<1 and q/(1-q)==F(x['recovered_deficit_odds_check']) and all(t is None for t in x['limits'].values());print('R287 exact deficit odds check')
