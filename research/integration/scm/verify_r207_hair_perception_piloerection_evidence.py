import json
from pathlib import Path
from fractions import Fraction
x=json.loads((Path(__file__).parent/'2027-01-01-r207-hair-perception-piloerection-evidence.json').read_text())
t=x['hypothetical_matched_margins']; n,s,p=t['total'],t['subjective'],t['physical']
assert (max(0,s+p-n),min(s,p))==(t['overlap_min'],t['overlap_max'])==(0,3)
assert Fraction(*t['conditional_min'])==0 and Fraction(*t['conditional_max'])==Fraction(3,59)
assert not x['sources'][0]['paired_event_table_available'] and not x['sources'][1]['full_text_verified']
assert all(v is None for v in x['limits'].values())
print('R207 theory-first distinct observables and hypothetical matched margins, no measured owner event')
