import json,sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r268.json').read_text());a=json.loads((p/'core_research_round_r268.json').read_text());b=json.loads((p/'special_research_round_r268.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r267.json').read_text())['independent_checks']['comparisons'];assert len(old)==len(z['rows'])==245
ratios=[];extras=[]
for t,q in zip(z['rows'],old):
    assert {k:t[k] for k in q if k!='coverage_endpoint_sufficient'}=={k:q[k] for k in q if k!='coverage_endpoint_sufficient'};c=int(q['coverage_only_N']);j=int(q['joint_N']);delta=j-c;ratio=F(j,c);assert delta==int(t['extra_N'])>=0 and ratio==F(t['joint_over_coverage']) and F(delta,c)==F(t['relative_extra_N']);ratios.append(ratio);extras.append(delta)
assert [[str(k),n] for k,n in sorted(Counter(ratios).items())]==z['ratio_histogram'];assert [[str(k),n] for k,n in sorted(Counter(extras).items())]==z['extra_histogram'];assert len(set(ratios))==34 and len(set(extras))==38 and max(ratios)==F(z['max_ratio'])==31734469163517120 and max(extras)==int(z['max_extra_N'])==285610222471654071;assert sum(v>0 for v in extras)==z['positive_count']==195 and z['prior_impossible']==35
for t in z['ratio_caps']:
    n=sum(v<=F(t['cap']) for v in ratios);assert n==t['feasible_count'] and 245-n==t['held_by_cap']
assert [t['feasible_count'] for t in z['ratio_caps']]==[50,54,62,86,99,116,137,155,164,168,168]
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5216,64,5152,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1587,1589,4770,4748);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_extra_denominator_cost_sensitivity'];assert all(raw[k]==z[k] for k in raw)
print('R268 245 exact extra-denominator ratios,34/38 unique,195 positive and11 cap counts')
