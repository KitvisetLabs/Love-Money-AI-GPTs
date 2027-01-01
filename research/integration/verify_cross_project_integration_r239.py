import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r239.json').read_text());a=json.loads((p/'core_research_round_r239.json').read_text());b=json.loads((p/'special_research_round_r239.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];old=json.loads((p/'cross_project_integration_r238.json').read_text())['independent_checks']['band_profiles'];older=json.loads((p/'cross_project_integration_r237.json').read_text())['independent_checks']['band_profiles']
P=R=B=U=0
for q in z['band_profiles']:
    c=q['unit_costs'];f=q['floor_label'];k=q['total_move_cap'];assert q['balanced_swap_cap']==k//2
    up,bp,br,ur=[F(q[x]['cost']) for x in ('unbalanced_possible','balanced_possible','balanced_robust','unbalanced_robust')]
    assert up<=bp<=br<=ur and q['strict_possible_difference']==(up<bp) and q['strict_robust_difference']==(br<ur) and q['verified']
    t=next(x for x in old if x['unit_costs']==c and x['floor_label']==f and x['move_cap']==k)
    assert [up,ur]==[F(t['possible']['cost']),F(t['robust']['cost'])]
    assert q['r238_checked'];U+=1
    if k in (0,4):
        t=next(x for x in older if x['unit_costs']==c and x['floor_label']==f and x['swap_cap']==k//2)
        assert [bp,br]==[F(t['possible']['cost']),F(t['robust']['cost'])] and q['r237_checked'];B+=1
    else:assert not q['r237_checked']
    for label in ('balanced_possible','balanced_robust'):assert q[label]['denominator1_range']==[48,48] and q[label]['witness'][:2]==[48,48]
    P+=up<bp;R+=br<ur
assert (len(z['band_profiles']),P,R,B,U)==(105,11,0,70,105) and z['bands_mismatch']==0 and z['scm_frozen_margins_exact']
assert z['root_affine_regions']==27 and z['root_continuity']==138 and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1413,1415,4248)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3360,64,3296,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R239 105 equal-move comparisons, prior 70/105 exact; distinct lanes')
