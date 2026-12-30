import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r113.json").read_text())
assert d["round"]=="R113" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==42 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_repair_selected"] and not d["scm"]["actual_host"]["actual_sensing"]
assert [x["either_admission"] for x in d["scm"]["actual_host"]["rows"]]==[5,8,9,5,8,9]
assert [x["joint_admission"] for x in d["scm"]["actual_host"]["rows"]]==[1,4,9,1,4,9]
assert [x["h"] for x in d["scm"]["optics_extension"]["result"]["frontier"]]==[22,21,20,18,17,16,14,13,12,10]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==2056
assert d["model"]["observed"]["models"]==341 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["kc"]["actual_distinct_asset_count"] is None and d["participation"]["historical"]["actual_matched_settlement"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R113 structure not empirical validation")
