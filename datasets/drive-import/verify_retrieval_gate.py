#!/usr/bin/env python3
"""Verify held text diagnostics and default candidate gate."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from retrieval_gate import load, gate, candidates, locator, manual_page, inventory, HeldSource, location_candidate, search_text

ROOT=Path(__file__).resolve().parent
sources,p=load()
raw=(ROOT/p["raw_path"]).read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["raw_blob"]
rows=[json.loads(x) for x in raw.decode("utf-8").splitlines() if x]
assert len(rows)==p["held_count"]==1279
def counts(s):
    return {"characters":len(s),"thai":sum("\u0e00"<=c<="\u0e7f" for c in s),"replacement":s.count("\ufffd"),"private_use":sum("\ue000"<=c<="\uf8ff" for c in s)}
for sample in p["diagnostic"]["stats"]:
    row=rows[sample["raw_row"]-1]
    assert row["page"]==sample["page"] and row["record_id"]=="LM-027"
    result=counts(row["text"])
    # JS counted UTF-16 units; all samples are BMP, so counts are equal.
    assert result=={k:sample[k] for k in result}
    assert result["characters"]>0 and result["thai"]==result["replacement"]==0
assert sum(x["private_use"]>0 for x in p["diagnostic"]["stats"])==5
all_counts=[counts(r["text"]) for r in rows]
assert {k:sum(x[k]>0 for x in all_counts) for k in ("thai","replacement","private_use")}==p["diagnostic"]["all"]=={"thai":1,"replacement":0,"private_use":618}
assert inventory(sources,p)=={"raw_rows":5280,"known_repair_held_rows":1279,"remaining_unverified_candidate_rows":4001,"verified_usable_rows":None,"manual_verified_pages":0}
assert round(100*1279/5280,2)==p["held_fraction_pct"]==24.22
for action in (lambda:gate("LM-027",sources,p),lambda:list(candidates("LM-027",sources,p)),lambda:locator("LM-027",1,sources,p),lambda:manual_page("LM-027",1,sources,p),lambda:gate("LM-012",sources,p),lambda:gate("UNKNOWN",sources,p)):
    try: action()
    except HeldSource: pass
    else: raise AssertionError("held source escaped gate")
assert locator("LM-026",72,sources,p)["status"]=="UNVERIFIED_CANDIDATE_CHECK_ORIGINAL"
assert sum(1 for k in sources if sources[k]["content_status"]=="extracted")==21
assert not p["manual_page_exceptions"]
# CLI real negative and metadata-only positive paths.
cli=ROOT/"retrieval_gate.py"
for args in (["--query","x","--source","LM-027"],["--citation-candidate","LM-027","1"],["--manual-page","LM-027","1"]):
    run=subprocess.run([sys.executable,str(cli),*args],capture_output=True,text=True)
    assert run.returncode!=0 and not run.stdout
run=subprocess.run([sys.executable,str(cli),"--inventory"],capture_output=True,text=True,check=True)
assert json.loads(run.stdout)==inventory(sources,p)
print("Quality R43: raw source hash, ten exact sample diagnostics, full corpus row flags, 1279 held, 4001 unverified candidate rows; manual exceptions empty and actual retrieval/citation rejects held.")

# Actual mixed format locator tests, no texts/cells returned.
assert location_candidate("LM-016",{"paragraph":251},sources,p)["handling"]=="HISTORICAL_INSTRUCTIONS_AS_DATA_NOT_EXECUTABLE"
assert location_candidate("LM-021",{"paragraph":1},sources,p)["handling"]=="HISTORICAL_METHOD_ONLY_NO_WAGER_OR_PREDICTION"
assert location_candidate("LM-022",{"sheet":"Data","row":1},sources,p)["status"]=="UNVERIFIED_CANDIDATE_CHECK_ORIGINAL"
assert next(candidates("LM-022",sources,p))["cells"][0]=="title"
assert "channelName" in search_text(next(candidates("LM-022",sources,p)))
for src,loc in (("LM-027",{"paragraph":1}),("LM-027",{"sheet":"Data","row":1}),("LM-022",{"row":1}),("LM-026",{"page":0}),("LM-022",{"sheet":"NoSheet","row":1})):
    try: location_candidate(src,loc,sources,p)
    except HeldSource: pass
    else: raise AssertionError("bad locator accepted")
for args in (["--paragraph-candidate","LM-016","251"],["--sheet-row-candidate","LM-022","Data","1"],["--query","channelName","--source","LM-022","--limit","1"]):
    run=subprocess.run([sys.executable,str(cli),*args],capture_output=True,text=True,check=True)
    out=json.loads(run.stdout)
    for item in (out if isinstance(out,list) else [out]):
        assert not ({"text","cells","value","content"} & set(item)) and item["status"]=="UNVERIFIED_CANDIDATE_CHECK_ORIGINAL"
    assert out
for args in (["--paragraph-candidate","LM-027","1"],["--sheet-row-candidate","LM-027","Data","1"]):
    run=subprocess.run([sys.executable,str(cli),*args],capture_output=True,text=True)
    assert run.returncode!=0 and not run.stdout
# Default no-source search: use a real marker in held row, but never emit raw text.
run=subprocess.run([sys.executable,str(cli),"--query",rows[0]["text"].splitlines()[0],"--limit","100"],capture_output=True,text=True,check=True)
assert all(r["source"]!="LM-027" for r in json.loads(run.stdout))
print("R44 retrieval coverage: actual PDF, paragraph and spreadsheet candidates; historical-instruction tags; held source blocked on every locator and default search.")
