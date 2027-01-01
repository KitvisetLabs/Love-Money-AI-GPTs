import json,sys,math
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r258.json').read_text());a=json.loads((p/'core_research_round_r258.json').read_text());b=json.loads((p/'special_research_round_r258.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and sum(x['rows'] for x in z['stats'])==8820 and sum(x['checks'] for x in z['stats'])==70560
for t in z['stats']:assert sum(t['hist'].values())==t['rows'] and math.lcm(*map(int,t['hist']))==int(t['lcm'])
assert math.lcm(*(int(t['lcm']) for t in z['stats']))==int(z['global_lcm'])==285610222471654080;sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4576,64,4512,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1527,1529,4590,4568);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    assert len(sys.argv)==7
    for old,new,stat in zip(sys.argv[1:4],sys.argv[4:7],z['stats']):
        a=json.loads(Path(old).read_text())['finite_penalty_excess_grid']['rows'];b=json.loads(Path(new).read_text())['exact_grid_probability_threshold']['rows'];lookup={tuple(t[:9]):t for t in a};hist={};checks=0;assert len(a)==len(b)==stat['rows']
        for q in b:
            r=lookup[tuple(q[:9])];d=F(r[9]).denominator;assert F(q[9])==F(r[9]) and F(q[10])==F(r[10]) and q[11]==d;assert [v%d==0 for v in q[12]]==q[13];checks+=len(q[12]);assert all((t[0]%d==0)==(F(t[3])==0) for t in r[11]);checks+=len(r[11]);hist[str(d)]=hist.get(str(d),0)+1
        assert hist==stat['hist'] and checks==stat['checks']
print('R258 denominator histograms / LCM, optional 70560 modular checks')
