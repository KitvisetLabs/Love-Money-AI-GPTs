import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r112.json").read_text())
assert d["round"]=="R112" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==42 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_repair_selected"] and not d["scm"]["actual_host"]["actual_sensing"]
assert [x["minimum_possible_budget"] for x in d["scm"]["actual_host"]["rows"]]==[0,1,1,2,1,1,1,1]
assert [x["minimum_all_weights_budget"] for x in d["scm"]["actual_host"]["rows"]]==[0,3,3,6,3,3,3,3]
assert [x["relaxG"]["fit"] for x in d["scm"]["optics_extension"]["result"]["cases"]]==[False,True,True,True]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==2041
assert d["model"]["observed"]["models"]==338 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["conditional_residual"]==960 and d["participation"]["kc"]["actual_site_supply"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R112 structure not empirical validation")
