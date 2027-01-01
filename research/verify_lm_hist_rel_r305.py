import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets'
x=json.loads((p/'LM-HIST-REL-R305.json').read_text());a=json.loads((p/'LM-HIST-REL-R302.json').read_text());r=a['rows'];out={}
for label,v in [('fiveSAO',r[1:]),('six',r)]:
 n=len(v);rev=sum(i['r'][3] for i in v);pop=sum(i['pop'] for i in v)
 out[label+'_simple_mean_own']=sum(F(100*i['r'][0],i['r'][3]) for i in v)/n
 out[label+'_weighted_own']=F(100*sum(i['r'][0] for i in v),rev)
 out[label+'_simple_mean_percap']=sum(F(10000*i['r'][3],i['pop']) for i in v)/n
 out[label+'_weighted_percap']=F(10000*rev,pop)
assert set(out)==set(x['metrics']) and all(abs(float(v)-x['metrics'][k])<1e-9 for k,v in out.items())
assert all(v is None for v in x['limits'].values());print('R305 denominators, no actual receipt')
