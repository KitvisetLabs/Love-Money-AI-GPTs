import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R365.json').read_text());c=lambda t:t['trade']+t['services']+t['transfers'];v=lambda t:{'current':c(t),'recorded':c(t)+t['capital'],'closure':c(t)+t['capital']+t['errors']+t['reserves']};assert [q['year'] for q in x['years']]==[1967,1969]
for q in x['years']:
 a,b=q['first'],q['later'];assert v(a)==q['first_derived'] and v(b)==q['later_derived'] and v(a)['closure']==v(b)['closure']==0;assert q['delta']=={k:b[k]-a[k] for k in a} and a['reserves']==b['reserves']
assert all(t is None for t in x['limits'].values());print('R365 adjacent annual edition reconciliations')
