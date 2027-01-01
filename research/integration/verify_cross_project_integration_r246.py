import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r246.json').read_text());a=json.loads((p/'core_research_round_r246.json').read_text());b=json.loads((p/'special_research_round_r246.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r242.json').read_text());prev=json.loads((p/'cross_project_integration_r245.json').read_text());z=l['independent_checks'];d={tuple(q[:6]):q[6:] for q in prev['independent_checks']['summary']};candidates=[(F(l0),F(r),c1,c2) for l0,r,c1,c2 in z['candidates']];ties=gaps=rise=robust=0
assert len(candidates)==9 and len(d)==2205
for q,o in zip(z['threshold_rows'],old['independent_checks']['band_profiles']):
    lc,uc,label,k,dl,du,*modes=q
    assert [lc,uc]==o['unit_costs'] and (label,k,dl,du)==(o['floor_label'],o['total_move_cap'],o['down_cap'],o['up_cap'])
    for j,mode in enumerate(modes):
        eligible=[]
        for l0,r,c1,c2 in candidates:
            s=d[c1,c2,k,dl,du,label]
            if s[4+j]:eligible.append((lc*l0+uc*r,-c1-c2,l0,r,c1,c2,s))
        cost,_,l0,r,c1,c2,s=min(eligible,key=lambda t:t[:6]);tied=sum(t[0]==cost for t in eligible);hi=[t[0] for t in eligible if t[0]>cost];gap=min(hi)-cost if hi else None
        assert mode==[str(cost),str(l0),str(r),c1,c2,s[2 if j%2 else 0],s[3 if j%2 else 1],len(eligible),tied,str(gap) if gap is not None else None]
        assert str(cost)==(o['possible'] if j==1 else o['robust'] if j==3 else o['net_costs'][j//2])
        ties+=tied>1;gaps+=gap is not None
    rise+=F(modes[1][0])>F(modes[0][0]);robust+=F(modes[3][0])!=F(modes[2][0])
assert (len(z['threshold_rows']),ties,gaps,rise,robust)==(1225,231,2900,90,0) and z['archive_match'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1455,1457,4374)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3808,64,3744,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==2 and n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None and l['prior_ci']['success']
print('R246 exact 1225 archive profiles, 4900 threshold comparisons, 231 ties, 2900 gaps')
