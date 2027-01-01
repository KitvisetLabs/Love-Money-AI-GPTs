import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r209-charge-carrier-identification.json').read_text());m=x['model'];a,b=m['bounded_range']; pairs=[(e,c) for e in range(a,b+1) for c in range(a,b+1)]
assert [list(p) for p in pairs if p[1]-p[0]==2]==m['same_net_positive2']
assert [list(p) for p in pairs if p[1]-p[0]==0]==m['same_net_zero']
assert len(m['same_net_positive2'])==5 and len(m['same_net_zero'])==7
assert all(v is None for v in x['limits'].values());print('R209 signed-charge carrier indeterminacy, no real measurements')
