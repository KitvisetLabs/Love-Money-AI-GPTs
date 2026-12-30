import json,pathlib,re
p=pathlib.Path(__file__).with_name("cross_project_integration_r90.json")
d=json.loads(p.read_text())
assert d["round"]=="R90" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==29 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert all(x["accepted"] is None for x in d["water"])
assert d["navigation"]["actual_ci_tests"]==1711 and d["navigation"]["fail"]==0
assert d["model"]["observed"]["models"]==292 and d["model"]["native_devices"]==0
assert d["dataset"]["screened"]==60 and not d["dataset"]["complete_account_export"] and not d["dataset"]["raw_publication"]
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702
assert d["owner_site_designation"]["build_permission"] is None and len(d["review"])==4
print("R90 integration structure, not empirical validation")
