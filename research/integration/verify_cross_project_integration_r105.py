import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name("cross_project_integration_r105.json").read_text())
assert d["round"]=="R105" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==41 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_host"]["full_bounds"] is None and d["scm"]["actual_host"]["no_repair_selected"] and not d["scm"]["actual_host"]["actual_sensing"]
assert [x["scenarios"] for x in d["scm"]["actual_host"]["rows"]]==[16,2,2]
assert [r["triples"][0]["kept"] for r in d["scm"]["optics_extension"]["result"]["cases"]]==["ABE","CDE","ABE"]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==1936
assert d["model"]["observed"]["models"]==319 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["participation"]["historical"]["documented_representative_receipt"]==2 and d["participation"]["historical"]["full_settlement"] is None
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R105 structure not empirical validation")
