import json,pathlib,math
p=pathlib.Path(__file__).parent; d=json.loads((p/'datasets/LM-HIST-REL-R270.json').read_text());t=d['table'];a=t['expense_category_rows'];b=t['expense_form_rows'];c=t['estimated_net_claim_rows'];x=t['derived']
assert all(math.isclose(v[1],sum(v[2:]),abs_tol=1e-6) for v in a+b)
assert [round(y-z,2) for y,z in zip(a[1][1:],a[0][1:])]==x['expense_category_deltas']
assert [round(y-z,2) for y,z in zip(b[1][1:],b[0][1:])]==x['expense_form_deltas']
assert all(math.isclose(v[1]-v[2],v[3],abs_tol=1e-6) for v in c)
assert math.isclose(100*(c[-1][3]-c[-2][3])/abs(c[-2][3]),x['estimated_deficit_magnitude_decrease_pct'])
assert math.isclose(sum(t['prior_R268_sample_revenue_components'])-a[-1][1],3007.46) and math.isclose(t['prior_R268_hybrid_total']-a[-1][1],123992.41)
assert t['matched_entity_ids'] is None and all(v is None for v in t['limits'].values())
audit=json.loads((p.parent/'datasets/chatgpt-context-summary/coverage-audit-r193.json').read_text()); assert audit['releases']==25 and audit['combined_records']==74 and audit['new_records']==0 and not audit['complete_account_export']
print('R270 historical sample expenses, net claim balance and scope controls; no actual aggregate claim')
