import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r273-visibility-hinge-normalized-excess-deficit.json').read_text());x=json.loads((p/'2027-01-01-r274-visibility-hinge-excess-deficit-ratio.json').read_text());e=F(r['normalized_excess']);d=F(r['deficit']);assert e>0 and d>0 and e/d==F(r['normalized_concentration'])==F(x['excess_deficit_ratio']);assert all(t is None for t in x['limits'].values());print('R274 exact excess-deficit identity')
