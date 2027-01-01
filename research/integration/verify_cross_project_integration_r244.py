import json,pathlib,math
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r244.json').read_text());a=json.loads((p/'core_research_round_r244.json').read_text());b=json.loads((p/'special_research_round_r244.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r243.json').read_text())
z=l['independent_checks'];expected=[];cache={}
for q in old['independent_checks']['cardinality_profiles']:
    c1,c2=q['nominal_counts'];k=q['total_move_cap'];dl,du=q['down_cap'],q['up_cap'];K=(c1,c2,k)
    if K not in cache:
        paths={}
        for a0 in range(min(c1,k)+1):
            for b0 in range(min(48-c1,k-a0)+1):
                for c0 in range(min(c2,k-a0-b0)+1):
                    for d0 in range(min(48-c2,k-a0-b0-c0)+1):
                        t=-a0-b0+c0+d0;x=-a0+c0;paths.setdefault(t,{}).setdefault(x,[]).append((a0,b0,c0,d0))
        cache[K]=paths
    for t in range(-min(dl,k),min(du,k)+1):
        net=sorted(cache[K].get(t,{}))
        if not net:continue
        gross=sorted(x for x,paths in cache[K][t].items() if any(a0+b0<=dl and c0+d0<=du for a0,b0,c0,d0 in paths))
        lo=max(-c1,t-(48-c2),math.ceil((t-k)/2));hi=min(c2,t+48-c1,math.floor((t+k)/2));gl=max(lo,-dl,t-du);gh=min(hi,t+dl,du)
        assert net==list(range(lo,hi+1)) and gross==list(range(gl,gh+1))
        expected.append([c1,c2,k,dl,du,t,[lo,hi],[gl,gh] if gross else None,len(net),len(gross),len(net)-len(gross)])
assert expected==z['compact_rows'] and len(expected)==1377 and z['source_mismatch']==0 and z['interval_comparisons']==2754
assert (sum(q[-1]>0 for q in expected),sum(q[-1]>0 and q[5]==0 for q in expected),sum(q[-1] for q in expected))==(408,168,780)
assert z['scm_frozen_margins_exact'] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1443,1445,4338)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3680,64,3616,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==2 and n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==11
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R244 exact 1377 fixed-net slices, 2754 analytic/enumeration interval comparisons; 408 strict reductions')
