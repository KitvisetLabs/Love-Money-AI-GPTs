import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r106.json").read_text())
assert d["round"]=="R106" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==41 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_coupling_or_repair_selected"] and not d["scm"]["actual_host"]["actual_sensing"]
assert d["scm"]["actual_host"]["conditional_robust_union"]==["1/4","3/4"] and d["scm"]["actual_host"]["intersection_excludes_feasible_extrema"]
assert d["scm"]["optics_extension"]["result"]["overlap"]==[70,85]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==1951
assert d["model"]["observed"]["models"]==322 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["administrative_years"]!=d["participation"]["historical"]["beneficiary_reported_years"] and d["participation"]["historical"]["additional_delivery"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R106 structure not empirical validation")
