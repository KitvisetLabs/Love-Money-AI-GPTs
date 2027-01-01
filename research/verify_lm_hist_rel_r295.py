import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R295.json').read_text());t=x['table'];d=x['derived'];y=t['recommendation_yes'];n=t['recommendation_no']
assert sum(y)==593 and sum(n)==7625 and sum(y+n)==8218
assert all(math.isclose(a,100*b/(b+c)) for a,b,c in zip(d['category_rates'],y,n))
assert math.isclose(d['local_share_of_yes'],464/593*100) and math.isclose(d['local_no_rate'],7373/7837*100)
assert round(3/11*100,2)==27.27!=t['figure_constitutional_yes_pct']
assert round(7373/7843*100,2)==t['figure_local_no_pct']!=round(7373/7837*100,2)
assert sum(t['reported_issue_counts'])==753 and math.isclose(d['conditional_issues_per_recommendation_report'],753/593)
assert all(v is None for v in x['limits'].values());print('R295 report vs issue unit boundaries verified')
