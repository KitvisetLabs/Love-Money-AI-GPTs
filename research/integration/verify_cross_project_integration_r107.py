import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r107.json").read_text())
assert d["round"]=="R107" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==41 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_coupling_or_repair_selected"] and not d["scm"]["actual_host"]["actual_sensing"]
assert [x["scenarios"] for x in d["scm"]["actual_host"]["rows"]]==[4,2,1,1,0]
assert d["scm"]["optics_extension"]["result"]["criticalError"]==2.5
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==1966
assert d["model"]["observed"]["models"]==325 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["conditional_residual_artabas"]==.75
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R107 structure not empirical validation")
