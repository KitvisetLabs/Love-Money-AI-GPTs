import json,math,sys
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r259.json').read_text());a=json.loads((p/'core_research_round_r259.json').read_text());b=json.loads((p/'special_research_round_r259.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and z['cap_rows']==28 and z['small_cap_checks']==45984 and z['frontier_points']==33
for t in z['stats']:
    h={int(d):c for d,c in t['hist'].items()};cand={1}
    for d in h:cand|={math.lcm(n,d) for n in cand}
    assert len(cand)==t['candidate_count'];f=[];best=-1
    for n in sorted(cand):
        v=sum(c for d,c in h.items() if n%d==0)
        if v>best:best=v;f.append({'n':str(n),'count':v})
    assert f==t['frontier'] and len(f)==t['frontier_length']
assert [t['candidate_count'] for t in z['stats']]==[44,8,5,252] and [t['frontier_length'] for t in z['stats']]==[8,4,4,17];sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4640,64,4576,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert len(l['scm']['band_partitions'])==1 and len(z['prior_band_pins'])==3;assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1533,1535,4608);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    assert len(sys.argv)==2;raw=json.loads(Path(sys.argv[1]).read_text())['capped_exact_grid_coverage'];stats={t['name']:t for t in z['stats']}
    for r in raw['rows']:
        t=stats[r['band']];best=max((q for q in t['frontier'] if int(q['n'])<=r['cap']),key=lambda q:q['count']);assert best['n']==r['least_denominator'] and best['count']==r['exact_profiles']
    for k,v in raw['frontiers'].items():assert v['unique_lcm_candidates']==stats[k]['candidate_count'] and v['frontier']==[[t['n'],t['count']] for t in stats[k]['frontier']]
print('R259 independently enumerated finite subset LCM candidates, 33 frontier points and 28 caps')
