import json,pathlib,re
p=pathlib.Path(__file__).with_name("cross_project_integration_r101.json")
d=json.loads(p.read_text())
assert d["round"]=="R101" and d["research_owner"]=="Kanutsanan Pongpanna"
assert len(d["pins"])==40 and len({x["repo"] for x in d["pins"]})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in d["pins"])
assert d["scm"]["actual_entity_detection"] is None and d["scm"]["actual_cross_realm_communication"] is None
assert d["scm"]["actual_host"]["minimal_incompatible_sets"]==[["A","B","C"]]
assert d["scm"]["actual_host"]["full"]["bounds"] is None and not d["scm"]["actual_host"]["actual_sensing"]
assert all(x["arbitraryTime"]["fit"] for x in d["scm"]["optics_extension"]["result"]["rows"])
assert d["scm"]["optics_extension"]["result"]["maxRescale76"]>d["scm"]["optics_extension"]["result"]["knownTimestampUncertainty"]
assert all(x["accepted"] is None for x in d["water"]) and d["navigation"]["actual_ci_tests"]==1876
assert d["model"]["observed"]["models"]==307 and d["dataset"]["screened"]==60 and not d["dataset"]["raw_publication"]
assert d["owner_site_designation"]["latitude"]==15.6882795 and d["owner_site_designation"]["longitude"]==102.9898702 and len(d["review"])==4
print("R101 structure not empirical validation")
