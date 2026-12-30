import json,pathlib,re
p=pathlib.Path(__file__).with_name("cross_project_integration_r102.json")
d=json.loads(p.read_text())
assert d["round"]=="R102" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==41 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_entity_detection"] is None and d["scm"]["actual_cross_realm_communication"] is None
assert d["scm"]["actual_host"]["minimal_conflict_sets"]==[["G","D"],["A","B","C"]]
assert len(d["scm"]["actual_host"]["minimal_repair_candidates"])==6 and d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_repair_selected"]
assert [x["exclusion"] for x in d["scm"]["optics_extension"]["result"]["rows"]]==[False,True,True]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==1891
assert d["model"]["observed"]["models"]==310 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R102 structure not empirical validation")
