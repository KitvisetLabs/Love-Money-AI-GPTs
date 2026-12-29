"""R05 offline structural and independent synthetic arithmetic controls."""
import json, re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r05.json").read_text())
pins=d["pins"]
assert len(pins)==14 and len({p["repository"] for p in pins})==11
assert set(i for g in d["groups"] for i in g["indices"])==set(range(14))
for p in pins:
    assert re.fullmatch("[a-f0-9]{40}",p["commit"]) and re.fullmatch("[a-f0-9]{40}",p["blob"])
    assert p["url"]==f'https://github.com/{p["repository"]}/blob/{p["commit"]}/{p["path"]}'
    assert p["creator"] and p["license"]
s=d["synthetic_extensions"]
assert 3220-2900==320==s["kc_delta_retained"]
assert 800*F(3,4)==s["kc_qualified_today"]
assert F(1200,600)==s["kc_cost_today"]
for x in s["kc_future_sensitivity"]:
    v=None if x["acceptance"] is None else 320*F(str(x["retained_survival"]))*F(str(x["acceptance"]))
    assert v==x["incremental_future_upper"]
assert s["pg_paid"]/s["pg_served"]==4
assert [F(160,40+F(x,2)) for x in s["pg_end"]]==[F(8,3),F(16,5)]
assert all(abs(a-b)<1e-12 for a,b in zip(s["pg_half_accepted_resource_cost"],[8/3,16/5]))
assert 7+7-4==s["context_union"] and s["context_overlap"]==4
# Identical energy and q²; q mean differs for coherent states.
assert [1-F(1,2),1-F(1,2),1]==s["coherence_variance"]
print("R05: 14 exact pin metadata, 11 repos, 3 transfer groups; synthetic sensitivity and role boundaries verified.")
