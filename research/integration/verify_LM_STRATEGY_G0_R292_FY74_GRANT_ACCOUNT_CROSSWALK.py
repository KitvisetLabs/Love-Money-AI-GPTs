import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'LM_STRATEGY_G0_R292_FY74_GRANT_ACCOUNT_CROSSWALK.json').read_text());a=x['annex'];b=x['account'];d=x['derived'];s=b['tax_and_other']-b['current_expenditure']
assert a['total']-a['grants']==d['annex_non_grant']==2345 and d['annex_non_grant']-b['tax_and_other']==d['annex_non_grant_minus_account_revenue']==86
assert s==d['account_computed_current_surplus']==852 and b['printed_current_surplus']-s==d['printed_surplus_residual']==-2
assert s-b['capital_expenditure']==d['account_direct_deficit']==b['printed_deficit']==-154 and b['printed_current_surplus']-b['capital_expenditure']==d['printed_surplus_minus_capital']==-156
assert b['grants_loans']+b['auto_fee']==b['transfers'] and b['transfers']+b['loans_reserves']+b['cash_balances']==d['net_financing']==154 and b['auto_fee']-a['shared_vehicle']==d['vehicle_amount_gap']==26
assert all(v is None for k,v in x['limits'].items() if k!='base_case_gold_revenue') and x['limits']['base_case_gold_revenue']==0
print('R292 historical grant/account scope and printed mismatch')
