import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r277-visibility-hinge-recovered-effective-fraction.json').read_text());x=json.loads((p/'2027-01-01-r278-visibility-hinge-recovered-deficit-fraction.json').read_text());d=1-F(r['recovered_fraction']);assert 0<d<1 and d==F(r['deficit'])==F(x['deficit_recovered']);assert all(t is None for t in x['limits'].values());print('R278 exact deficit fraction recovery')
