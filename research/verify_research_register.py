#!/usr/bin/env python3
"""Validate the LM-R01 register and arithmetic; not scientific/rights audit."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "datasets" / "drive-import"
DATA = ROOT / "research" / "datasets"
def jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(x) for x in stream if x.strip()]
def main():
    manifest = json.loads((CORPUS / "manifest.json").read_text(encoding="utf-8"))
    sources = {r["record_id"]:r for r in manifest["records"]}
    mapping = json.loads((DATA / "source-map.v1.json").read_text(encoding="utf-8"))
    claims = jsonl(DATA / "claim-register.v1.jsonl")
    models = json.loads((DATA / "illustrative-models.v1.json").read_text(encoding="utf-8"))
    assert len(sources) == len(mapping) == 29
    assert {r["source_id"] for r in mapping} == set(sources)
    assert len({r["id"] for r in claims}) == len(claims) == 16
    assert {x for r in mapping for x in r["lane_ids"]} == {"LM-HIST","LM-POL","LM-SOC","LM-REL","LM-ATH","LM-FUT","LM-MODEL","LM-AI"}
    for r in claims:
        for k in ("id","source_type","source_url","locator","domain","classification","claim_th","scope_limit_th","next_action_th","checked_on","rights"):
            assert r.get(k), (r["id"],k)
        assert r["source_url"].startswith("https://")
        if r["source_type"] == "project_corpus":
            source = sources[r["source_id"]]
            assert source["records_path"] in r["source_url"]
            assert any(all(item.get(k)==v for k,v in r["locator"].items()) for item in jsonl(CORPUS/source["records_path"])), r["id"]
        else:
            assert r["source_type"]=="external" and r["author"] and r["title"]
    assert sum(r["source_type"]=="external" for r in claims)==7
    assert models["status"]=="ILLUSTRATIVE_NOT_MEASURED"
    assert len(models["pangola_scenarios"])==9
    for r in models["pangola_scenarios"]:
        assert r["area_rai"]*r["assumed_monthly_margin_baht_per_rai"]==r["illustrative_total_baht"]
    l=models["bank_loan_example"]
    assert l["initial_new_loan"]-l["principal_repaid"]==l["remaining_loan"]
    assert l["initial_new_deposit"]-l["principal_repaid"]==l["remaining_deposit"]
    print("Verified 29 source routes, 16 claims, 8 lanes and 11 arithmetic checks; no empirical/rights audit implied.")
if __name__=="__main__":
    main()
