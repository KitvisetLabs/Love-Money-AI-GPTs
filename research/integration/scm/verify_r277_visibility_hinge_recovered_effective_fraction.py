import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r276-visibility-hinge-reciprocal-deficit-odds.json').read_text());x=json.loads((p/'2027-01-01-r277-visibility-hinge-recovered-effective-fraction.json').read_text());o=F(r['reciprocal_odds']);e=o/(1+o);assert o>0 and e==F(r['effective_fraction'])==F(x['recovered_fraction']);assert all(t is None for t in x['limits'].values());print('R277 exact effective fraction recovery')
