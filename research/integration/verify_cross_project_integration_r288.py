import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r288.json').read_text());a=json.loads((p/'core_research_round_r288.json').read_text());b=json.loads((p/'special_research_round_r288.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'];prior=json.loads((p/'cross_project_integration_r287.json').read_text())['independent_checks']['scenarios'];rows=[];atoms=[]
for r in prior:
    if r['kind']=='open':assert r['minN']==r['maxN'] and r['minK']==r['maxK'];rows.append(dict(lower=r['lambda_lower'],upper=r['lambda_upper'],N=r['minN'],K=r['minK']))
    else:atoms.append(r)
assert rows==z['rows'] and len(rows)==24 and len(atoms)==23
for r in atoms:
    w=F(r['witness']);x=next(t for t in rows if t['upper']==r['witness']);y=next(t for t in rows if t['lower']==r['witness']);assert x['N']+w*x['K']==y['N']+w*y['K']==r['minN']+w*r['maxK']==r['maxN']+w*r['minK'] and x['K']>=y['K'] and (x['K'],y['K'])==(r['maxK'],r['minK'])
def integrate(t,a,b):return t['N']*(b-a)+F(t['K'],2)*(b*b-a*a)
s=sum(integrate(t,F(t['lower']),F(t['upper'])) for t in rows if t['upper'] is not None);tail=integrate(rows[-1],F(35),F(40));assert s==F(z['integral_0_35'])==F(1993589,2) and tail==F(z['integral_35_40'])==F(528775,2) and s+tail==F(z['integral_0_40'])==1261182;assert rows[0]['N']==z['right_limit_0']==5779 and rows[0]['K']==1469 and rows[-1]['K']==1199
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6496,64,6432,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1707,1709,5130,5108);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['historical_finance_r288']['source_count']==2
print('R288 exact formal envelope,24 pieces and23 continuity checks')
