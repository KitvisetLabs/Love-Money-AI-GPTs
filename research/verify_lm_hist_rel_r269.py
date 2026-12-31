import json,pathlib,math
p=pathlib.Path(__file__).parent; d=json.loads((p/'datasets/LM-HIST-REL-R269.json').read_text());t=d['table'];x=t['derived'];o=t['original_budget_net'];r=t['revised_budget_net']
assert r-o==19139.5 and t['revised_after_deductions']-t['original_after_deductions']==19140
assert [o-t['original_after_deductions'],r-t['revised_after_deductions']]==[132050,132049.5]
assert t['old_grant_verified'] is None and t['old_grant_print_literal']=='150,5000'
assert t['revised_grant']-t['old_grant_conditional']==12557 and t['fpo_target_total']-12557==401825
assert math.isclose(100*401825/o,x['conditional_old_ratio'])
assert all(math.isclose(a,b) for a,b in zip([o*.25255,o*.25265],x['rounded_old_ratio_numerator_interval']))
assert round(100*t['fpo_target_total']/r,2)==25.82 and math.isclose(100*t['fpo_target_total']/t['revised_after_deductions'],x['revised_ratio_after_deduction'])
f=t['fy2553'];assert [a-b for a,b in zip(f['cabinet_proposal'],f['fpo_q4_forecast'])]==[11300,11300,0] and [a-b for a,b in zip(f['cabinet_proposal'],f['fpo_later_target'])]==[8105,8105,0]
assert all(v is None for v in t['limits'].values())
a=json.loads((p.parent/'datasets/chatgpt-context-summary/coverage-audit-r192.json').read_text());assert a['releases']==25 and a['combined_records']==74 and a['new_records']==0 and not a['complete_account_export']
print('R269 historical denominator and version scope, conditional malformed source held; no actual national receipt')
