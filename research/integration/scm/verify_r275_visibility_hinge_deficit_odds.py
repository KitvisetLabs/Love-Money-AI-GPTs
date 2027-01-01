import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r274-visibility-hinge-excess-deficit-ratio.json').read_text());x=json.loads((p/'2027-01-01-r275-visibility-hinge-deficit-odds.json').read_text());e=F(r['effective_fraction']);d=F(r['deficit']);assert e+d==1 and e>0 and d>0 and d/e==F(r['normalized_excess'])==F(x['deficit_odds']);assert all(t is None for t in x['limits'].values());print('R275 exact deficit odds identity')
