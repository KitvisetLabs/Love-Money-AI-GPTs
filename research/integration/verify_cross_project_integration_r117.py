import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r117.json").read_text())
assert d["round"]=="R117" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==42 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
s=d["scm"]["actual_host"];assert s["full_bounds"] is None and not s["actual_sensing"] and not s["actual_communication"] and not s["coupling_or_repair_selected"]
assert s["rows"][2]["known_bijective_joint_range"]==[1,2] and s["rows"][2]["unknown_second_marginal_joint_range"]==[0,2]
assert d["scm"]["optics_extension"]["result"]["robust"]["best"]==36
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==2116
assert d["model"]["observed"]["models"]==351 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["adjudicated_silver_amount"]==1268 and d["participation"]["historical"]["actual_collection"] is None
assert d["participation"]["agriculture"]["actual_payment"] is None and d["participation"]["water"]["actual_qualified_lcow"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R117 structure not empirical validation")
