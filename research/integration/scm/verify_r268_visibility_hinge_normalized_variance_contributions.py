import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r267-visibility-hinge-centered-variance-rank.json').read_text());x=json.loads((p/'2027-01-01-r268-visibility-hinge-normalized-variance-contributions.json').read_text());v=F(r['active_count_variance']);s=[F(t['fullsum'])/v for t in r['full_row_sums']];assert v>0 and all(t>0 for t in s) and sum(s)==1;assert s==[F(t['share']) for t in x['variance_shares']] and sorted(range(1,6),key=lambda k:s[k-1])==r['ascending_rank'];assert all(t is None for t in x['limits'].values());print('R268 exact normalized count variance shares sum1 and preserve rank')
