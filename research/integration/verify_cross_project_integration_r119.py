import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r119.json").read_text())
assert d["round"]=="R119" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==42 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
s=d["scm"]["actual_host"];assert s["full_bounds"] is None and not s["actual_sensing"] and not s["actual_communication"] and not s["coupling_or_repair_selected"]
assert [s["known_scenarios"],s["partial_scenarios"],s["partly_observed_scenarios"],s["missing_scenarios"]]==[6,24,18,27]
assert s["rows"][2]["partial_range"]==[0,2] and s["rows"][2]["partly_observed_range"]==[1,2]
assert d["scm"]["optics_extension"]["result"]["robust"]["best"]==54
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==2146
assert d["model"]["observed"]["models"]==357 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["document_ids"]==7 and d["participation"]["historical"]["actual_underlying_transactions"] is None
assert d["participation"]["agriculture"]["actual_paid_cost"] is None and d["participation"]["water"]["actual_atmospheric_yield"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R119 structure not empirical validation")
