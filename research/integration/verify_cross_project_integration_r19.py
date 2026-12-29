import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r19.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==30 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==30
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(30))
s=d["synthetic_extension"]; demand=s["weekly_demand_l"]; rate=F(s["model_annual_average_l_m2_day"]); weeks=s["calendar_toy_weeks"]; dry=s["zero_supply_weeks"]; q=F(s["accepted_fraction_toy"])
ideal=F(demand)/(rate*7)
assert ideal==F(s["ideal_area_m2"]) and ideal/q==F(s["conditional_ideal_accepted_area_m2"])
gross=s["source_rounded_area_m2"]*rate*7
assert weeks*(demand-gross)==s["rounded_area_annual_gross_shortfall_l"]
assert weeks*(demand-q*gross)==s["rounded_area_annual_q80_shortfall_l"]
stock=dry*demand; wet=weeks-dry; surplus=F(weeks*demand,wet)-demand
assert stock==s["zero_period_opening_stock_l"] and surplus==s["wet_week_surplus_l"] and wet*surplus==stock
assert s["actual_water_yield"] is None and s["actual_required_storage"] is None
print("R19: 30 exact artifact identities, 11 repositories, recurring supply and stock constraint")
