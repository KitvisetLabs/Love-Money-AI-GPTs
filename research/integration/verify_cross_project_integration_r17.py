import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r17.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==32 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==32
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(32))
s=d["synthetic_extension"]; A,B=F(s["a_ml"]),F(s["b_ml"]); ea,eb=F(s["a_wh"]),F(s["b_wh"]); tariff=F(s["p_usd_per_wh"])
def crossover(q):
    assert B*q>A
    return tariff*(A*eb-B*q*ea)/(B*q-A)
def b_wins(f,q):
    return A*(f+eb*tariff)<B*q*(f+ea*tariff)
assert A/B==F(s["relative_acceptance_min_exclusive"])
assert crossover(F(1))==F(s["f_equal_acceptance"])
q=F(s["q95_example"]); assert crossover(q)==F(s["q95_crossover_usd_hour"])
assert b_wins(F("0.005"),F(1)) and not b_wins(F("0.005"),q)
assert not b_wins(crossover(q),q)
assert eb>ea and not any(b_wins(f,A/B) for f in [F(0),F(1),F(1000)])
assert all(s[k] is None for k in ["actual_tariff","actual_fixed_cost","actual_accepted_fraction"])
print("R17: 32 artifact identities, 11 repositories, exact joint acceptance and paid-time thresholds")
