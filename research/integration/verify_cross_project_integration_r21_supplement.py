import json,re
from pathlib import Path
from fractions import Fraction as F
here=Path(__file__).parent
base=json.loads((here/"cross_project_integration_r21.json").read_text())
d=json.loads((here/"cross_project_integration_r21_supplement.json").read_text())
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=base["pins"]+d["pins"]
assert len(d["pins"])==5 and len(p)==d["total_artifact_count"]==24
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==24
assert len({x["repo"] for x in p})==11
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in p)
assert 5*F(724,1000)==F(362,100) and 100+5==105
assert d["actual_paid_cost"] is None and d["actual_accepted_lot"] is None
print("R21 supplement: 24 total exact pins; 11 repositories")
