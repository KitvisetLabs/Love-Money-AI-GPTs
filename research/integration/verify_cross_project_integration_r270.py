import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r270.json').read_text());a=json.loads((p/'core_research_round_r270.json').read_text());b=json.loads((p/'special_research_round_r270.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r268.json').read_text())['independent_checks']['rows'];ns=sorted({int(t['joint_N']) for t in old});rs=sorted({F(t['joint_over_coverage']) for t in old});assert list(map(str,ns))==z['absolute_caps'] and list(map(str,rs))==z['ratio_caps'] and len(ns)*len(rs)==646;counts=[[sum(int(t['joint_N'])<=n and F(t['joint_over_coverage'])<=r for t in old) for r in rs] for n in ns];assert counts==z['joint_counts'];regs=[]
for target in range(1,246):
    frontier=[];last=len(rs)
    for i,n in enumerate(ns):
        j=next((j for j,c in enumerate(counts[i]) if c>=target),None)
        if j is not None and j<last: frontier.append([str(n),str(rs[j]),counts[i][j]]);last=j
    if regs and regs[-1]['frontier']==frontier: regs[-1]['target_max']=target
    else: regs.append(dict(target_min=target,target_max=target,frontier=frontier))
assert regs==z['regions'] and len(regs)==107 and sum(len(t['frontier']) for t in regs)==z['frontier_points']==359 and max(len(t['frontier']) for t in regs)==6;assert z['grid_cells']==646 and z['exact_targets']==245 and z['impossible_targets']==35
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5344,64,5280,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1599,1601,4806,4784);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_joint_absolute_relative_cap_frontier'];assert all(raw[k]==z[k] for k in raw)
print('R270 646 joint cells,107 exact target regions and359 frontier points')
