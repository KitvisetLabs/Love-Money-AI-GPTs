import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r266-visibility-hinge-centered-row-sums.json').read_text());x=json.loads((p/'2027-01-01-r267-visibility-hinge-centered-variance-rank.json').read_text());rows=[F(t['offsum'])+F(1,4) for t in r['offdiagonal_row_sums']];assert rows==[F(t['fullsum']) for t in x['full_row_sums']] and sum(rows)==F(r['active_count_variance']);assert all(t>0 for t in rows) and sorted(range(1,6),key=lambda k:rows[k-1])==x['ascending_rank'];assert all(t is None for t in x['limits'].values());print('R267 exact positive full-row variance contributions and ranking')
