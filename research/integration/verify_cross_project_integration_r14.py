"""Offline R14 register structural and mathematical regression checks."""
import json
import re
from fractions import Fraction as F
from pathlib import Path

data = json.loads(Path(__file__).with_name("cross_project_integration_r14.json").read_text(encoding="utf-8"))
assert data["research_owner"] == "Kanutsanan Pongpanna"
pins = data["pins"]
assert len(pins) == 27 and len({p["repo"] for p in pins}) == 11
assert len({(p["repo"], p["sha"], p["path"]) for p in pins}) == 27
for pin in pins:
    assert pin["repo"].startswith("KitvisetLabs/")
    assert pin["path"] and not pin["path"].startswith("/")
    assert re.fullmatch("[0-9a-f]{40}", pin["sha"])
    assert re.fullmatch("[0-9a-f]{40}", pin["blob"])
assert sorted(i for g in data["groups"] for i in g["indices"]) == list(range(27))
ext = data["synthetic_extensions"]["water_cost_ratio"]
abstract = (F("0.125") / F("0.155"), F("0.135") / F("0.145"))
highlight = (F("0.145") / F("0.155"), F("0.155") / F("0.145"))
assert tuple(map(F, ext["abstract"])) == abstract == (F(25,31), F(27,29))
assert tuple(map(F, ext["highlight"])) == highlight == (F(29,31), F(31,29))
def classify(q, interval):
    lo, hi = interval
    if q > hi:
        return "robust win"
    if q <= lo:
        return "cannot win"
    return "ambiguous"
for q, labels in ext["q_tests"].items():
    assert [classify(F(q), v) for v in (abstract, highlight)] == labels
assert classify(F(31,29), highlight) == "ambiguous"
assert all(classify(F(32,29), v) == "robust win" for v in (abstract, highlight))
assert ext["robust_both"] == "q > 31/29"
assert ext["source_conflict_reconciled"] is False and ext["actual_accepted_fractions"] is None
print("R14 verified: 27 exact-source identities, 11 repositories, strict robust acceptance thresholds")
