"""Offline structural / arithmetic control; does not re-fetch or prove field results."""
import json
import re
from decimal import Decimal
from pathlib import Path

d = json.loads(Path(__file__).with_name("cross_project_integration_r01.json").read_text(encoding="utf-8"))
assert d["schema_version"] == 1
assert len(d["repositories"]) == len(set(d["repositories"])) == 11
pins = {p["key"]: p for p in d["pins"]}
assert len(pins) == len(d["pins"]) == 17
assert set(d["repositories"]) == {p["repository"] for p in pins.values()}
for p in pins.values():
    assert re.fullmatch(r"[0-9a-f]{40}", p["commit"])
    assert re.fullmatch(r"[0-9a-f]{40}", p["blob"])
    assert p["url"] == f'https://github.com/{p["repository"]}/blob/{p["commit"]}/{p["path"]}'
    assert p["creator"] and p["source_and_license"]
assert len({e["id"] for e in d["edges"]}) == len(d["edges"]) == 6
used = set()
for e in d["edges"]:
    assert len(e["pins"]) >= 2 and set(e["pins"]) <= set(pins)
    assert len({pins[k]["repository"] for k in e["pins"]}) >= 2
    assert all(e[k].strip() for k in ("method", "evidence", "limit", "next"))
    used.update(e["pins"])
assert used == set(pins)
assert (Decimal("1.25") * 100 + 2) / 80 == Decimal("1.5875")
assert (Decimal("1.25") * 100 + 2) / 100 == Decimal("1.27")
assert 1832624140942590534 * 8 == 14660993127540724272
assert 109 + 2 + 2 == 113 < 216
assert 8096 < 2699 * 3
print("Cross-project registry: 11 repositories, 17 pins, 6 compatible groups; arithmetic/control checks passed.")
