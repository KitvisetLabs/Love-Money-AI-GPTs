import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r257.json').read_text());a=json.loads((p/'core_research_round_r257.json').read_text());b=json.loads((p/'special_research_round_r257.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and sum(x['profiles'] for x in z['stats'])==8820 and sum(x['grids'] for x in z['stats'])==35280 and sum(x['positive_gaps'] for x in z['stats'])==8076;assert len(z['band_pins'])==3;sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4512,64,4448,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1521,1523,4572);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['model']['actual_structural']['full']==364
# Optional arguments: R256 wide/middle/narrow and R257 wide/middle/narrow exact JSON files.
if len(sys.argv)>1:
    assert len(sys.argv)==7
    for old,new,stat in zip(sys.argv[1:4],sys.argv[4:7],z['stats']):
        a=json.loads(Path(old).read_text())['fixed_mixture_penalty_uncertainty']['rows'];b=json.loads(Path(new).read_text())['finite_penalty_excess_grid']['rows'];assert len(a)==len(b)==stat['profiles'];pos=0
        k=lambda q:tuple(q[t] for t in ('floor_label','total_move_cap','down_cap','up_cap','mode'))+tuple(q['ratio_band'])+tuple(q['penalty_uncertainty']);lookup={k(q):q for q in a}
        for q in b:
            r=lookup[tuple(q[:9])];B=F(r['loss_A'][1]);C=F(r['loss_B'][0]);L,H=map(F,r['penalty_uncertainty']);VL,VH=map(F,r['informed_endpoints']);P,E=map(F,q[9:11]);assert P==F(r['excess_fixed_p']) and E==F(r['excess_worst']);fun=lambda t:max(B*t-VL,L*C*(1-t)-VL,B*t-VH,H*C*(1-t)-VH);last=None
            for d,p0,v,g,bd,pa in q[11]:
                k0=(P*d).__floor__();k1=(P*d).__ceil__();v0,t0=min((fun(F(i,d)),F(i,d)) for i in (k0,k1));assert v0==F(v) and v0-E==F(g) and F(bd)==max(B,H*C)/(2*d) and F(p0)==F(pa)==t0 and 0<=F(g)<=F(bd);assert last is None or v0<=last;last=v0;pos+=v0>E
        assert pos==stat['positive_gaps']
print('R257 exact pin ledger; optional 35280 adjacent-grid checks')
