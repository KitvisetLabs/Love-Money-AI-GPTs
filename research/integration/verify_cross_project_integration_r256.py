import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r256.json').read_text());a=json.loads((p/'core_research_round_r256.json').read_text());b=json.loads((p/'special_research_round_r256.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and sum(x['rows'] for x in z['stats'])==8820 and sum(x['positive'] for x in z['stats'])==2019 and sum(x['zero'] for x in z['stats'])==6801 and z['all_absolute_worst_match'];assert len(z['band_pins'])==3 and z['root_hinge_checkpoints']==510;sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4448,64,4384,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1515,1517,4554);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
def check(q):
    a,b=map(F,q['loss_A']);c,d=map(F,q['loss_B']);L,H=map(F,q['penalty_uncertainty']);assert a==d==0
    if b==c==0:assert F(q['absolute_worst'])==F(q['informed_worst'])==F(q['excess_worst'])==0;return False
    assert b>0 and c>0;pl=L*c/(b+L*c);ph=H*c/(b+H*c);vl=b*pl;vh=b*ph;ps=(H*c+vl-vh)/(b+H*c);e=ph*(vh-vl);assert pl<=ps<=ph;assert (pl,ph)==(L*c/(b+L*c),F(q['absolute_fixed_p']));assert ps==F(q['excess_fixed_p']) and e==F(q['excess_worst']) and [vl,vh]==list(map(F,q['informed_endpoints'])) and vh==F(q['absolute_worst'])==F(q['informed_worst']);assert [e,e]==list(map(F,q['excess_endpoints']));return e>0
if len(sys.argv)>1:
    assert len(sys.argv)==4
    for file,stat in zip(sys.argv[1:],z['stats']):
        rows=json.loads(Path(file).read_text())['fixed_mixture_penalty_uncertainty']['rows'];assert len(rows)==stat['rows'] and sum(check(q) for q in rows)==stat['positive']
print('R256 exact pin ledger and closed-form axis-edge checker (optional wide middle narrow JSON inputs)')
