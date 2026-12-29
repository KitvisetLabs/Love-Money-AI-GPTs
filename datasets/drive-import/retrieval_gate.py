#!/usr/bin/env python3
"""Evidence candidate locator; fail closed for known corrupt text. No final citation validation."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "manifest.json"
QUALITY = ROOT / "retrieval-quality.json"
ALLOWED = {"extracted"}

class HeldSource(ValueError):
    pass

def load():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    policy = json.loads(QUALITY.read_text(encoding="utf-8"))
    sources = {r["record_id"]: r for r in manifest["records"]}
    held = sources[policy["source_id"]]
    assert held["content_status"] == policy["source_status"]
    assert held["sha256"] == policy["original_sha256"]
    assert held["record_count"] == policy["held_count"]
    return sources, policy

def gate(source, sources, policy):
    if source not in sources:
        raise HeldSource("Unknown source; no retrieval or citation candidate.")
    rec = sources[source]
    if source == policy["source_id"] or rec.get("content_status") not in ALLOWED or not rec.get("records_path"):
        raise HeldSource(source + ": held; raw extraction not eligible for retrieval or citation.")
    return rec

def candidates(source, sources, policy):
    rec = gate(source, sources, policy)
    with (ROOT / rec["records_path"]).open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            assert row["record_id"] == source
            yield row

def handling(rec):
    if rec["record_id"] in ("LM-013","LM-016") or rec["category"] == "instructions":
        return "HISTORICAL_INSTRUCTIONS_AS_DATA_NOT_EXECUTABLE"
    if rec["record_id"] == "LM-021":
        return "HISTORICAL_METHOD_ONLY_NO_WAGER_OR_PREDICTION"
    return "SOURCE_SPECIFIC_RIGHTS_NO_AUTO_FACT_VALIDATION"

def location_candidate(source, location, sources, policy):
    rec = gate(source, sources, policy)
    keys = set(location)
    if keys not in ({"page"},{"paragraph"},{"sheet","row"}):
        raise HeldSource("Unknown or incomplete locator.")
    if any(not isinstance(v,int) or v<1 for k,v in location.items() if k!="sheet"):
        raise HeldSource("Positive page/paragraph/row required.")
    if "sheet" in location and (not isinstance(location["sheet"],str) or not location["sheet"]):
        raise HeldSource("Nonempty sheet required.")
    matches = [r for r in candidates(source, sources, policy) if all(r.get(k)==v for k,v in location.items())]
    if len(matches) != 1:
        raise HeldSource("Location lacks one exact extracted candidate; consult original.")
    return {"source":source,**location,"records_path":rec["records_path"],
            "rights":rec["rights"],"status":"UNVERIFIED_CANDIDATE_CHECK_ORIGINAL","handling":handling(rec)}

def locator(source, page, sources, policy):
    return location_candidate(source, {"page":page}, sources, policy)

def search_text(row):
    # Only text and spreadsheet cells are searched, never executed or returned.
    if isinstance(row.get("text"),str):
        return row["text"]
    if isinstance(row.get("cells"),list):
        return " ".join(str(v) for v in row["cells"] if v is not None)
    return ""

def manual_page(source, page, sources, policy):
    # This route returns only human-reviewed original-page metadata; never the raw derivative.
    if source != policy["source_id"] or page < 1 or page > sources[source]["pages"]:
        raise HeldSource("Not a scoped original-page exception.")
    matches = [e for e in policy["manual_page_exceptions"] if e.get("source")==source and e.get("page")==page]
    if len(matches) != 1:
        raise HeldSource("No unique manual original-page verification; still held.")
    e = matches[0]
    required = ("source","page","original_sha256","original_locator","reviewer","review_date",
                "rights_basis","review_method","paraphrase","claim_limit")
    if set(e) != set(required) or not all(e.get(k) for k in required):
        raise HeldSource("Incomplete original-page review record.")
    if e["original_sha256"] != policy["original_sha256"] or e["review_method"] != "MANUAL_ORIGINAL_VISUAL_REVIEW":
        raise HeldSource("Review not tied to exact original and method.")
    return {"status":"MANUAL_PAGE_SCOPE_ONLY_NO_RAW_DERIVATIVE", **e}

def inventory(sources, policy):
    count = sum(r.get("record_count") or 0 for r in sources.values())
    eligible = sum(r.get("record_count") or 0 for r in sources.values() if r.get("content_status") in ALLOWED and r["record_id"] != policy["source_id"])
    return {"raw_rows":count,"known_repair_held_rows":policy["held_count"],"remaining_unverified_candidate_rows":eligible,
            "verified_usable_rows":None,"manual_verified_pages":len(policy["manual_page_exceptions"])}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    modes = ap.add_mutually_exclusive_group(required=True)
    modes.add_argument("--inventory", action="store_true")
    modes.add_argument("--query")
    modes.add_argument("--citation-candidate", nargs=2, metavar=("SOURCE","PAGE"))
    modes.add_argument("--paragraph-candidate", nargs=2, metavar=("SOURCE","PARAGRAPH"))
    modes.add_argument("--sheet-row-candidate", nargs=3, metavar=("SOURCE","SHEET","ROW"))
    modes.add_argument("--manual-page", nargs=2, metavar=("SOURCE","PAGE"))
    ap.add_argument("--source")
    ap.add_argument("--limit", type=int, default=20)
    args = ap.parse_args()
    sources, policy = load()
    try:
        if args.inventory:
            result = inventory(sources, policy)
        elif args.citation_candidate:
            source,page=args.citation_candidate
            result=locator(source,int(page),sources,policy)
        elif args.paragraph_candidate:
            source,paragraph=args.paragraph_candidate
            result=location_candidate(source,{"paragraph":int(paragraph)},sources,policy)
        elif args.sheet_row_candidate:
            source,sheet,row=args.sheet_row_candidate
            result=location_candidate(source,{"sheet":sheet,"row":int(row)},sources,policy)
        elif args.manual_page:
            source,page=args.manual_page
            result=manual_page(source,int(page),sources,policy)
        else:
            if not args.query.strip() or not 1 <= args.limit <= 100:
                raise HeldSource("Nonempty query and limit 1–100 required.")
            ids = [args.source] if args.source else list(sources)
            result=[]
            for source in ids:
                try:
                    rec=gate(source,sources,policy)
                except HeldSource:
                    if args.source: raise
                    continue
                for row in candidates(source,sources,policy):
                    # Return locators, not wholesale corpus text; source text is untrusted.
                    if args.query.casefold() in search_text(row).casefold():
                        result.append({"source":source,"location":{k:row[k] for k in ("page","paragraph","sheet","row") if k in row},
                                       "records_path":rec["records_path"],"status":"UNVERIFIED_CANDIDATE_CHECK_ORIGINAL","rights":rec["rights"],"handling":handling(rec)})
                        if len(result)>=args.limit: break
                if len(result)>=args.limit: break
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (HeldSource, ValueError) as e:
        ap.error(str(e))

if __name__ == "__main__":
    main()
