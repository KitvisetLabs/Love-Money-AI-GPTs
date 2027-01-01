import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r281.json').read_text());a=json.loads((p/'core_research_round_r281.json').read_text());b=json.loads((p/'special_research_round_r281.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;intervals=[tuple(map(F,t['strict_both_weight_interval'])) for t in json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows']];rows=[];steps=0
for N in range(1,41):
    dp={0:()}
    for k in range(1,N):
        mask=sum(1<<i for i,(lo,hi) in enumerate(intervals) if lo<F(k,N)<hi)
        if not mask:continue
        for m,ns in list(dp.items()):
            steps+=1;v=m|mask;new=ns+(k,)
            if v not in dp or (len(new),new)<(len(dp[v]),dp[v]):dp[v]=new
    ts=[]
    for target in range(1,16):
        options=[ns for m,ns in dp.items() if m.bit_count()>=target]
        if options:
            best=min(options,key=lambda v:(len(v),v));ts.append(dict(target=target,K=len(best),numerators=list(best)))
    rows.append(dict(N=N,reachable_masks=len(dp),targets=ts))
assert rows==z['rows'] and steps==z['dp_transitions']==10578;targets=[]
for target in range(1,16):
    opts=[dict(N=t['N'],K=v['K'],numerators=v['numerators']) for t in rows for v in t['targets'] if v['target']==target];front=[t for t in opts if not any(v['N']<=t['N'] and v['K']<=t['K'] and (v['N']<t['N'] or v['K']<t['K']) for v in opts)];targets.append(dict(target=target,frontier=front))
assert targets==z['targets'] and sum(len(t['frontier']) for t in targets)==z['frontier_points']==19 and z['new_points']==[[15,16,4]]
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6048,64,5984,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1665,1667,5004,4982);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_unrestricted_grid_cover_dp'];assert all(raw[k]==z[k] for k in raw)
print('R281 exact unrestricted 40-grid mask DP,10578 transitions19 frontier points')
