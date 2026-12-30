import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r116.json").read_text())
assert d["round"]=="R116" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==42 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
s=d["scm"]["actual_host"];assert s["full_bounds"] is None and not s["actual_sensing"] and not s["actual_communication"] and not s["coupling_or_repair_selected"]
assert [(x["existential_min_budget"],x["universal_min_budget"]) for x in s["requirements"]]==[(0,0),(1,2),(2,3),(3,3)]
assert d["scm"]["optics_extension"]["result"]["robust"]["best"]==27
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==2101
assert d["model"]["observed"]["models"]==348 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["actual_documentary_receipt"] is True and d["participation"]["historical"]["full_settlement"] is None
assert d["participation"]["agriculture"]["actual_paid_price"] is None and d["participation"]["water"]["qualified_yield"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R116 structure not empirical validation")
