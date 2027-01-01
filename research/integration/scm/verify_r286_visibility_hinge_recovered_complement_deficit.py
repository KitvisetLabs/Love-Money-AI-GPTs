import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-02-r285-visibility-hinge-complement-deficit-odds.json').read_text());x=json.loads((p/'2027-01-02-r286-visibility-hinge-recovered-complement-deficit.json').read_text());d=F(r['deficit_odds_from_complement']);assert d>0 and d/(1+d)==F(r['recovered_normal_gap'])==F(x['recovered_deficit_from_odds']);assert all(t is None for t in x['limits'].values());print('R286 exact recovered complement deficit')
