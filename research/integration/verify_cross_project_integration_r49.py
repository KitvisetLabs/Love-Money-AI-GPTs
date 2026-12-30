import json,re,math
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r49.json').read_text())
p=d['pins']; assert len(p)==22 and len({x['repo'] for x in p})==11
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and len(d['review'])==4
assert d['navigation']==dict(packets=374,records=376,paths=1131,actual_ci_tests=1108,fail=0)
assert d['model']['observed']['models']==61 and d['model']['observed']['full']==59 and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert d['dataset']==dict(screened=50,complete_account_export=False,raw_publication=False,training_license=False)
c=d['checks']; assert math.isclose(c['dew_outdoor_g_m2_h'],25/6) and c['omitted_cost_scenario']>c['pangola_partial_gap'] and c['paid_labor_half_accepted_usd_l']>max(c['fog_capital_only_usd_l'])
assert math.isclose(c['nov_broad_million_thb']/c['nov_base_million_thb'],8.636,rel_tol=0.0001)
print('R49 integration structural checks passed; source CI and held evidence remain separate')
