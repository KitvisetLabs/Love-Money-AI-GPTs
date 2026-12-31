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
def verify_r02():
    """Validate R02 register structure and synthetic arithmetic only."""
    packet = json.loads((DATA / "LM-HIST-POL-REL-R02-ENG.json").read_text(encoding="utf-8"))
    sources = {r["id"]: r for r in packet["sources"]}
    assert len(sources) == len(packet["sources"]) == 2
    assert len({r["id"] for r in packet["claims"]}) == len(packet["claims"]) == 8
    for r in packet["claims"]:
        assert r["source_id"] in sources
        assert all(r.get(k) for k in ("locator", "classification", "claim_th", "limit_th", "next_action", "period_region", "lane_ids"))
    for s in sources.values():
        assert s["url"].startswith("https://") and all(s.get(k) for k in ("creator", "version", "rights", "accessed"))
    expected = {"LM-HIST", "LM-POL", "LM-SOC", "LM-REL", "LM-ATH", "LM-FUT", "LM-MODEL", "LM-AI"}
    assert {r["id"] for r in packet["lanes"]} == expected and len(packet["lanes"]) == 8
    assert all(set(r["lane_ids"]) <= expected for r in packet["claims"])
    assert packet["model"]["status"] == "SYNTHETIC_NOT_MEASURED"
    assert len(packet["model"]["fixtures"]) == 4
    for q in packet["model"]["fixtures"]:
        assert q["actual_collection"] is None
        assert q["stated_fraction_numerator"] == 1 and q["stated_fraction_denominator"] == 15
        assert q["hypothetical_assessed_amount_units"] * 15 == q["assessed_movable_goods_units"]
    print("R02: verified 2 source versions, 8 scoped claims, 8 lane statuses, 4 synthetic assessment checks; no actual tax collection data.")

def verify_r03():
    p = json.loads((DATA / "LM-HIST-POL-REL-R03-1225-ADMIN.json").read_text(encoding="utf-8"))
    assert len({s["id"] for s in p["sources"]}) == 4
    assert len({c["id"] for c in p["claims"]}) == 7
    assert all(c["source_id"] in {s["id"] for s in p["sources"]} for c in p["claims"])
    assert len({x["id"] for x in p["lanes"]}) == 8
    a = p["accounting"]
    assert sum(a["documented_scheduled_installments_marks"]) == a["documented_obligation_marks"] == a["sum_scheduled_marks"] == 20000
    assert a["paid_marks"] is None and a["arrears_marks"] is None
    m = p["illustrative_event_model"]
    assert m["status"] == "SYNTHETIC_NOT_MEASURED" and len(m["fixtures"]) == 3
    for x in m["fixtures"]:
        assert 0 <= x["excluded"] <= x["gross"]
        assert x["eligible"] == x["gross"] - x["excluded"]
        assert x["derived_assessment"] * 15 == x["eligible"]
        assert x["actual_receipts"] is None
    print("R03: 4 primary-source records, 7 claims, 8 lanes, one nominal schedule and 3 synthetic checks; no receipts inferred.")

def verify_r04():
    p = json.loads((DATA / "LM-ABHIDHAMMA-R04.json").read_text(encoding="utf-8"))
    h = {r["id"] for r in p["historical_sources"]}
    s = {r["id"] for r in p["doctrinal_sources"]}
    a = {r["id"] for r in p["passages"]}
    assert len(h) == 5 and len(s) == 6 and len(a) == 16
    assert sum(len(v["tokens"]) for v in p["passages"]) == p["checks"]["token_hits"] == 34
    assert all(v["source"] in s for v in p["passages"])
    assert len({r["id"] for r in p["coding"]}) == 8
    assert {r["source_id"] for r in p["coding"]} == h
    assert all(set(r["passage_ids"]) <= a for r in p["coding"])
    assert all(v[k] is None for v in p["coding"] for k in ("actual_receipts","inner_intention","supernatural_causation","abhidhamma_historical_influence"))
    assert len({r["id"] for r in p["lanes"]}) == 8
    assert len({r["id"] for r in p["owner_sources"]}) == 5
    print("R04: 8 historical codings, 5 source records, 16 doctrinal locators, 34 declared token checks, 8 lanes; evidence boundaries verified structurally.")

def verify_r05():
    p = json.loads((DATA / "LM-HIST-REL-R05.json").read_text(encoding="utf-8"))
    assert len({s["id"] for s in p["sources"]}) == 3
    assert len({r["id"] for r in p["rows"]}) == 7
    assert {r["source"] for r in p["rows"]} == {s["id"] for s in p["sources"]}
    assert all(set(r["lens"]) <= {s["id"] for s in p["doctrinal_locators"]} for r in p["rows"])
    assert all(r[k] is None for r in p["rows"] for k in ("actual_tax_receipts","measured_compliance","actor_mental_state","supernatural_effect","historical_buddhist_influence"))
    d = p["enforcement_design"]
    assert d["scheduled_readings_per_county_year"] == 4 and d["design_panel_count"] == 3 and d["permitted_attending_count"] == 2
    assert d["actual_readings"] is None and d["actual_panel_cases"] is None
    assert len({r["id"] for r in p["lanes"]}) == 8
    print("R05: three dated primary sources, seven scoped records, nominal design quantities and eight lanes; actual enforcement unknown.")

def verify_r06():
    p = json.loads((DATA / "LM-HIST-POL-R06.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 3
    assert len({r["id"] for r in p["rows"]}) == 7
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    assert all(r[k] is None for r in p["rows"] for k in ("actual_tax_rate","actual_tax_receipts","verified_representativeness","actor_intention"))
    def state(a, d):
        return "CONTESTED_IN_RECORDS" if a and d else "DISPUTED_ONLY" if d else "APPROVAL_REPORTED_ONLY" if a else "UNKNOWN"
    m = p["event_model"]
    assert {(r["approval_report"],r["dispute"]) for r in m["fixtures"]} == {(True,True),(True,False),(False,True),(False,False)}
    assert all(state(r["approval_report"],r["dispute"]) == r["state"] for r in m["fixtures"] + m["events"])
    assert len(m["events"]) == 2 and all(r["actual_consent"] is None and r["actual_receipts"] is None for r in m["events"])
    assert len({r["id"] for r in p["lane_status"]}) == 8
    print("R06: 3 primary source IDs, 7 rows, 4 coding fixtures, 2 distinct dated events, 8 lanes. Actual consent and receipts unknown.")

def verify_r07():
    p = json.loads((DATA / "LM-HIST-REL-R07.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 2
    assert len({r["id"] for r in p["rows"]}) == 7
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    assert all(r[k] is None for r in p["rows"] for k in ("actual_receipts","prior_actual_rate","actual_produce"))
    m = p["model"]
    assert m["status"] == "CONDITIONAL_SYNTHETIC_ONLY" and len(m["fixtures"]) == 3
    for r in m["fixtures"]:
        assert r["one_eighth"] * 8 == r["hypothetical_produce_units"]
        assert r["one_sixth_comparator"] * 6 == r["hypothetical_produce_units"]
        assert r["difference"] == r["one_sixth_comparator"] - r["one_eighth"]
        assert r["actual_receipts"] is None and r["alternative_bounty_branch"] is None
    assert len({r["id"] for r in p["lane_status"]}) == 8
    print("R07: one inscribed primary record and one scholarly re-reading, seven located claims, three conditional arithmetic fixtures, eight lanes. No actual fiscal receipts.")

def verify_r08():
    p = json.loads((DATA / "LM-HIST-POL-R08.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 3
    assert len({r["id"] for r in p["rows"]}) == 9
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    assert all(r["actual_payment"] is None and r["actual_enforcement"] is None for r in p["rows"])
    m = p["models"]
    assert m["status"] == "CONDITIONAL_SYNTHETIC_ONLY"
    assert len(m["share"]) == 4
    for r in m["share"]:
        assert r["den"] in (2,3) and r["owner"] * r["den"] == r["yield"]
        assert r["owner"] + r["cultivator"] == r["yield"] and r["actual_paid"] is None
    assert {r["qualifying_loss"] for r in m["relief_harper"]} == {True,False}
    for r in m["relief_harper"]:
        expected = 0 if r["qualifying_loss"] else None
        assert r["grain_return_due_for_year"] == r["interest_due_for_year"] == expected
        assert r["principal_forgiven"] is None and r["actual_paid"] is None
    assert len({r["id"] for r in p["lane_status"]}) == 8
    print("R08: 3 source IDs, 9 claims, 4 share fixtures, 2 legal branches, 8 lanes; no actual payments.")

def verify_r09():
    from fractions import Fraction
    p = json.loads((DATA / "LM-HIST-POL-R09.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 6 and len({r["id"] for r in p["rows"]}) == 9
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    a = p["account"]
    assert sum(a["installments_minas"]) == a["principal_minas"] == 6 and a["case_same_transaction"]
    assert a["late_shekels_per_mina_per_month"] == 3
    assert all(a[k] is None for k in ("actual_paid_minas","actual_late_months","actual_interest_shekels"))
    q = p["quittance"]
    def f(k):
        return Fraction(q[k]["num"],q[k]["den"])
    assert f("larsen_value_minas") - f("museum_case_value_minas") == f("difference_minas") == Fraction(1,6)
    assert q["actual_cash_silver_received"] is None and q["documented_merchandise_equivalent"]
    assert q["copper_quittance_separate_talents"] == 10
    assert len(p["fixtures"]) == 3
    for x in p["fixtures"]:
        assert 0 <= x["assumed_late_minas"] <= 6
        assert x["nominal_interest_shekels"] == 3*x["assumed_late_minas"]*x["months"]
    assert len({r["id"] for r in p["lane_status"]}) == 8
    print("R09: 6 source locators, 9 claims, schedule arithmetic, variant fraction, 3 synthetic fixtures, 8 lanes; no cash inferred.")

def verify_r10():
    import math
    p = json.loads((DATA / "LM-HIST-REL-R10.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 3 and len({r["id"] for r in p["rows"]}) == 7
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    a = p["account"]
    computed = [
        a["monthly_forecast"]*a["months"],
        a["reported_collected"]+a["reported_remaining"],
        sum(a["remaining_item_amounts"]),
        100*a["reported_remaining"]/a["five_month_forecast"],
        a["five_month_forecast"]-a["reported_collected"]
    ]
    assert len(p["counterexamples"]) == 5
    for val,r in zip(computed,p["counterexamples"]):
        assert math.isclose(val,r["computed"],abs_tol=1e-10)
        assert math.isclose(val-r["stated"],r["difference"],abs_tol=1e-10)
        assert r["result"] == ("MATCH" if math.isclose(val,r["stated"],abs_tol=1e-10) else "MISMATCH")
    assert [r["result"] for r in p["counterexamples"]].count("MISMATCH") == 4
    assert a["actual_arrears_only"] is None and a["independently_confirmed_cash"] is None
    assert len(p["method"]) == 5 and len({r["id"] for r in p["lane_status"]}) == 8
    print("R10: 3 historic source locators, 7 claims, 5 actual accounting checks (4 mismatches), 5-step method, 8 lanes. Original values retained.")

def verify_r11():
    p = json.loads((DATA / "LM-HIST-REL-R11.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 2 and len({r["id"] for r in p["rows"]}) == 8
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    w = p["wages"]
    assert len(w) == 8 and all(r["group_cost_dirhams"] / r["days"] == r["derived_group_cost_per_day"] == 2.75 and r["personal_wage"] is None for r in w)
    assert sum(r["days"] for r in w) == p["recto"]["sum_days"] == 19
    assert sum(r["group_cost_dirhams"] for r in w) == p["recto"]["sum_cost"] == 52.25
    assert p["recto"]["actual_individual_wage"] is None and p["recto"]["actual_verified_payment"] is None
    v = p["verso"]
    calculated = [v["english_later"]-v["english_base"],v["conditional_alternative_later"]-v["english_base"],v["reported_difference"]-v["reported_gold_adjustment"],v["reported_balance"]-v["explicit_error"],v["reported_remainder"]+sum(v["additional_amounts"]),v["reported_remainder"]+sum(v["additional_amounts"][:-1])]
    assert len(p["checks"]) == 6
    for x,r in zip(calculated,p["checks"]):
        assert x == r["computed"] and x-r["stated"] == r["difference"]
        assert (x == r["stated"]) == r["result"].startswith("MATCH")
    assert [r["result"] for r in p["checks"]].count("MATCH_IF_READING") == 1
    assert [r["result"] for r in p["checks"]].count("MATCH_IF_INCLUDED") == 1
    assert v["independently_verified_cash"] is None
    assert len(p["method"]) == 5 and len({r["id"] for r in p["lane_status"]}) == 8
    print("R11: 8 document claims, 8 group-cost rows, 6 accounting checks, explicit source error correction, 8 lanes; conditional reading not silently substituted.")

def verify_r12():
    p = json.loads((DATA / "LM-HIST-REL-R12.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]}) == 2 and len({r["id"] for r in p["rows"]}) == 8
    assert {r["source"] for r in p["rows"]} == {r["id"] for r in p["sources"]}
    a=p["case1156"]
    v=a["repair_credit"]-a["countervalue"]-a["rent_due"]
    h=a["additional_repair"]/2
    vals=[v,h,v+a["translated_share"],v+h,a["monthly_offset"]*a["months"]]
    assert len(p["checks"])==5
    for x,r in zip(vals,p["checks"]):
        assert x==r["computed"] and x-r["stated"]==r["difference"]
        assert (x==r["stated"])==r["result"].startswith("MATCH")
    assert sum(r["result"]=="MISMATCH" for r in p["checks"])==2
    assert a["actual_offset_completed"] is None and a["actual_cash_received"] is None
    assert p["case1180"]["actual_independent_cash"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R12: 2 source records, 8 claims, 5 numeric checks, 2 mismatches; source variants and unknown outcomes preserved.")

def verify_r13():
    p=json.loads((DATA / "LM-HIST-REL-R13.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==9
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_receipts"] is None for r in p["rows"])
    v=p["variant"]
    assert v["demotic_year"]-v["greek_year"]==v["difference"]==1 and v["resolved"] is None
    m=p["model"]
    assert all(m[k] is None for k in ("actual_original_dues","actual_paid","universal_tax_rate"))
    assert len(m["fixtures"])==3
    for r in m["fixtures"]:
        assert 3*r["remitted"]==2*r["original_cloth_dues"] and 3*r["remaining"]==r["original_cloth_dues"]
        assert r["remitted"]+r["remaining"]==r["original_cloth_dues"] and r["actual_paid"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R13: 3 locators, 9 claims, preserved year variant, 3 clause-specific fixtures, 8 lanes. Actual tax receipts unknown.")

def verify_r14():
    p=json.loads((DATA / "LM-HIST-REL-R14.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_cash_independently_verified"] is None for r in p["rows"])
    a=p["account"]
    assert a["greek_tax_year"]-a["demotic_translation_year"]==p["checks"]["year_delta"]==1
    assert a["demotic_translation_year"]-a["demotic_transcription_numeral"]==p["checks"]["transcription_delta"]==7
    assert a["same_obligation"] is None and a["conversion"] is None
    t=p["transfer"]
    assert t["price"] is None and t["actual_tax"] is None
    assert len(t["fixtures"])==3 and all(x*5==y*100 for x,y in t["fixtures"])
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R14: 3 sources, 8 claims, 2 preserved numeral discrepancies, 3 conditional fixtures, 8 lanes.")

def verify_r15():
    p=json.loads((DATA / "LM-HIST-REL-R15.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==2 and len({r["id"] for r in p["rows"]})==9
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_payment_independently_verified"] is None for r in p["rows"])
    a=p["receipt"]
    assert a["greek_drachmas"]/a["demotic_kite"]==a["derived_document_ratio"]==20
    assert a["first_date_bce"]-a["alternate_date_bce"]==11
    assert a["universal_exchange_rate"] is None and a["independent_cash"] is None
    o=p["oath"]
    assert o["greek_transcribed_year"]==o["metadata_year"]==24
    assert o["greek_translated_year"]==o["demotic_year"]==23
    assert all(o[k] is None for k in ("actual_arrears_amount","actual_collection","actual_punishment"))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R15: two source records, nine observations, one document-local ratio, preserved date discrepancies; no cash or oath outcome inferred.")

def verify_r16():
    p=json.loads((DATA / "LM-HIST-REL-R16.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==9
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["independent_bank_receipt"] is None and r["confirmed_release"] is None for r in p["rows"])
    a=p["guaranty"]
    assert a["greek_drachmas"]/a["demotic_deben"]==a["conditional_notation_ratio"]==20
    assert a["greek_catalogue_day"]-a["demotic_catalogue_day"]==a["gregorian_discrepancy_days"]==4
    assert a["actual_interest"] is None and a["actual_release"] is None
    b=p["installments"]
    assert b["reported_paid_count"]+b["remaining_count"]==b["implied_total_count"]==4
    assert b["reported_paid_count"]/b["implied_total_count"]==b["conditional_equal_principal_paid_fraction"]==0.25
    assert all(b[k] is None for k in ("actual_paid_fraction","actual_paid_amount","actual_xenon_payment"))
    assert not b["original_demotic_online"]
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R16: four primary record locators, nine observations, source-date variant, conditional parallel amount and installment count; eight lanes.")

def verify_r17():
    p=json.loads((DATA / "LM-HIST-REL-R17.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    a=p["case17"]
    assert a["reported_first"]+a["reported_remaining"]==a["conditional_total"]==320
    assert a["reported_first"]/a["conditional_total"]==a["conditional_first_fraction"]==0.25
    assert a["reported_remaining"]/a["remaining_years"]==a["conditional_mean_annual"]==80
    assert all(a[k] is None for k in ("first_metal","actual_total","actual_paid_fraction"))
    b=p["case20"]
    assert b["reported_total"]/4==b["quarter"]==270
    assert b["gold_amount"]+b["copper_against_silver"]==b["reported_annual"]==360
    assert b["reported_annual"]*b["years"]==sum(b["property_allocations"])==b["reported_total"]==1080
    assert b["alternate_date_days"][0]-b["alternate_date_days"][1]==10
    assert b["actual_total"] is None and b["common_denomination_verified"] is None
    d=p["final_date"]
    assert d["berlin_day"]-d["elephantine_day"]==d["difference"]==4
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R17: 4 record locators, 8 observations, seven nominal checks and two date differences; eight lanes, no actual settlement.")

def verify_r18():
    p=json.loads((DATA / "LM-HIST-REL-R18.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_receipt_independently_verified"] is None for r in p["rows"])
    a=p["recto"]; b=p["verso"]
    assert a["denomination_uncertain"] and a["bank_phrase_cancelled"] and a["related_amount"]==240
    assert a["date"]!=b["date"]
    assert b["talents_before"]==b["talents_after"]==2
    assert b["drachmas_before"]-b["advance_drachmas"]==b["drachmas_after"]==1800
    c=p["phatres"]
    assert c["offered_copper_drachmas"]/c["years"]==c["conditional_mean_per_year"]==300
    assert c["additional_metal"] is None and c["additional_schedule"] is None and c["actual_payment"] is None
    assert p["oath"]["area_uncertain"] and p["oath"]["ownership_adjudicated"] is None
    assert p["revision"]["actual_final_xenon_payment"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R18: four record locators, eight observations, same-sheet arithmetic and distinct conditional offer; eight lanes.")

def verify_r19():
    p=json.loads((DATA / "LM-HIST-REL-R19.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==5 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_receipt"] is None and r["actual_outcome"] is None for r in p["rows"])
    a=p["rule"]
    assert a["remaining_years"]+1==a["total_instalments"]==4
    assert a["first_fraction"]==0.25 and a["minimum_post_sale_raise"]==0.10
    for x in a["fixtures"]:
        assert x["price"]==4*x["initial"]==x["initial"]+x["remaining"]
        assert x["price"]*11==x["min_post_sale_bid"]*10
    assert p["bid"]["new_bid"] is None and p["bid"]["rule_application"] is None
    assert p["counterexample"]["identical_payment_stage"] is None
    assert p["revision"]["resolved"] is None and p["revision"]["one_bilingual_event"]
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R19: 4 primary locators, 1 scholarly interpretation, 8 observations, conditional rule fixtures, source-direction revision; 8 lanes.")

def verify_r20():
    p=json.loads((DATA / "LM-HIST-REL-R20.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["independent_bank_ledger"] is None for r in p["rows"])
    assert len(p["receipts"])==p["distinct_events"]==2
    assert {x for r in p["receipts"] for x in r["witnesses"]}=={r["id"] for r in p["sources"]}
    for a in p["receipts"]:
        assert a["reported_deposit"]-a["reported_received"]==a["derived_unallocated"]==0
        assert a["actual_independent_bank_transfer"] is None
    assert p["receipts"][1]["receipt_date"] is None and p["aggregate_for_cohort"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R20: four locators, eight claims, two distinct receipt assertions, two balance checks, date uncertainty; eight lanes.")

def verify_r21():
    p=json.loads((DATA / "LM-HIST-REL-R21.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_bank_ledger"] is None for r in p["rows"])
    a=p["receipt"]; d=p["dates"]
    assert a["total_reported_deben"]-a["new_reported_deben"]==a["derived_prior_if_same_ledger"]==1
    assert a["total_reported_deben"]+a["new_reported_deben"]==a["incorrect_double_count"]==3
    assert a["independent_actual_cash"] is None and a["actual_rate"] is None
    assert d["early_bce"]-d["later_bce"]==d["calendar_year_difference"]==25
    assert d["resolved_sequence"] is None and d["person_same"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R21: four Persian-era records, eight claims, receipt total and date boundaries; eight lanes.")

def verify_r22():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R22.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["independent_actual_income"] is None and r["actual_penalty"] is None for r in p["rows"])
    g=p["grant"]
    assert g["independent_contracts"]==1 and g["summary_unit"]!=g["line_unit"] and g["resolved_unit"] is None
    assert g["witnesses_original"]==g["witnesses_copy"]==8
    for r in g["fixtures"]:
        assert 3*r["daughter_chest"]==r["father_chest"] and 3*r["daughter_allotment"]==r["father_allotment"]
    e=p["exchange"]
    assert sum(Fraction(x,y) for x,y in e["fractions"])==e["same_unit_conditional_sum"]==1
    assert e["intermediate_deben"]+e["same_unit_conditional_sum"]==e["penalty_deben"]==20
    assert e["received_days"] is None and e["actual_unit_conversion"] is None and e["actual_outcome"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R22: three source records, eight claims, original/copy, two share fixtures, conditional fraction sum, eight lanes.")

def verify_r23():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R23.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==2 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    d=p["debt"]; s=p["sale"]; m=p["model"]
    assert d["summary_karsh_missing"] and d["resolved_date"] is None
    assert s["shekels"]+s["erased_shekel_increment"]==s["conditional_before_erasure"]==5
    assert d["karsh"]*m["conditional_shekel_per_karsh"]+d["shekels"]==m["conditional_karsh_shekel_total"]==14
    assert m["conditional_karsh_shekel_total"]/d["restored_staters"]==m["conditional_shekels_per_stater"]==2
    assert Fraction(s["penalty_karsh"]*m["conditional_shekel_per_karsh"],m["conditional_karsh_shekel_total"])==Fraction(m["conditional_penalty_ratio"]["num"],m["conditional_penalty_ratio"]["den"])
    assert d["actual_repayment"] is None and d["actual_rate"] is None and s["actual_fine"] is None and m["actual_market_rate"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R23: two source locators, eight claims, restored/erased values and conditional arithmetic, eight lanes.")

def verify_r24():
    p=json.loads((DATA / "LM-HIST-REL-R24.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    g=p["gift"]; s=p["sale"]; m=p["model"]
    assert s["karsh"]*m["assumed_shekels_per_karsh"]+s["shekels"]==s["ionian_staters"]*m["conditional_document_shekels_per_stater"]+s["ionian_shekels"]==m["conditional_total_shekels"]==13
    assert m["conditional_document_shekels_per_stater"]==m["r23_conditional_shekels_per_stater"]==2
    assert g["museum_year_bce"]-s["museum_year_bce"]==m["elapsed_year_labels"]==32
    assert g["half_room_fraction"]==[1,2] and m["whole_house_fraction_sold"] is None
    assert all(x is None for x in (g["actual_penalty"],s["actual_penalty"],s["actual_price_cash"],m["actual_market_rate"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R24: two primary excerpts, two museum metadata records, eight observations, conditional dual notation, no actual payment or whole property assumption.")

def verify_r25():
    p=json.loads((DATA / "LM-HIST-REL-R25.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    t=p["tam"]; w=p["wife"]; g=p["gift"]; m=p["model"]
    assert t["text_regnal_year"]!=t["metadata_regnal_year"] and t["resolved_regnal_year"] is None and t["resolved_total"] is None and t["erased_half"]
    assert t["wife_dissolution_shekels"]==t["husband_dissolution_shekels"]==[15,2]
    assert w["total"]==w["husband_initiated_restitution"]
    assert [a-b for a,b in zip(w["total"],w["wife_initiated_restitution"])]==m["component_difference"]==[w["bridewealth_karsh"],0,0]
    assert g["distinct_from_marriage_contract"] and g["donor_penalty_karsh"]==g["challenger_penalty_karsh"]==30
    assert all(x is None for x in (t["actual_payment"],w["actual_payment"],w["actual_dissolution"],g["actual_penalty"],m["actual_conversion"],m["summed_penalty"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R25: three primary records, eight observations, exact component difference, separate clauses and unresolved variants, eight lanes.")

def verify_r26():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R26.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    f=p["free"]; g=p["grain"]; s=p["silver"]
    assert f["prior_marriage_year_bce"]-f["declaration_year_bce"]==f["conditional_year_label_difference"]==22
    assert f["release_trigger"]=="declarant_death" and f["actual_release_date"] is None
    assert f["other_claim_penalty_karsh"]==f["support_refusal_penalty_karsh"]==50
    assert g["borrowed"]==g["promised"]==[2,3] and g["default_cure_days"]==20
    assert Fraction(*s["restored_principal_shekels"])*s["hallurs_per_shekel_month"]==s["reported_month_hallurs"]==s["conditional_month_hallurs"]==7
    assert s["doubling_uncertain"] and s["capitalization_clause"]
    assert all(x is None for x in (f["actual_fine"],g["actual_repayment"],g["actual_seizure"],s["actual_hallurs_per_shekel"],s["actual_effective_rate"],s["actual_receipt"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R26: three primary records, eight observations, conditional release, equal grain vectors, restored interest check; eight lanes.")

def verify_r27():
    p=json.loads((DATA / "LM-HIST-REL-R27.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    b=p["balance"]; c=p["counts"]; k=b["document_karsh_shekel_standard"]
    norm=lambda a:a[0]*k+a[1]
    assert b["karsh"]*k+b["shekels"]==b["normalized_total"]==318
    assert sum(map(norm,[b["yaho_erc"],b["eshem"],b["anat"]]))==b["erc_allocated"]==406
    assert sum(map(norm,[b["yaho_porten"],b["eshem"],b["anat"]]))==b["porten_allocated"]==316
    assert b["erc_allocated"]-b["normalized_total"]==b["erc_over_total"]==88
    assert b["normalized_total"]-b["porten_allocated"]==b["porten_unallocated"]==2
    assert c["before"]+c["after"]==c["total"]==128
    assert c["before"]*c["nominal_each"]==c["nominal_before"]==236
    assert c["total"]*c["nominal_each"]==c["nominal_total"]==256
    assert b["normalized_total"]-c["nominal_before"]==c["scope_difference_before_vs_balance"]==82
    assert b["normalized_total"]-c["nominal_total"]==c["scope_difference_all_vs_balance"]==62
    assert b["normalized_total"]+c["after"]*c["nominal_each"]==c["conditional_after_balance"]==338
    assert all(x is None for x in (b["actual_unallocated"],b["resolved_yaho"],c["actual_end_balance"],c["actual_payer_population"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R27: four primary/edition/scholarly sources, eight observations, competing allocation totals and staged contributor scope; eight lanes.")

def verify_r28():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R28.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    r=p["ration"]; q=r["conditional_quarters_per_ardab"]
    assert sum(g["people"] for g in r["groups"])==r["reported_people"]==54
    for g in r["groups"]:
        assert g["people"]*(g["ardabs"]+Fraction(g["quarters"],q))==g["reported_subtotal"]
    assert sum(g["reported_subtotal"] for g in r["groups"])==r["reported_total_ardabs"]==100
    assert Fraction(r["reported_total_ardabs"],r["reported_people"])==Fraction(*r["conditional_weighted_mean"])
    assert sum(g["restored"] for g in r["groups"])==2
    assert p["fragment"]["joined_heading"] and p["fragment"]["independent_records_count"]==1
    assert all(x is None for x in (r["actual_grain_paid"],r["actual_silver_paid"],r["actual_receipt"],p["period"]["same_scope_as_group"],p["period"]["actual_total"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R28: 3 sources, 8 observations, three conditional group subtotals and matching 54/100 totals, eight lanes.")

def verify_r29():
    p=json.loads((DATA / "LM-HIST-REL-R29.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    assert len(p["subtotals"])==4
    for x in p["subtotals"]:
        assert sum(x["components"])==x["total"] and not x["certain_independent_household"]
    r=p["reconstruction"]
    assert r["old_columns_range"]==[3,4] and r["later_surviving_columns"]==6
    assert r["marginal_entry_if_ordinal"]-r["surviving_person_rows"]==r["conditional_minimum_rows_not_surviving"]==24
    assert all(r[k] is None for k in ("actual_household_count","actual_population","actual_tax_rate","actual_collection","independent_household_total"))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R29: 3 source records, 8 observations, 4 local matched subtotals and conditional reconstructed row gap, eight lanes.")

def verify_r30():
    p=json.loads((DATA / "LM-HIST-REL-R30.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    a=p["private"]; b=p["lease"]
    assert [x+y for x,y in zip(a["grain_for_house"],a["grain_for_jathma"])]==a["stated_sum"]==[1,8]
    assert len(a["branches"])==3 and a["boat_share_fraction"] is None and a["actual_branch"] is None
    assert sum(b["recorded_nail_groups"])==b["stated_nail_subtotal"]==425
    assert b["other_nail_counts"]==[200,200] and b["unit_role"]=="material weight under Persian standard"
    assert b["completion_catalogue_assertion"] and b["completion_translation_fragmentary"] and b["independent_lease_count"]==1
    assert all(x is None for x in (a["actual_grain_value"],a["actual_rent"],b["independent_completion"],b["actual_cash_payment"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R30: two primary records and one scholarly locator, eight claims, component sum, subset reconciliation and conditional branches; eight lanes.")

def verify_r31():
    p=json.loads((DATA / "LM-HIST-REL-R31.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==3 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    r=p["ritual"]; a=p["amounts"]
    assert len(set(r["petition"]) & set(r["memo"]) & set(r["draft"]))==r["listed_intersection_count"]==2
    assert len(r["petition"])==3 and not r["memo_omission_explicit_prohibition"] and r["draft_negation_restored"]
    assert a["draft_barley_ardabs_restored"]//a["named_persons"]==a["conditional_equal_share_ardabs"]==200
    assert a["petition_merit_comparison_silver_talents"]==a["draft_barley_ardabs_restored"]==1000 and not a["same_measure"]
    assert all(x is None for x in (r["actual_practice"],a["petition_gold_amount"],a["draft_silver_amount"],a["actual_share"],a["actual_payment"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R31: three primary records, eight observations, ritual listing/negative restoration and unit-safe conditional amount; eight lanes.")

def verify_r32():
    p=json.loads((DATA / "LM-HIST-REL-R32.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==5 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; c=p["chronology"]
    assert m["land_penalty_karsh"]//m["bequest_penalty_karsh"]==m["land_to_bequest_nominal_ratio"]==2
    assert m["bequest_penalty_karsh"]//m["goods_penalty_karsh"]==m["bequest_to_goods_nominal_ratio"]==2
    assert m["hyr_penalty_karsh"]==m["hyr_price_shekel"]==5 and m["bequest_repeat_count"]==2
    assert m["land_bequest_document_link_explicit"] and m["identity_of_boundary_orientation_unresolved"]
    assert c["bequest_candidates_bce"]==[460,459] and c["goods_catalogue_display"]=="440 August 26 CE" and c["goods_proposed_year_bce"]==440
    assert all(x is None for x in (m["bequest_clauses_cumulative"],m["all_actual_penalty_payments"],m["hyr_actual_payment_independent"],c["independent_calendar_recalculation"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R32: four primary records and one date witness, eight observations, explicit legal chain, conditional ratios and date conflict; eight lanes.")

def verify_r33():
    p=json.loads((DATA / "LM-HIST-REL-R33.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==5 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; u=m["units"]; v=p["variants"]
    k,s,q=u["shekels_per_karsh"],u["hallurs_per_shekel"],u["quarters_per_shekel"]
    assert len(m["valued_items"])==8 and sum(i[1]*s+i[2]*(s//q) for i in m["valued_items"])==m["item_sum_hallurs"]==2420
    assert 6*k*s+5*s+20==m["stated_total_hallurs"]==m["body_branch_hallurs"]==m["item_sum_hallurs"]+m["body_mohar_shekel"]*s==2620
    assert m["item_sum_hallurs"]+m["summary_mohar_shekel"]*s==m["summary_branch_hallurs"]==2820
    assert m["summary_branch_hallurs"]-m["stated_total_hallurs"]==m["summary_difference_hallurs"]==200
    assert v["usufruct_catalogue_length_cubits"]!=v["usufruct_alternate_length_cubits"] and v["usufruct_earlier_bequest_link"]
    assert m["unpriced_items_excluded"] and all(x is None for x in (v["resolved_date"],m["actual_receipt_independent"],m["actual_divorce"],m["actual_penalties"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R33: 3 primary records, 2 supporting notes, 8 observations, alternative dowry total and rights branch; eight lanes.")

def verify_r34():
    p=json.loads((DATA / "LM-HIST-REL-R34.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; c=p["chronology"]
    assert m["nominal_penalty_karsh"]==[10,10,10] and m["distinct_trigger_count"]==3
    assert m["goods_house_qualification"]!=m["division_qualification"]
    assert m["division_record_assigned_count"]+m["division_record_deferred_count"]==m["division_record_people_count"]==4
    assert m["house_exception"] and not m["house_universal_waiver"] and m["goods_claim_satisfaction_recorded"]
    assert c["goods_catalogue_display"]=="416 December 16 CE" and c["goods_publisher_year_bce"]==420 and c["prior_r33_marriage_publisher_year_bce"]==449
    assert all(x is None for x in (m["cumulative_actual_penalty"],m["goods_actual_compensation"],m["division_future_actual"],m["division_person_value_model"],c["independent_calendar_recalculation"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R34: 3 primary records, publisher chronology, 8 observations, distinct conditional penalties and claim exception; eight lanes.")

def verify_r35():
    p=json.loads((DATA / "LM-HIST-REL-R35.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==5 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]
    assert len(m["cases"])==4 and all(c["grain"]//c["sheep"]==c["ratio"] and c["grain"]%c["sheep"]==0 for c in m["cases"])
    assert sorted({c["ratio"] for c in m["cases"]})==m["observed_ratio_set"]==[10,20]
    assert {c["ratio"] for c in m["cases"] if c["year"]==24}=={10,20} and m["same_year_counterexample"] and not m["ratio_is_universal"]
    assert sum(m["pf352_allocations"])==m["cases"][0]["sheep"]==8
    a=m["pf362"]; assert a["grain"]//10==a["possible_if_ratio10"]==4 and a["grain"]//20==a["possible_if_ratio20"]==2
    assert all(x is None for x in (a["sheep"],a["actual"],m["pf365"]["grain"],m["pf366"]["sheep"],m["actual_market_price"],m["actual_silver_price"],m["actual_ritual_outcome"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R35: five edition locators, eight observations, four exact exchange cases, same-year counterexample and missing quantity branches; eight lanes.")

def verify_r36():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R36.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==5 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["pt1"]
    assert all(Fraction(c["grain_bar"],c["wine_marris"])==c["ratio"]==3 for c in m["wine_cases"])
    assert Fraction(m["wine_cases"][1]["grain_bar"],m["pf275_previous_erasure_candidate"])==Fraction(*m["pf275_previous_erasure_ratio"])==Fraction(3,4)
    assert m["pf276"]["tarmu_bar"]==m["pf276"]["barley_bar"]==400 and m["pf278"]["grain_bar"]//m["pf278"]["sheep"]==10
    assert a["karsha"]*a["shekels_per_karsha"]+Fraction(*a["shekels"])==a["months"]*Fraction(*a["monthly_shekels"])==Fraction(*a["total_shekels"])==Fraction(65,2)
    assert Fraction(a["sheep_value_shekels"],10)==Fraction(*m["conditional_silver_per_bar"]["sheep10"])
    assert Fraction(a["sheep_value_shekels"],20)==Fraction(*m["conditional_silver_per_bar"]["sheep20"])
    assert Fraction(a["wine_value_shekels"],3)==Fraction(*m["conditional_silver_per_bar"]["wine3"])
    assert m["cross_time_equivalence_assumption"] and all(x is None for x in (a["actual_sheep_count"],a["actual_wine_count"],m["pf277"]["barley_bar"],m["pf279"]["wine_marris"],m["actual_earlier_silver_price"],m["actual_animal_quality"],m["actual_market_externality"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R36: 5 source locators, 8 observations, exact exchange and wage arithmetic, conditional cross-time valuation; eight lanes.")

def verify_r37():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R37.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]
    assert len(m["cases"])==5
    for c in m["cases"]:
        assert sum(g[0] for g in c["groups"])==c["workers"]
        assert sum(g[0]*Fraction(g[1],g[2]) for g in c["groups"])*c["months"]==Fraction(*c["total"])
    assert Fraction(9,2)*Fraction(2,3)==Fraction(*m["pt33_in_kind_equivalent"])==3
    assert Fraction(9,2)-3==Fraction(*m["pt33_remaining_value"])
    assert 4*Fraction(2,3)==Fraction(*m["pt34_35_in_kind_equivalent"])
    assert 4-Fraction(8,3)==Fraction(*m["pt34_35_remaining_value"])
    assert sum(g[0]*Fraction(g[1],g[2]) for g in m["table_display_alternative"])==Fraction(*m["table_display_alternative_sum"])==Fraction(7,3)!=Fraction(*m["body_rate_sum"])==4
    assert not m["table_image_verified"] and m["pt34_35_same_worker_group_editor_claim"] and m["pt34_35_different_periods"]
    assert m["actual_cash_or_in_kind_distribution"] is None and m["actual_distinct_worker_population"] is None
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R37: 5 wage cases, 8 observations, precise group reconciliation, mixed media and digital table alternative; eight lanes.")

def verify_r38():
    from fractions import Fraction
    import hashlib
    p=json.loads((DATA / "LM-ATHAN-R38.json").read_text(encoding="utf-8"))
    assert len(p["source_records"])==2 and len(p["anchors"])==9 and len(p["cross_repo"])==6
    local={}
    for r in p["source_records"]:
        raw=(ROOT/r["original"]).read_bytes()
        assert raw.startswith(b"%PDF") and len(raw)==r["bytes"] and hashlib.sha256(raw).hexdigest()==r["sha256"]
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==r["original_blob"]
        rec=(ROOT/r["record"]).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(rec)).encode()+b"\0"+rec).hexdigest()==r["record_blob"]
        local[r["id"]]={x["page"]:x["text"] for x in jsonl(ROOT/r["record"])}
        assert len(local[r["id"]])==r["pages"]
    for r in p["anchors"]: assert all(x in local[r["source"]][r["page"]] for x in r["terms"])
    q=lambda x: Fraction(*x) if isinstance(x,list) else Fraction(x)
    for r in p["fixture_cases"]:
        a,b,c,d,g,n=map(q,r["inputs"]); e=b+c+d; P=abs(a*e); f=-g*e
        X=abs(a*f/e) if e else None
        v=n/(P*X) if P and X else None
        assert e==q(r["e"]) and P==q(r["P"]) and f==q(r["f"])
        assert X==(None if r["X"] is None else q(r["X"])) and v==(None if r["reciprocal"] is None else q(r["reciprocal"]))
        assert bool(all((a,b,c,d,e,f)) and g>=1)==r["valid_source_domain"]
        if e: assert X==abs(a*g)
    assert p["source_domain"]["a_through_f_nonzero"] and p["source_domain"]["g_min"]==1
    assert all(p[k] is None for k in ("actual_empirical_coefficients","actual_person_score","actual_karmic_reflection","actual_kc_effect"))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R38: 2 original binary hashes, 25 page extracts, 9 source anchors, 5 domain-safe algebra fixtures; no empirical or personal score; eight lanes.")

def verify_common_corpus_29():
    p=json.loads((DATA / "LM-COMMON-CORPUS-29-R01.json").read_text(encoding="utf-8"))
    manifest=json.loads((CORPUS/"manifest.json").read_text(encoding="utf-8"))
    src={r["record_id"]:r for r in manifest["records"]}
    assert len(src)==len(p["rows"])==p["inventory"]["originals"]==29
    assert manifest["extracted_record_count"]==p["inventory"]["extracted_records"]==5280
    assert {r["id"] for r in p["rows"]}==set(src)
    assert len({r["repo"] for r in p["projects"]})==11
    projects={r["repo"]:set(r["ids"]) for r in p["projects"]}
    assert all(x and x<=set(src) for x in projects.values())
    for r in p["rows"]:
        q=src[r["id"]]
        assert r["content_status"]==q["content_status"] and r["rights"]==q["rights"] and r["records_path"]==q.get("records_path")
        assert set(r["candidate_projects"])=={k for k,v in projects.items() if r["id"] in v}
        assert r["candidate_projects"] or r["hold"]
    assert sum(r["content_status"]=="image_only" for r in p["rows"])==6
    assert sum(r["content_status"]=="empty_or_no_extractable_text" for r in p["rows"])==1
    assert sum(r["content_status"]=="extracted_needs_encoding_repair" for r in p["rows"])==1
    assert {r["id"] for r in p["rows"] if r["drive_digest_comparison"]=="DRIVE_DIGEST_UNAVAILABLE_NOT_COMPARED"}==set(p["inventory"]["unavailable_digest_ids"])
    assert sum(r["drive_digest_comparison"]=="ROOT_REPORTED_2026_12_29_MATCH" for r in p["rows"])==25
    print("Common corpus: all 29 source rows and 11 project routes, rights and unknown digest/quality retained; no duplicate originals.")

def verify_plan_r39():
    import hashlib
    p=json.loads((DATA / "LM-PLAN-R39.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==2 and len(p["anchors"])==9
    local={}
    for r in p["sources"]:
        raw=(ROOT/r["path"]).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==r["blob"]
        local[r["id"]]={x["page"]:x["text"] for x in jsonl(ROOT/r["path"])}
    for r in p["anchors"]: assert all(x in local[r["source"]][r["page"]] for x in r["terms"])
    a=p["plan"]; m=p["model"]
    assert len(a["gates"])==4 and len(a["c28_fields"])==len(a["values"])==8 and all(x is None for x in a["values"])
    assert a["peace_prior"] and not a["plan_schedule_guaranteed"]
    assert m["bales_per_rai_max"]*(m["hay_price"]-m["hay_listed_cost"])==m["hay_partial_margin"]==3900
    assert m["rai_assumption"]*m["fresh_gross_per_rai"]==m["fresh_gross_250rai"]==1000000
    assert m["rai_assumption"]*m["hay_partial_margin"]==m["hay_partial_margin_250rai"]==975000
    assert m["fresh_gross_250rai"]-m["hay_partial_margin_250rai"]==m["gross_minus_partial_margin_250rai"]==25000
    assert m["fresh_gross_per_rai"]-m["hay_partial_margin"]==m["break_even_fresh_cost_per_rai"]==100
    assert all(m["break_even_fresh_cost_per_rai"]-x["other_cost"]==x["water_headroom"] for x in m["scenarios"])
    assert all(x is None for x in (a["actual_paid_trials"],a["actual_approver"],a["actual_cash"],a["actual_land"],a["actual_readiness"],m["actual_profit"],m["actual_water_cost"],m["actual_current_price"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("Plan R39: 2 original-source records, 9 page checks, 8 readiness nulls, actual cost counterexample; eight lanes.")

def verify_r40():
    p=json.loads((DATA / "LM-HIST-REL-R40.json").read_text(encoding="utf-8"))
    assert len({r["id"] for r in p["sources"]})==4 and len({r["id"] for r in p["rows"]})==8
    assert {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]
    assert len(m["cases"])==7 and all(sum(r[2])==r[3] for r in m["cases"])
    assert m["cases"][2][3]-m["cases"][3][3]==m["pf269_270_count_difference"]==2
    assert m["pf268_269_distinct_patronymic"] and m["pf269_270_same_cohort"] is None
    a=m["pf272"]; assert sum(a["later_withdrawals"])==a["later_total"]==839
    assert a["later_total"]-a["year19_amount"]==a["conditional_opening_if_same_cohort_no_other_inflow"]==712
    assert a["editor_summary_stage"]!=a["body_stage"] and all(x is None for x in (a["actual_opening"],a["actual_common_scope"],m["actual_tax_assessment_base"],m["actual_tax_rate"],m["actual_collection"],m["actual_religious_transfer"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R40: seven local tax sums, added withdrawal and conditional opening, role/identity uncertainty; eight lanes.")

def verify_visual_r41():
    import hashlib
    p=json.loads((DATA / "LM-VISUAL-R41.json").read_text(encoding="utf-8"))
    manifest=json.loads((ROOT/"datasets/drive-import/manifest.json").read_text(encoding="utf-8"))
    by={r["record_id"]:r for r in manifest["records"]}
    assert len(p["rows"])==6 and sum(r["observed"] for r in p["rows"])==5
    for r in p["rows"]:
        assert r["sha256"]==by[r["id"]]["sha256"] and r["path"]=="datasets/drive-import/"+by[r["id"]]["original_path"]
        assert all(r[k] is None for k in ("unclear_amounts","person_identity","causal_coefficient")) and not r["full_transcription"]
        if r["observed"]:
            raw=(ROOT/r["path"]).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==r["sha256"]
            assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==r["blob"]
        else: assert r["id"]=="LM-012" and r["blob"] is None and r["review"]=="PRIVACY_HOLD_NOT_ACCESSED"
    x=p["corroboration"]; raw=(ROOT/x["path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==x["blob"]
    page=next(r["text"] for r in jsonl(ROOT/x["path"]) if r["page"]==x["page"])
    assert len(x["terms"])==6 and all(t in page for t in x["terms"])
    assert not x["independent_evidence"] and all(v is None for k,v in x.items() if k.startswith("actual_"))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("Visual R41: five original binary hashes checked; six source anchors; portrait metadata only; eight lanes.")

def verify_r42():
    p=json.loads((DATA / "LM-HIST-REL-R42.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==1 and len(p["rows"])==8
    assert all(r["source"]=="PT1023" and r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["row7"]; b=m["rows24_27"]
    assert a["gross"]==11*12+6+1==139
    assert a["gross"]-a["restored_surcharge"]==a["intermediate"]==135
    assert a["restored_cleaning"]+a["sieve"]==a["second_charge"]==3
    assert a["intermediate"]-a["second_charge"]==a["net"]==132
    assert sum(b["components"])==b["total"]==b["stated_total"]==35*12+4
    assert b["row27_base"]+b["row27_surcharge"]==b["row27_total"]==144
    assert b["row24_nine_uncertain"] and sum(b["components"][1:])+b["alternative_row24_if_eight"]==b["alternative_total"]
    assert b["stated_total"]-b["alternative_total"]==b["alternative_gap"]==12
    assert all(v is None for k,v in m.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R42: exact twelfth-unit reconstruction, four-row subtotal, restoration uncertainty and eight lanes.")

def verify_r45():
    p=json.loads((DATA / "LM-HIST-REL-R45.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==1 and len(p["rows"])==8
    assert all(r["source"]=="PHAMB56" and r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["col5"]; b=m["col6_public"]; c=m["col6_canal"]; d=m["combined"]
    assert len(a["nom_components"])==len(a["ker_twelfths"])==17
    assert sum(a["nom_components"])==a["nom_sum"]==38
    assert sum(a["ker_twelfths"])==a["ker_twelfths_sum"]==2234
    assert divmod(288*a["nom_sum"]+a["ker_twelfths_sum"],288)==(a["normalized_nom"],a["normalized_ker_twelfths"])==(45,218)
    for x in (b,c):
        assert sum(x["nom_components"])==x["nom_sum"] and sum(x["ker_components"])==x["ker_sum"]
        assert divmod(24*x["nom_sum"]+x["ker_sum"],24)==(x["normalized_nom"],x["normalized_ker"])
    assert (b["normalized_nom"],b["normalized_ker"],c["normalized_nom"],c["normalized_ker"])==(32,8,3,8)
    assert b["normalized_nom"]+c["normalized_nom"]==d["nom"]==35 and b["normalized_ker"]+c["normalized_ker"]==d["ker"]==16
    assert d["nom"]+d["service_nom"]==d["with_service_nom"]==47 and d["ker"]==d["with_service_ker"]
    assert (d["collected_nom"],d["collected_ker_twelfths"])==(a["normalized_nom"],a["normalized_ker_twelfths"])
    assert divmod(288*d["with_service_nom"]+12*d["with_service_ker"]-288*d["collected_nom"]-d["collected_ker_twelfths"],288)==(d["remainder_nom"],d["remainder_ker_twelfths"])==(1,262)
    assert d["remainder_nom"]+d["extra_lines28_29_nom"]==d["conditional_if_added_remainder_nom"]==3
    assert all(v is None for k,v in m.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R45: exact normalization of guild/public/canal groups, recorded collection and balance, separate scope and eight lanes.")

def verify_r46():
    p=json.loads((DATA / "LM-HIST-REL-R46.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==3 and len(p["rows"])==8 and {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["cair"]; b=m["lond"]; c=m["petra"]
    assert a["count"]*a["deduction_each"]==a["deduction_total"]==10 and 24*a["count"]-a["deduction_total"]==a["nominal_if_24_keratia"]==38
    assert (a["promised_interest"],a["months"])==(0,2)
    assert sum(b["deduction_quarters"])==b["deduction_total_quarters"]==7 and 24*4*b["count"]-7==b["nominal_quarters_if_24"]==89
    assert b["recto_verso_same_amount"] and c["displayed_possible_numerals"]==[124,202]
    assert all(x is None for x in (a["actual_repayment"],a["actual_default"],a["actual_mortgage_enforcement"],b["actual_payment"],b["verso_numeral_16_meaning"],c["actual_sum"],c["same_scope"],c["actual_tax_payment"],c["st_mary_identity"],m["actual_cross_measure_equivalence"],m["actual_institution_burden"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R46: private loan vs public payment order and church fragment; conditional deductions, no pooled transfers, eight lanes.")

def verify_r47():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R47.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==4 and len(p["rows"])==8 and {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["row85"]; d=a["denominator"]
    assert len(m["physical_pairs"])==2 and m["physical_pairs"][0][2]!=m["physical_pairs"][1][2]
    assert (Fraction(300)+Fraction(1,4))*d==a["r8_scaled"]
    assert (Fraction(300)+Fraction(1,2)+Fraction(1,3))*d==a["r28_scaled"]
    assert a["r28_scaled"]-a["r8_scaled"]==a["conditional_difference_28_8"]==175
    assert sum(a["r17_parts"])==a["r17_scaled"]==(Fraction(3)+Fraction(1,2)+Fraction(1,15)+Fraction(1,75))*d
    assert a["r34_possible_scaled"]+a["r35_possible_scaled"]==a["conditional_sum34_35"]==5950
    assert a["sum_in_document"] is a["same_scope"] is None
    assert all(v is None for k,v in m.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R47: two physical roll pairs, conditional fractional readings, no inferred links or settlement, eight lanes.")

def verify_r48():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R48.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==1 and len(p["rows"])==8
    assert all(r["source"]=="PETRA37" and r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; d=m["denominator"]
    assert sum(m["annual_area_parts_twentyfourths"])==m["annual_area_numerator"]==37
    assert m["annual_area_numerator"]*m["years_mentioned"]==m["conditional_area_years_numerator"]==925
    assert d==24 and Fraction(1)-Fraction(*m["receipt_plot_fraction"])-Fraction(*m["other_tax_fraction"])==Fraction(*m["conditional_same_denominator_remainder"])==Fraction(1,6)
    assert all(v is None for k,v in m.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R48: distinct receipt shares, conditional annual measure and area-time, actual amount/denominator null, eight lanes.")

def verify_r49():
    from datetime import date,timedelta
    p=json.loads((DATA / "LM-HIST-REL-R49.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==3 and len(p["rows"])==8 and {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["request"]; b=m["receipts"]; c=m["vineyard"]
    base=date.fromisoformat(a["roman_anchor"])
    assert (base-timedelta(days=a["days_before"]-1)).isoformat()==a["inclusive_fixture"] and (base-timedelta(days=a["days_before"])).isoformat()==a["exclusive_fixture"]
    assert a["metadata_date"] not in (a["inclusive_fixture"],a["exclusive_fixture"])
    assert b["minimum_sheets"]==b["editor_document_labels"]==5 and list(b["explicit_indiction_by_doc"].values())==[2,3,None,2,1]
    assert sum(b["doc4_possible_numeric"])==4.5 and c["apparent_years"]==8 and c["second_sixth_indictions"]==[2,6]
    assert all(x is None for x in (a["actual_calendar_reconciliation"],a["actual_transfer_approved"],b["actual_unit"],b["actual_total"],b["actual_unique_events"],c["actual_year_span"],c["actual_amount"],m["actual_common_tax_liability"],m["actual_church_allocation"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R49: request/receipt/fragment scope; actual calendrical mismatch fixture and distinct indiction labels, eight lanes.")

def verify_cross_r50():
    import hashlib
    from fractions import Fraction
    p=json.loads((DATA / "LM-CROSS-EVIDENCE-R50.json").read_text(encoding="utf-8")); s=p["source"]
    raw=(ROOT/s["path"]).read_bytes(); assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==s["blob"]
    row=next(r for r in jsonl(ROOT/s["path"]) if r["page"]==s["page"])
    assert all(x in row["text"] for x in s["terms"])
    assert len({r["id"] for r in p["links"]})==10
    def classify(c):
        if c["kind"]=="synthetic": return "SYNTHETIC_ONLY"
        if c["kind"]=="request": return "REQUEST_NOT_APPROVAL"
        if c["kind"]=="unknown": return "AMBIGUOUS_DOCUMENT"
        if not c["amount"]: return "RECEIPT_ASSERTION_AMOUNT_UNKNOWN"
        if not c["scope"]: return "HOLD_SCOPE_OR_AMOUNT"
        if not c["independent"]: return "RECORDED_COLLECTION_NOT_INDEPENDENT"
        return "INDEPENDENT_EVIDENCE_CANDIDATE_ONLY"
    assert len(p["stage_cases"])==7 and all(classify(r)==r["expected"] and r["actual_settlement"] is None for r in p["stage_cases"])
    m=p["model"]; a,b,c=m["proxy_cases"]
    for r in (a,b,c):
        assert Fraction(r["D"],r["H"])==r["average"]
        assert (Fraction(r["H"]*r["D"]*r["S_den"],r["S_num"]) if r["S_num"] else None)==r["E"]
    assert a["E"]==b["E"] and a["average"]!=b["average"] and c["E"] is None
    assert all(v is None for k,v in m.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("Cross R50: exact LM017 p3 terms, seven stage fixtures, equal proxy/different average and zero-hold, ten links, eight lanes.")

def verify_r51():
    from fractions import Fraction
    p=json.loads((DATA / "LM-HIST-REL-R51.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==3 and len(p["rows"])==8 and {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["p70"]; b=m["p71"]; c=m["p72"]
    assert sum(Fraction(*x) for x in a["possible_fractions"])==Fraction(*a["conditional_naive_sum"])==Fraction(3,2)
    assert b["visible_thirty_terms"]*30==b["conditional_if_distinct_nominal_total"]==60 and b["conditional_if_same_amount"]==30
    assert c["document_sections"]==["A","B","C"] and c["blank_separation_cm_approx"]==20
    assert all(x is None for x in (a["same_denominator"],a["actual_unique_share"],a["actual_tax_amount"],b["actual_amount"],b["actual_monthly_amount"],b["actual_settlement"],c["actual_relation_to_71"],c["actual_legal_status"],c["actual_church_approval"],m["actual_common_transaction"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R51: repeated share and capital alternatives, separate manuscript sides, actual outcome unknown, eight lanes.")

def verify_r52():
    p=json.loads((DATA / "LM-HIST-REL-R52.json").read_text(encoding="utf-8"))
    assert len(p["sources"])==2 and len(p["rows"])==8 and {r["source"] for r in p["rows"]}=={r["id"] for r in p["sources"]}
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    m=p["model"]; a=m["oxy"]; b=m["ber"]
    assert a["repeated_terms"]==[a["receipt_amount"]]*3 and sum(a["repeated_terms"])==a["naive_duplicate_total"]==18 and a["receipt_amount"]==6
    assert b["conditional_grain_vector"]==[b["possible_wheat_artabas"],b["barley_artabas"]]==[20,4]
    assert sum(b["conditional_grain_vector"])==b["conditional_artabas_sum_if_same_unit_scope"]==24 and b["chaff_load_halves"]==3
    assert all(x is None for x in (a["actual_tax_rate"],a["actual_measure_capacity"],a["actual_total_harvest"],b["actual_wheat_confirmation"],b["actual_chaff_conversion"],b["actual_balance"],b["actual_common_capacity"],m["actual_cross_document_transfer"],m["actual_religious_allocation"],m["actual_independent_delivery"]))
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R52: grain receipt repeat and commodity/measure vectors, uncertain source and roles, eight lanes.")


def verify_r53():
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R53.json").read_text(encoding="utf-8"))
    a=p["model"]["mich"]; b=p["model"]["sb"]
    assert 76+F(1,2)+F(1,3)+F(1,24)==F(*a["current"])
    assert 76+F(1,2)+F(1,3)+F(1,12)==F(*a["prior"])
    assert F(*a["prior"])-F(*a["current"])==F(*a["revision_difference"])
    assert F(*a["current"])+sum(F(*x) for x in a["other"])==F(*a["conditional_total"])
    assert F(*a["prior"])+sum(F(*x) for x in a["other"])==F(*a["alternative_total"])
    assert b["stated_return_artabas"]-b["principal_artabas"]==b["conditional_nominal_increment"]==0
    assert all(v is None for x in (a,b,p["model"]) for k,v in x.items() if k.startswith("actual_"))
    assert len(p["rows"])==6 and all(x["actual_independent_settlement"] is None for x in p["rows"])
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R53: edition revision 1/24, separately scoped rent, loan promise not repayment.")


def verify_r54():
    p=json.loads((DATA / "LM-HIST-REL-R54.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan"]; b=m["ber"]
    assert len(p["sources"])==4 and len(p["rows"])==5 and len({r["stage"] for r in p["rows"]})==5
    assert sum(a["duplicate_total_terms"])==a["naive_double"]==262 and a["stated_principal"]==a["promised_return_scope"]==131
    assert sum(b["receipt_terms"])==b["naive_double"]==12 and b["unique_document_amount"]==6
    assert m["full"]["document_scope"]!=m["partial"]["document_scope"] and m["full"]["amount"] is m["partial"]["amount"] is m["partial"]["denominator"] is None
    assert all(v is None for x in (a,b,m["full"],m["partial"],m) for k,v in x.items() if k.startswith("actual_"))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"])
    assert len({r["id"] for r in p["lane_status"]})==8
    print("R54: five distinct documentary stages, duplicate amount checks, full/share scope and actual outcomes held.")


def verify_r55():
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R55.json").read_text(encoding="utf-8")); m=p["model"]; a=m["dion"]; b=m["amh"]; c=m["dry"]
    assert a["visible_base_approx"]+a["editorial_restored_addition"]==a["principal"]==54
    assert a["principal"]+a["stated_interest"]==a["stated_total"]==81 and F(a["stated_interest"],a["principal"])==F(*a["stated_interest_fraction"])
    assert a["visible_base_approx"]+a["stated_interest"]==a["literal_without_restoration"]==77 and 77!=81
    assert a["stated_total"]*a["conditional_default_unit_price"]==a["conditional_full_nominal_default_price"]==243000
    assert b["ordinary_interest"]==0 and b["term_days"]==30 and [F(a)*F(*b["conditional_default_multiplier"]) for a in b["principal_native_vector"]]==[F(*r) for r in b["conditional_default_native_vector"]]
    assert c["part_restored"] and c["stated_native_vector"]==[1,5030]
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and all(x["actual_independent_settlement"] is None for x in p["rows"])
    assert len(p["sources"])==3 and len(p["rows"])==5 and len({r["id"] for r in p["lane_status"]})==8
    print("R55: Ptolemaic loan source-restoration arithmetic and conditional default units, no actual outcomes.")


def verify_r56():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError, URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R56.json").read_text(encoding="utf-8")); m=p["model"]; a=m["harr"]; b=m["diog"]; c=m["oxy"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"])
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items())
    assert F(a["principal"]*a["stated_rate_drachma_per_mina_month"],a["hypothesized_drachmas_per_mina"])==F(*a["conditional_monthly_interest"])
    assert F(b["principal"]*b["term_months"]*b["stated_rate_drachma_per_mina_month"],b["hypothesized_drachmas_per_mina"])==b["conditional_simple_interest"]==6
    assert b["principal"]+b["conditional_simple_interest"]==b["conditional_due"]==106 and b["principal"]*F(*b["conditional_default_principal_multiplier"])==b["conditional_default_principal"]==150
    assert c["principal"]==125 and c["interest_amount"] is None and c["receipt_claim"]
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R56: three exact TEI hashes, bank variant, repeated amount and conditional rate/default, actual settlement held.")


def verify_r57():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R57.json").read_text(encoding="utf-8")); m=p["model"]; a=m["amh47"]; b=m["dion"]; c=m["amh50"]; d=m["dry"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
    assert sum(a["recto_verso_quantity"])==a["false_double"]==24 and a["earlier_day"]-a["current_day"]==a["day_of_month_difference"]==29
    assert a["wheat_artabas"]*F(*a["default_price_multiplier"])*a["conditional_example_price_per_artaba"]==a["conditional_example_full_price"]==180
    assert b["principal"]+b["interest"]==b["total"]==81 and sum(b["repeated_same_artifact_total"])==b["false_double"]==162 and b["unit_expansions_low_certainty"]
    assert c["native_principal"]==c["repeat_same_artifact"] and d["recto_restored"] and d["surety_low_certainty"] and a["market_unit_price"] is None
    assert all(v is None for x in (a,b,c,d,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8
    print("R57: four exact TEI hashes, due date 1/30, market branch, same-artifact and certainty distinctions.")


def verify_r58():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R58.json").read_text(encoding="utf-8")); m=p["model"]; a=m["bgu1156"]; b=m["bgu1053"]; c=m["alex"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    for x in (a,b): assert x["current_principal"]//x["daily"]==x["required_payment_count"]==x["months"]*x["conditional_days_per_month"]
    assert sum(b["prior_contracts"])==b["claimed_prior_total"]==240 and b["current_principal"]+b["claimed_prior_total"]==b["naive_pooling"]==540
    assert c["encoded_amounts"].count(124)==3 and c["encoded_amounts"].count(24)==1 and c["dominant_amount"]-c["discrepant_amount"]==c["conditional_difference"]==100
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and all(x["actual_independent_settlement"] is None for x in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R58: three TEI checks, installment schedule, prior cancellation scope and 124/24 discrepancy.")


def verify_r59():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R59.json").read_text(encoding="utf-8")); m=p["model"]; a=m["muench"]; b=m["bgu"]; c=m["lond"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert [a["base_drachmas"],a["extra_obols"]+a["receipt_obols"]]==a["conditional_native_vector"]==[8,6]
    assert F(b["claimed_poll_per_person"],b["claimed_years"])==b["conditional_equal_annual_poll"]==16 and b["petitioners"]*b["claimed_poll_per_person"]==b["conditional_poll_total"]==256
    assert b["conditional_poll_total"]+b["dike_amount"]==b["conditional_if_dike_collective"]==364 and b["petitioners"]*(b["claimed_poll_per_person"]+b["dike_amount"])==b["conditional_if_dike_per_person"]==688
    assert sum(c["base_drachmas"])==c["conditional_base_sum"]==28 and sum(F(*r) for r in c["explicit_obol_components"])==F(*c["conditional_partial_obols"])
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R59: three primary tax TEI hashes, admission vs petition, uncertain fee and dike scope.")


def verify_r60():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R60.json").read_text(encoding="utf-8")); m=p["model"]; a=m["lund"]; b=m["lond"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["base_restored"]+a["addition_drachmas"]==a["subtotal_drachmas"]==1683 and a["subtotal_drachmas"]+a["surcharge_drachmas"]==a["final_drachmas"]==1826
    assert a["final_drachmas"]-a["surcharge_drachmas"]-a["addition_drachmas"]==a["base_restored"]==1652 and F(*a["subtotal_obols"])+F(*a["surcharge_obols"])==a["final_obols"]==3 and a["final_obols_restored"]
    assert sum(b["nominal_heads"])==b["conditional_sum_if_compatible"]==6664 and F(*b["erased_obols_per_duplicate"])*b["erased_duplicate_count"]==9
    assert b["retained_chalkoi"]==2 and b["retained_obols"]==5
    assert all(v is None for x in (a,b,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R60: two exact ledger TEI hashes, restored starting amount, subtotal chain, erased surcharge and unknown collection.")


def verify_r61():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R61.json").read_text(encoding="utf-8")); m=p["model"]; a=m["parallel"]; b=m["bacch21"]; c=m["bgu194"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["tm_ids"]==[28119,28597] and a["roll"]==1 and a["sheet"]==68 and [2*x for x in a["matched_final_native"]]==a["conditional_false_duplicate"]==[3652,6]
    assert b["roster_adult"]+b["roster_minor"]==b["conditional_roster_total"]==16 and b["named_representatives"]==3 and b["representative_number_mentions"]==2
    assert sum(c["candidate_value_markers"])==c["conditional_total_if_compatible"]==2000
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R61: four exact TEI hashes, parallel witness not duplicate payment, labor petition and nomination scope.")


def verify_r62():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R62.json").read_text(encoding="utf-8")); m=p["model"]; a=m["representative_markers"]; b=m["historical_numbers"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
    assert a["bacch19_named"]+a["bacch22_stated"]+a["bacch21_stated"]==a["naive_add_reps"]==8 and a["roster_bacch21"]==16
    assert len({r["scope"] for r in m["claims"]})==4 and m["claims"][0]["requested_absence_of_all_labor"] is False and all(r["actual_decision"] is None for r in m["claims"])
    assert b["bacch19_age_markers"]==[40,35] and b["mich_prior_regnal_year"]==18
    assert all(v is None for x in (a,b,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R62: four exact TEI hashes, local work vs personal exemption, possible parallel dossier and separate age/year values.")


def verify_r63():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R63.json").read_text(encoding="utf-8")); m=p["model"]; a=m["tebt302"]; b=m["tebt311"]; c=m["tebt390"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["proposed_barley"],1)/F(*a["claimed_area"])==F(*a["conditional_rate_artaba_per_aroura"])==F(800,2001) and sum(a["repeated_barley_terms"])==a["naive_duplicate"]==400
    assert b["nominal_arouras"]*b["lease_extension_years"]==b["conditional_area_years"]==38 and sum(b["repeated_year_terms"])==57 and b["area_qualified"]
    assert c["recto_deleted"] and sum(c["amount_markers"])==c["naive_duplicate_amount"]==496 and F(*c["land_part"])/c["land_whole"]==F(*c["conditional_area_share"])==F(3,4)
    assert all(v is None for x in (a,b,c,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R63: three exact Tebtunis XML hashes, petition/lease/deleted loan, conditional ratios only.")


def verify_r64():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R64.json").read_text(encoding="utf-8")); m=p["model"]; a=m["mil274"]; b=m["mil56"]; c=m["mil221"]; d=m["kron46"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert set(a["odd_years"]).isdisjoint(a["even_years"]) and sorted(a["odd_years"]+a["even_years"])==list(range(1,a["term_years"]+1)) and F(a["nominal_area_restored"],2)==a["conditional_even_half_area"]==2
    assert b["stated_receipt"]+b["repeat_total"]==b["naive_double"]==120
    assert c["stated_area"]*F(*c["share"])==c["conditional_share_area"]==5 and F(c["claimed_receipt"],c["conditional_share_area"])==F(*c["conditional_rate"])
    assert d["advance"]+d["seed_price"]==d["combined_promised_return"]==96 and d["interest_stated"]==0 and d["leased_area"]*2==d["whole_area"]
    assert all(v is None for x in (a,b,c,d,m) for k,v in x.items() if k.startswith("actual_")) and len({r["id"] for r in p["lane_status"]})==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R64: four exact primary XMLs, lease crop-year scope, rent receipt shares and advance/seed distinction.")

def verify_r65():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R65.json").read_text(encoding="utf-8")); m=p["model"]; a=m["y"]; b=m["k"]; c=m["m"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
    assert a["odd"]+a["even"]==a["years"]==6 and a["odd"]*a["odd_barley_gross"]==a["odd_barley_total"]==90 and a["odd"]*(a["odd_barley_gross"]-a["odd_seed_included"])==a["odd_barley_excluding_seed"]==84
    assert a["even"]*a["even_vegetable_seed"]==a["even_vegetable_total"]==6 and a["years"]*a["annual_rooster"]==a["roosters_total"]==6
    assert b["odd"]*b["odd_wheat"]==b["odd_wheat_total"]==180 and b["years"]*b["annual_roosters"]==b["roosters_total"]==12 and F(*b["nominal_area"])>b["pasture"]
    assert c["stated_unclear_area"]*c["one_artaba_per_area"]==c["conditional_initial_deduction"]==5 and b["public_artabia_numeric_rate"] is None and c["remaining_share"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R65: three original lease XMLs, conditional seed deductions, different tax recipients.")

def verify_r66():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R66.json").read_text(encoding="utf-8")); m=p["model"]; a=m["mill"]; b=m["fuller"]; c=m["receipt"]; d=m["ledger"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
    assert a["offset_years"]==list(range(7,12)) and a["rent_start"]==12 and a["offerings_start"]==8 and a["matched_expense_actual"] is None
    assert b["installments"]*b["equal_share_conditional"]==b["gross"]==240 and c["on_account"]==c["reported_total_repeat"]==300 and c["balance"] is None
    assert sum(d["components"])==d["subtotal"]==308 and d["subtotal"]+d["surcharge_drachmas"]==d["subtotal_with_surcharge_drachmas"]==328
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R66: four temple trade primary XMLs, distinct time/receipt/account roles.")

def verify_r67():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R67.json").read_text(encoding="utf-8")); m=p["model"]; a=m["petition"]; b=m["bank"]; c=m["receipt"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
    assert sum(a["mentioned_principals"])==a["naive_sum"]==650 and set(a["mentioned_principals"])=={a["conditional_one_loan_principal"]}=={325}
    assert a["interest_rate"] is None and a["allowance_value"] is None and a["adjudication"] is None
    assert b["report_total"]-b["surviving_uncertain"]-b["surviving_explicit"]==b["unallocated_conditional_aggregate"]==900 and b["priest_due"] is None
    assert c["visible_installment"]==c["repeated_total"]==8 and c["complete_total"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R67: four source XMLs, possible duplicate debt petitions, aggregate report and damaged receipt.")

def verify_r68():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R68.json").read_text(encoding="utf-8")); m=p["model"]; a=m["receipt"]; b=m["bank"]; c=m["women"]; d=m["copper"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["base_subscription"]-a["base_main"]==a["base_difference"]==56 and a["claimed_paid_principal"]==a["repeat"]==178
    assert [a[k]-a["claimed_paid_principal"] for k in ("base_main","base_subscription")]==a["conditional_residuals"]==[122,178] and a["actual_remaining"] is None
    assert F(b["principal"]*b["drachmas_per_mina_month"],b["mina_drachmas_assumption"])==F(*b["conditional_month_interest"]) and b["months"] is None
    assert c["rate"] is None and c["maturity_month"] is None and d["initial_interest"]==0 and d["actual_late_event"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R68: four loans/receipt XMLs, base discrepancy and unknown contract rate preserved.")

def verify_r69():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R69.json").read_text(encoding="utf-8")); m=p["model"]; a=m["a"]; b=m["b"]; c=m["c"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["receipt"]==a["subscription"]==224 and b["original"]-b["final_remaining"]==b["conditional_earlier"]==300 and b["actual_earlier_payment"] is None
    assert c["base_candidates"]==[300,356] and c["actual_remaining"] is None and p["independent_edition"]["status"]=="OPEN_NOT_VERIFIED"
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R69: two new primary receipt contrasts, prior discrepancy retained, no independent edition claim.")

def verify_r70():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R70.json").read_text(encoding="utf-8")); m=p["model"]; a=m["a"]; b=m["m"]; c=m["o"]; d=m["r"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["solidi"]*F(*a["less_each"])==a["less_total"]==15 and a["actual_rate"] is None
    assert b["solidi"]*b["interest_carats_each_year"]==b["conditional_year_interest_carats"]==9 and b["actual_years"] is None
    assert sum(c["installments"])==c["solidi"]==3 and c["actual_enforcement"] is None
    assert d["stated_prior"]-d["acknowledged"]==d["remaining"]==4 and d["actual_independent_receipt"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R70: four late-antique gold primary XMLs, explicit standard and acknowledgment vs promise scopes.")

def verify_r71():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R71.json").read_text(encoding="utf-8")); m=p["model"]; a=m["bank"]; b=m["curator"]; c=m["monastery"]; d=m["pagarch"]; e=m["monks"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(*a["carat_delta"])==F(-61,2) and a["solidi"]==11 and a["second_amount"] is None
    assert b["carat_delta"]==-2 and c["carat_delta"]==-31 and d["carat_delta"]==6 and d["occurrences"]==3
    assert e["solidi"]==2 and e["occurrences"]==2 and e["payer_count"]==2 and e["individual_split"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R71: five tax/allowance receipt XMLs, signed gold adjustments and repeated text safeguards.")

def verify_r72():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R72.json").read_text(encoding="utf-8")); m=p["model"]; a=m["a"]; b=m["b"]; c=m["c"]; d=m["d"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["parts"])==a["total"]==114 and a["carats"]==18 and a["total_mentions"]==3 and a["unreadable_item"] is None
    assert b["levy_indiction"]==4 and b["document_indiction"]==3 and b["calendar_resolution"] is None and b["carats"]==-4
    assert c["solidi"]==36 and d["solidi"]==100 and a["levy_indiction"]!=c["levy_indiction"]!=d["levy_indiction"] and d["installment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R72: four Aphrodite public records, component/total distinction and unresolved indiction discrepancy.")

def verify_r73():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R73.json").read_text(encoding="utf-8")); m=p["model"]; a=m["a"]; b=m["b"]; c=m["c"]; d=m["d"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    for r in (a,b,c): assert sum(F(*v) for v in r["components"])==F(*r["total"])
    assert F(*a["total"])==F(383,48) and a["actual_barley"] is None and a["rejected_old_barley"]==5
    assert F(*b["total"])==F(85,12) and F(*c["total"])==2*F(*c["conditional_equal_half"])
    assert d["exchange_rate"] is None and d["complete_total"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R73: four grain/wage sources, 2024 textual correction, exact fractional sums and no inferred exchange rate.")

def verify_r74():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R74.json").read_text(encoding="utf-8")); m=p["model"]; a=m["account"]; b=m["rent"]; c=m["full"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(sum(a["modii"]),a["local_modii_per_arta"])==F(*a["converted"]) and a["due"]-F(*a["converted"])==F(*a["remainder"])
    assert F(*a["other_due"])-F(*a["other_subtotal"])-a["other_wheat_item"]==F(*a["conditional_remainder"]) and F(a["source_other_remainder"])-F(*a["conditional_remainder"])==F(1,6) and a["actual_other_balance"] is None
    assert b["stated"]==b["repeat"]==4 and b["crop_indiction"]!=b["receipt_indiction"] and c["numeric_amount"] is None and c["full_acknowledged"]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R74: local grain conversion, exact remainder and conditional discrepancy; full receipt with missing quantity.")

def verify_r75():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R75.json").read_text(encoding="utf-8")); m=p["model"]; a=m["g"]; b=m["b"]; c=m["m"]; d=m["n"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["loaded"]==a["repeat"]==25 and a["freight_amount"] is None and F(*b["loaded"])==F(15,2) and b["occurrences"]==3 and b["freight_amount"] is None
    assert c["loaded"] is None and c["endpoint_receipt"] is None and d["loaded"]==d["repeat"]==d["promised_delivery"]==618 and d["arrival_receipt"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R75: four shipping XMLs, loading versus promised endpoint receipts, no cargo arrival asserted.")

def verify_r76():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R76.json").read_text(encoding="utf-8")); m=p["model"]; a=m["a"]; b=m["b"]; c=m["c"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(F(*v) for v in a["components"])==F(*a["total"]) and sum(b["components"])==b["total"]==28 and a["sheet"]!=b["sheet"]
    assert F(*a["total"])-F(*a["components"][2])==F(*a["same_places_subset"]) and F(*a["same_places_subset"])-b["total"]==F(*b["conditional_difference"])
    assert c["total"]==20 and c["occurrences"]==3 and c["components"] is None and c["sheet"] is None and m["alexandria_matched_endpoint"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R76: receiving-side granary columns, exact fractions and distinct sheet scope.")

def verify_r77():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R77.json").read_text(encoding="utf-8")); m=p["model"]; a=m["haun"]; b=m["account"]; c=m["village"]; d=m["festival"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["wheat_stated_total"]==6 and sum(a["wheat_mentions"])==11 and a["actual_wheat_split"] is None
    assert b["active_church_carats"]==3 and F(*b["active_monastery_carats"])==F(103,4) and b["freight_classification"] is None
    for v in c["pairs"]: assert F(*v["gross"])-F(*v["part"])==F(*v["difference"])
    assert [sum(v[i] for v in d["visible"]) for i in range(2)]==d["conditional_visible"] and [x-y for x,y in zip(d["stated"],d["conditional_visible"])]==d["conditional_difference"] and d["unobserved_breakdown"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R77: four church-linked primary accounts, erased labels and signed-pair conditional arithmetic.")

def verify_r78():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R78.json").read_text(encoding="utf-8")); m=p["model"]; a=m["order"]; b=m["advance"]; c=m["receipts"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["quantity"]==a["subscription"]==2 and a["actual_delivered"] is None
    assert b["solidi"]==3 and F(*b["carat_delta"])==F(-21,2) and b["current_indiction"]==15 and b["crop_indiction"]==1 and b["actual_delivery"] is None
    assert c["boat_indictions"]==[5,4] and [F(*x) for x in c["boat_wheat"]]==[F(6),F(25,4)] and sum(c["meat_pounds"])==c["meat_total_conditional"]==17 and c["actual_alexandria_arrival"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R78: order versus advance and nine historical receipts, time/commodity scope.")

def verify_r79():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R79.json").read_text(encoding="utf-8")); m=p["model"]; a=m["tax"]; b=m["fraction"]; c=m["daris"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(F(*v) for v in a["components"])==a["total"]==11
    assert F(b["twelfths"],12)+F(b["twenty_fourths"],24)==F(*b["visible_subtotal"])==F(7,6) and F(*b["erased"])==F(1,64)
    assert c["greek_value"]-c["attribute"]==1 and c["actual_deduction"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R79: exact tax equation, local fraction scope and conflicting machine numeral retained.")
def verify_r80():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R80.json").read_text(encoding="utf-8")); m=p["model"]; a=m["village"]; b=m["assessment"]; c=m["verso"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    def nums(source, first, last):
        text=documents[source].split("<text>")[1]
        result=[]
        for line in re.split(r'<lb n="',text)[1:]:
            n=int(line.split('"')[0])
            if first<=n<=last:
                line=re.sub(r'<del[^>]*>.*?</del>',"",line,flags=re.S)
                result.extend(re.findall(r'<num value="([^"]+)"',line))
        return result
    assert nums("LOND1555",1,11)==a["lines"] and sum(map(F,a["lines"]))==F(*a["visible"])
    assert F(*a["written"])-F(*a["visible"])==a["residual"]==18
    assert sum(map(F,nums("LOND1556",1,13)))==F(b["thirds"],3)+F(2*b["two_thirds"],3)+b["whole"]==F(*b["visible"])
    assert sum(map(F,nums("LOND1563",1,13)))==F(c["twelfths"],12)+F(c["thirds"],3)==F(*c["visible"]) and sum(map(F,nums("LOND1563",27,27)))==F(*c["terminal"]) and c["same_account_scope"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R80: three bilingual accounts, source-digit fractions and distinct authorization/scope.")
def verify_r81():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R81.json").read_text(encoding="utf-8")); m=p["model"]; a=m["sixths"]; b=m["commodities"]; c=m["hold"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["n"],6)==F(*a["visible"]) and F(a["n"]-a["uncertain"],6)==F(*a["without_uncertain"])
    assert F(*b["oil"])/b["measure"]/(F(*b["vinegar"])/b["measure"])==b["ratio"]==4 and F(*b["declared"])==F(301,2) and b["receipt_received"] is None
    assert not c["transcribed"] and c["amount"] is None and "<lb " not in documents["LOND1574"].split("<text>")[1]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R81: partial amounts and dated witness clauses, untranscribed edition held.")
def verify_r82():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R82.json").read_text(encoding="utf-8")); m=p["model"]; a=m["declared"]; b=m["fragment"]; c=m["district"]; d=m["consent"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert [F(*x)-sum(F(*v) for v in y) for x,y in zip(a["amounts"],a["nearby"])]==a["conditional_residuals"]==[0,1,0,0]
    assert b["dates"]==[25,4] and b["stated"]==2 and b["installments"]==[None,None]
    assert c["coptic_restored"]==c["greek"]==120 and F(*d["stated"])==F(341,2) and F(*d["isolated"])==F(1,12) and d["actual_consent"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R82: bilingual declaration amounts and dates, unknown allocation and consent.")
def verify_r83():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R83.json").read_text(encoding="utf-8")); m=p["model"]; a=m["heid"]; b=m["gascou"]; c=m["leid"]; d=m["demand"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(*a["amount"])==F(1,2) and a["repeated_word"]
    assert F(*b["first"])==F(1,2)+F(1,3) and F(*b["first"])+F(*b["second"])==F(*b["conditional_total"])==F(23,24) and b["same_tax_scope"] is None
    assert F(*c["carat"])==F(45,2) and c["other_indiction"]==[15,2] and c["other_uncertain"]
    assert F(d["total"],d["installments"])==F(*d["equal_counterfactual"])==F(1,3) and d["actual_installment_values"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R83: duplicate word/numeral amounts, dated receipt roles and sealed demand boundary.")
def verify_r84():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R84.json").read_text(encoding="utf-8")); m=p["model"]; a=m["orders"]; b=m["group"]; c=m["heid"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["amounts"]==[None,None] and a["dates"]==[[14,11],[17,13]]
    assert [F(*v)/b["names"] for v in b["amounts"][0]]==[F(*v) for v in b["conditional_per_name"]] and b["actual_individual_allocation"] is None
    assert F(*b["amounts"][2][1])==F(35,2) and c["indiction"]==10 and c["actual_tax_category_fixed"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R84: monastic orders, group monetary vector, edition alternatives.")
def verify_r85():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R85.json").read_text(encoding="utf-8")); m=p["model"]; a=m["thirds"]; b=m["credited"]; c=m["quarter"]; d=m["half"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(*a["first"])==F(*a["second"])==F(1,3) and a["first_assessment"]!=a["first_receipt"] and a["second_both"]==13
    assert b["amount"]==1 and b["duplicate_credit_not_additive"]
    assert F(*c["amount"])==F(1,4) and c["extra_untyped"]==[390,359] and c["actual_scope"] is None
    assert F(*d["amount"])==F(1,2) and d["unit_confirmed"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R85: scope-preserving third, quarter and half receipt readings.")
def verify_r86():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R86.json").read_text(encoding="utf-8")); m=p["model"]; a=m["petition"]; b=m["hold"]; c=m["single"]; d=m["ledger"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["year_bases"]==[3,2] and F(*a["share"])==F(1,3) and a["claimed_crop_years"]==4 and a["actual_assessment"] is None
    assert b["amount"] is None and b["bank_endpoint"] is None and c["written"]==100
    for values,total in zip(d["vectors"],d["totals"]):
        assert sum(F(*v) for v in values[::2])==total[0] and sum(F(*v) for v in values[1::2])==F(total[1],total[2])
    assert F(d["totals"][1][1],d["totals"][1][2])-F(d["totals"][2][1],d["totals"][2][2])==F(1,2)
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R86: Ptolemaic petition/pledge and Roman tax-fee vector comparison.")
def verify_r87():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R87.json").read_text(encoding="utf-8")); m=p["model"]; a=m["craft"]; b=m["license"]; c=m["comparison"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert [x+y for x,y in zip(a["base"],a["surcharge"])]==a["vector"]==[4,3]
    assert b["vector"]==[16,16] and b["word_numeral_duplicate"] and b["group_count"] is None and b["individual_allocation"] is None
    assert [x-y for x,y in zip(b["vector"],a["vector"])]==c["conditional_face_vector_difference"]==[12,13] and c["same_tax_scope"] is None
    assert a["actual_payment"] is None and all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R87: dated priest craft tax and collective fishermen license distinct scope.")
def verify_r88():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R88.json").read_text(encoding="utf-8")); m=p["model"]; a=m["deposit"]; b=m["letter"]; c=m["property"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["silver"])==a["silver_total"]==2504 and a["silver_total"]+a["copper"]==a["nominal_stated"]==3504 and a["exchange_rate"] is None
    assert a["erased"]==[1789,1000] and b["borrowed_amount"] is None and b["actual_bank_deposit"] is None
    assert c["valuation"]==100 and c["tax"][0]==c["tax_interest"][0] and F(*c["tax_interest"][1:])-F(*c["tax"][1:])==F(*c["conditional_obol_difference"])==F(3,4) and c["actual_rate"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R88: dual metal nominal totals, bank letter and restored interest scope.")
def verify_r89():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R89.json").read_text(encoding="utf-8")); m=p["model"]; a=m["sale"]; b=m["loan"]; c=m["registration"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["stated_tax"],a["price"])==F(*a["nominal_ratio"])==F(1,20) and a["label"]==10 and a["true_rate"] is None
    assert b["principal"]==400 and b["interest"] is None and b["actual_repayment"] is None
    assert c["basis"]==300 and c["repeats"]==3 and c["actual_fee"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R89: sale nominal ratio, loan cancellation and repeated registration basis.")
def verify_r90():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R90.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan"]; b=m["joint"]; c=m["monthly"]; d=m["annual"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["new_principal"]+a["prior_stated"]==a["conditional_face_total"]==200 and a["actual_outstanding"] is None
    assert sum(b["use"])==b["principal"]==600 and [F(v,b["principal"]) for v in b["use"]]==[F(*v) for v in b["shares"]] and b["actual_repayment"] is None
    assert 6*8+4==c["visible"] and c["stated"]-c["visible"]==c["conditional_difference"]==176 and c["whole"]==[c["stated"]+2,2]
    assert d["initial_drachmas"]+d["later_n"]*d["later_unit"]==d["visible"]==44 and d["chalc"]==2 and d["scope_confirmed"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R90: source-specific loan allocation, local ledger scope and mixed units.")
def verify_r91():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R91.json").read_text(encoding="utf-8")); m=p["model"]; a=m["local"]; b=m["period"]; c=m["vectors"]; d=m["erasure"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["n"]*a["unit"]+a["extra"]==a["total"]==52 and a["chalkoi"]==2
    assert sum(b["face"])==b["total"]==40
    assert c["first_base"][0]+c["first_fee"][0]==c["first_total"][0] and F(*c["first_base"][1:])+F(*c["first_fee"][1:])==F(*c["first_total"][1:])
    assert c["other_total"][0]-c["other_base"][0]-c["other_fee"][0]==1 and F(*c["other_base"][1:])+F(*c["other_fee"][1:])-F(*c["other_total"][1:])==c["conditional_carry"]==6
    assert d["prior"]==8 and d["retained"]==4 and d["actual_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R91: ledger local vectors and explicit erasures/conditional denomination carry.")
def verify_r92():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R92.json").read_text(encoding="utf-8")); m=p["model"]; a=m["interim"]; b=m["bank"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["amounts"])==a["conditional_face_sum"]==124 and a["assessment_years"]==[22,23,22] and a["bank_final"]==[None,None,None] and a["same_tax_scope"] is None
    assert b["period_year"]==21 and b["assessment_year"]==20 and b["amount"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R92: three intermediate receipts and distinct final bank record with missing amount.")
def verify_r93():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R93.json").read_text(encoding="utf-8")); m=p["model"]; a=m["grain"]; b=m["dike"]; c=m["tax"]; d=m["hold"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["amounts"])==a["conditional_sum"]==21 and a["same_event"] is None
    assert b["amount"]==[5,2] and b["assessment_year"]==4 and b["receipt_year"]==5 and b["bank_restored"]
    assert [sum(v) for v in zip(*c["vectors"])]==c["total"]==[11,5,2] and F(*c["secondary_fee_options"][0])-F(*c["secondary_fee_options"][1])==F(1,2)
    assert d["count"]==5 and not d["all_transcribed"] and all("<lb " not in documents[x].split("<text>")[1] for x in documents if x.startswith("COLBANK"))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R93: grain vs tax vectors, restored bank phrase, five untranscribed sources held.")
def verify_r94():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R94.json").read_text(encoding="utf-8")); m=p["model"]; a=m["imperial"]; b=m["service"]; c=m["door"]; d=m["repeat"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    norm=lambda v:(sum(F(str(x[0]))*6+F(str(x[1])) for x in v))
    assert norm(a["vectors"])==norm([a["conditional_sum"]])==F(85,2) and a["full_discharge"] is None
    assert norm(b["vectors"])==norm([b["sum"]])==101 and b["individual_service_allocation"] is None
    assert c["amount"]==24 and c["fee_number"]==4 and c["fee_unit"] is None and c["naubion_amount"] is None
    assert d["printed"]==d["face"]==[14,2] and not d["distinct_second_payment"]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R94: imperial image levy, grouped services, missing fee unit and repeated face total.")
def verify_r95():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R95.json").read_text(encoding="utf-8")); m=p["model"]; a=m["untyped"]; b=m["installment"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["numbers"])==a["conditional_sum"]==230 and a["monetary_unit"] is None and a["full_discharge"] is None
    assert sum(b["amounts"])==b["conditional_sum"]==16 and b["rate"] is None and b["full_discharge"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R95: untyped installments vs four drachma installments, no implied assessment/rate.")
def verify_r96():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R96.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan"]; b=m["grain"]; c=m["missing"]; d=m["rent"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["mentions"]==[30,30,30] and a["face"]==30 and a["independent_settlement"] is None
    assert F(*b["base"])+F(*b["extra"])==F(*b["printed"])==F(89,24)
    assert c["year"]==12 and c["amount"] is None
    assert d["year_assessed"]==13 and d["year_receipt"]==14 and F(*d["amount"])==F(73,3)
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R96: loan discharge attestations, exact grain fraction, lacuna and dated rent.")
def verify_r97():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R97.json").read_text(encoding="utf-8")); m=p["model"]; a=m["lease"]; b=m["repeat"]; c=m["work"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert [sum(v) for v in zip(a["base"],a["extra"]) ]==a["total"]==[1,3625,5.5]
    assert F(*a["explicit_wheat"])==178+F(2,3)+F(1,24) and F(*a["explicit_barley"])==158+F(2,3)
    assert F(*a["land"])==11+F(1,2)+F(1,4)+F(1,16)+F(1,32)+F(1,64) and a["rent_per_land"] is None
    assert b["mentions"]==[2733,2733] and b["same_scope"] is None
    assert c["day_tokens"]==[8,12] and c["duration"] is None and c["payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R97: mixed annual rent vector, multi-property scope and nonmonetary work certificate.")
def verify_r98():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R98.json").read_text(encoding="utf-8")); m=p["model"]; a=m["cession"]; b=m["temple_bank"]; c=m["order"]; d=m["fragment"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["price_bronze"]==[2,3300] and a["penalty_bronze"]==[5,0] and a["royal_silver"]==100 and a["penalty_triggered"] is None
    assert a["term_choice"]==[4,5] and a["annual_price"] is None
    assert b["ten_items"]==10 and b["bronze_talents"]==8 and b["remainder"] is None and b["fee"]==134 and b["unit_price"] is None
    assert c["amount"] is None and c["settled"] is None and d["vector"]==[2,.5,1] and d["other_amount"] is None and d["role_connection"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R98: temple cession and contingent penalties, bank/receipt lacunae.")
def verify_r99():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R99.json").read_text(encoding="utf-8")); m=p["model"]; a=m["baths"]; b=m["nil_report"]; c=m["register"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["assessment_years"]==[17,8] and a["amounts"]==[None,None] and a["sacred_title_supplied"]==[False,True]
    assert b["amount"] is None and not b["universal_zero"]
    assert F(*c["local_factor"])*F(*c["local_basis"])==F(*c["local_printed"])==F(75,8)
    norm=lambda vectors:sum(F(str(x))*24+F(str(y)) for x,y in vectors)
    assert norm(c["listed_gold_vectors"])==norm([c["conditional_components"]])!=norm([c["header"]]) and c["scope_equivalence"] is None
    assert c["grain"]==6 and c["contingent_double"] and c["actually_penalized"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R99: fiscal labels and nil-report scope, exact local multiplication vs unresolved header.")
def verify_r100():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R100.json").read_text(encoding="utf-8")); m=p["model"]; a=m["grain"]; b=m["money"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(F(str(v)) for v in a["wheat"])==F(str(a["conditional_wheat"]))==F(23,2) and a["barley"]==1.75 and a["missing_barley_line9"] is None and a["allocation_verified"] is None
    norm=lambda v:F(str(v[0]))*6+F(str(v[1]))
    assert norm(b["nominal_vector"])*b["conditional_count"]==norm(b["conditional_total"])==585 and b["restored_line"]==7 and b["scope_equivalence"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R100: segregated grain species and six local nominal monetary rows; no aggregate inference.")
def verify_r101():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R101.json").read_text(encoding="utf-8")); m=p["model"]; a=m["four"]; b=m["three"]; c=m["single"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["amounts"]==[22.75,22.5,7.5,22.75] and a["assessment"]==[12]*4 and a["receipt_labels"]==[12,12,10,None] and a["alexandrian_explicit"]==[False,True,False,False] and a["combined_total"] is None and a["identity_link_b_d"] is None
    assert sum(b["amounts"])==b["conditional_sum"]==92 and b["standard"]==c["standard"]=="Alexandrian" and b["full_discharge"] is None and c["numeral_restored"]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R101: church estate rent receipts with local named standard and restored date contrast.")
def verify_r102():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R102.json").read_text(encoding="utf-8")); m=p["model"]; a=m["soldier"]; b=m["gymnasium"]; c=m["hereditary"]; d=m["private_lease"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(str(a["amount"]))+a["additional_line"]==F(str(a["conditional_sum"]))==F(15,2) and a["additional_same_scope"] is None
    assert [a["indiction"],b["indiction"],c["indiction"]]==[5,7,13] and all(x["forwarded_claim"] for x in (a,b,c))
    assert b["amount"]==23 and b["explicit_order_month"]!=b["receipt_month"] and c["amount"]==6
    assert sum(d["rooms"])==d["total_rooms"]==4 and d["annual_gold_rent"] is None and not d["church_as_landlord"] and d["contract_term"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R102: church receipt forwarding to civic/military/estate recipients, private lease distinguished.")
def verify_r103():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R103.json").read_text(encoding="utf-8")); m=p["model"]; a=m["orders"]; b=m["filing"]; c=m["petition"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["year"]==25 and a["day"]==24 and a["periods"]==["month","year"] and len(a["channels"])==2 and a["received_amount"] is None and a["report_transmitted"] is None
    assert b["filing_receipt_asserted"] and b["year"] is None and b["financial_discharge"] is None
    assert c["prior_year"]==26 and c["receipt_year"]==1 and c["oath_at_temple"] and c["amount"] is None and c["final_judgment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R103: reporting request vs filing acknowledgment vs wage petition and contingent referral.")
def verify_r104():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R104.json").read_text(encoding="utf-8")); m=p["model"]; a=m["receipt"]; b=m["account"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["base_entries"])==a["base_sum"]==40
    assert F(str(a["first_printed"][1]))+a["pig_obols"]+F(str(a["temple_obols"]))==6
    assert a["conditional_subset"]==[41,0,2] and a["full_total"] is None and a["day_variant"]==[25,29]
    assert sum(b["printed_talents"])==b["grand_talents"]==194 and b["component_remainders"]==[None,None] and b["grand_remainder"] is None and b["temple_exact_total"] is None
    assert sum(v[0] for v in b["selected_craft_vectors"])==3 and sum(6*v[1]+v[2] for v in b["selected_craft_vectors"])==6*b["conditional_craft"][1]+b["conditional_craft"][2]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R104: conditional tax subset and aggregate printed talent component, damaged remainders held.")
def verify_r105():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R105.json").read_text(encoding="utf-8")); m=p["model"]; a=m["grain"]; b=m["bank_copy"]; c=m["fragment_account"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["initial"])==a["total"]==85 and sum(a["castor"])==1.5
    assert sum(F(*x) for x in a["wheat_issues"])==F(*a["printed_issues"])==F(7,3)
    assert a["total"]-F(*a["printed_issues"])==F(*a["computed_remaining"]) and F(*a["computed_remaining"])-F(*a["printed_remaining"])==F(*a["difference"])==F(1,2)
    assert sum(a["bins"])==a["printed_bin_total"]==77 and 77+F(*a["one_named_store"])==F(*a["computed_bins_plus_one"]) and F(*a["computed_bins_plus_one"])-F(*a["printed_remaining"])==F(*a["bin_diff"])==F(5,12) and a["reconciliation"] is None
    assert sum(b["amounts"])==b["computed_total"]==200 and b["printed_total_supplied"] and b["independent_receipt"] is None
    assert sum(c["barley_money"])==c["printed_subtotal"]==8 and c["full_reconciliation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R105: exact grain arithmetic discrepancy, supplied bank total and fragment subtotal.")
def verify_r106():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R106.json").read_text(encoding="utf-8")); m=p["model"]; a=m["complaint"]; b=m["acknowledgement"]; c=m["rent"]; d=m["fragment"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["installments"])==a["received"]==55 and a["initial"]-a["received"]==a["claimed_balance"]==35 and a["actual_resolution"] is None
    assert b["initial"]-b["remainder"]==b["inferred_difference"]==152 and b["document_copies"]==2 and b["actual_repayment"] is None
    assert c["first"]+c["second"]==c["conditional_distinct_total"]==27 and c["second_harvest_years"]==[22,23] and c["per_year_second"] is None
    assert d["initial"]-d["first_received"]==d["computed_remaining"]==60 and d["computed_remaining"]-d["printed_remaining"]==d["missing_difference"]==9 and d["printed_remaining"]-d["other_payment"]==d["printed_final"]==42 and d["scope_reconciled"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R106: complaint arithmetic, duplicated acknowledgement, dated rent receipts and unresolved balance.")
def verify_r107():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R107.json").read_text(encoding="utf-8")); m=p["model"]; a=m["assessment"]; b=m["shipping"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["initial"][0]-a["explicit_assigned"][0]==a["printed_remainder"][0]==5 and a["initial"][1]-F(*a["explicit_assigned"][1])==F(1,2) and a["initial"][2]-a["explicit_assigned"][2]==0
    assert a["printed_remainder"][1:]==[None]*4 and a["whole_labels"]==2 and a["actual_payment"] is None
    assert b["sold"]+b["loss"]==b["subtotal"] and b["first_initial"]-b["subtotal"]==b["printed_remainder"]==1306 and F(b["printed_remainder"],b["rate"])==b["conversion"][0]+sum(F(*x) for x in b["conversion"][1:])
    assert sum(b["second_parts"])==b["second_subtotal"] and b["alternative_hypothesis"]-b["second_subtotal"]==b["second_printed_remaining"] and b["second_encoded_initial"]-b["second_subtotal"]!=b["second_printed_remaining"] and b["full_reconciliation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R107: assignments, explicit grain loss subtotal, conversion and unresolved alternative.")
def verify_r108():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R108.json").read_text(encoding="utf-8")); m=p["model"]; a=m["scribe"]; b=m["order"]; c=m["priest"]; d=m["bawit"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["items"])==4365 and sum(a["items"])-a["printed_total"]==100 and a["printed_remaining"]-(a["printed_total"]-a["agent_amount"])==10 and a["actual_balance"] is None
    assert sum(b["amounts"])==b["printed_subtotal"]==420 and sum(F(*x) for x in b["second"])==F(*b["second_subtotal"]) and b["printed_subtotal"]+F(*b["second_subtotal"])==F(*b["combined"]) and F(*b["second_order"])==558+F(1,2)+F(1,3) and b["repeat_total"] and b["actual_delivery"] is None
    assert c["other_unit"] is None and c["priest_amount"] is None and c["actual_total"] is None
    assert F(*d["first_money"])+F(*d["supplied_money"])==sum(F(*x) for x in d["later_remainder"])==F(5,6) and d["same_scope"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R108: discrepancy, matched administrative subtotal, clerical lacuna and fraction without event identity.")
def verify_r109():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R109.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan"]; b=m["fragment"]; c=m["surety"]; d=m["landowner"]; e=m["land"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["amount"]==a["restated_total"]==28 and a["promise_indiction"]-a["receipt_indiction"]==1 and a["actual_repayment"] is None
    assert b["words"]==b["numeric"]==118 and b["unit_supplied_low"] and b["digit_supplied"] and b["actual_event"] is None
    assert c["amount"]==c["restated_total"]==6 and c["receipt_verb_supplied"] and c["actual_independent_delivery"] is None
    assert d["words"]==[6,6] and d["numeric"]==6 and d["measure_descriptor"]==10 and not d["additive"] and d["scribe_for_other"] and d["actual_independent_delivery"] is None
    assert e["area_mentions"]==[13,1] and e["grain"]==3 and not e["association_confirmed"] and e["rate"] is None and e["total_area"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R109: restatement distinct from settlement, surety and lacunose property associations.")
def verify_r110():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R110.json").read_text(encoding="utf-8")); m=p["model"]; a=m["gate"]; b=m["installment"]; c=m["brewer"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["amount"]==a["restatement"]==12 and a["receipt_year"]-a["liability_year"]==1 and a["place_reading_low"] and len(a["role_alternatives"])==2 and a["full_discharge"] is None
    assert sum(b["amounts"])==b["conditional_total"]==40 and b["year_second"]-b["year_first"]==1 and b["remaining"] is None and b["allocation_tax_types"] is None
    assert c["amount"]==4 and c["amount_supplied"] and c["liability_month_supplied"] and c["explicit_tax_type"] is None and c["receipt_year"]==c["liability_year"] and c["actual_receipt_confirmed"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R110: occupational taxes, regnal-year scope, editorial alternatives and supplied category limits.")
def verify_r111():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R111.json").read_text(encoding="utf-8")); m=p["model"]; a=m["sale"]; b=m["ledger"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["tax"],a["price_bronze"])==F(*a["nominal_rate"])==F(1,10) and a["bank_value"]==a["price_bronze"] and a["docket_day"]-a["document_date_day"]==12 and a["whole_property_price"] is None and a["independent_bank_settlement"] is None
    assert sum(b["visible_bank_drachmas"])==7870 and sum(b["visible_obols"])==7 and len(b["mixed_years"])==2 and b["actual_bank_total"] is None
    assert b["subtotal_drachma_supplied"]+b["additional_drachma"]==b["conditional_drachma"]==4733 and str(b["conditional_drachma"]).startswith(b["final_visible_digits"]) and b["final_missing_characters"]==2 and b["full_reconciliation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R111: temple share transfer ratio and lacunose multi-channel fiscal totals.")
def verify_r112():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R112.json").read_text(encoding="utf-8")); m=p["model"]; a=m["rent"]; b=m["signed"]; c=m["house"]; d=m["granary"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["receipt_year"]-a["liability_year"]==1 and a["first"]+a["second_supplied"]==a["combined_if_distinct"]==40 and a["common_scope"] is None and a["actual_settlement"] is None
    assert b["receipt_year"]==a["receipt_year"] and b["signoff"] and b["amount"] is None and b["link_to_rent"] is None
    assert c["amount"]==c["restatement"]==12 and c["house_number_or_day"]==19 and c["actual_settlement"] is None
    assert d["receipt_year"]-d["liability_year"]==1 and d["amount"]==d["restatement"]==2 and d["priest_role"] and d["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R112: sacred rent lacunae, signoff without amount, restatement and granary scope.")
def verify_r113():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R113.json").read_text(encoding="utf-8")); m=p["model"]; a=m["official"]; b=m["grain"]; c=m["tax"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["active"])==a["printed_amount"]==a["active_total"]==33 and sum(a["active"])+F(*a["deleted"])==F(69,2) and a["full_account"] is None
    assert b["first_initial"]-F(*b["first_deduction"])==F(*b["first_arithmetic"]) and F(*b["first_arithmetic"])-F(*b["first_printed_remainder"])==b["difference"]==9
    assert F(*b["second_initial"])-F(*b["second_remainder"])==F(*b["second_implied"]) and F(*b["third_initial"])-F(*b["third_deduction"])==b["third_remainder"]==118 and b["scope_confirmed"] is None
    assert c["active_year"]-c["deleted_year"]==1 and c["active_amount"]==c["deleted_amount"]==100 and c["unit"] is None and c["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R113: corrected fiscal entries and uncertain grain reconciliation.")
def verify_r114():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R114.json").read_text(encoding="utf-8")); m=p["model"]; a=m["return"]; b=m["beer"]; c=m["monthly"]; d=m["isid"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["record_drachmas"])==a["printed_drachma"]==8 and sum(F(*x) for x in a["record_obols"])==a["printed_obols"]==3 and a["second_corrected_obol"]!=a["second_deleted_obol"] and a["unique_event_count"] is None
    assert sum(b["side_amounts"])==b["conditional_distinct_total"]==8 and b["same_date"] and b["other_hand"] and b["unique_event_count"] is None
    assert 10*c["tens"]+20*c["twenties"]==c["conditional_total"]==180 and c["receipt_year"]-c["liability_year"]==1 and c["actual_total"] is None
    assert sum(d["visible"])==d["conditional_sum"]==4640 and d["different_categories"] and d["full_reconciliation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R114: bank-return totals, duplicate-side risk and supplied cumulative amounts.")
def verify_r115():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R115.json").read_text(encoding="utf-8")); m=p["model"]; a=m["transport"]; b=m["diploma"]; c=m["sale"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["amount"]==a["total"]==5 and a["collector_role_supplied"] and a["actual_settlement"] is None
    assert [sum(b[k]) for k in ("year13","year14","year15")]==b["conditional_nominal_drachma"]==[32,32,32] and b["conditional_nominal_obol"]==[32,32,32] and b["year15"] and sum(b["year15"])-b["year15_other_levy"]==28 and b["full_reconciliation"] is None
    assert c["explicit_tenth"] and c["tax_drachmas"]*10==c["implied_base_drachmas"]==12000 and c["further_drachmas"]-c["tax_drachmas"]==c["conditional_difference"]==160 and c["conversion_confirmed"] is None and c["extra_scope"] is None and c["actual_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R115: transport restatement, conditional levy sums and land-tax scope.")
def verify_r116():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R116.json").read_text(encoding="utf-8")); m=p["model"]; a=m["petition"]; b=m["bath"]; c=m["money"]; d=m["grain"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["claimed_artabas"]==a["restated_claim"]==20 and a["verified_delivery"] is None and a["adjudication"] is None
    assert b["temple_treasury_role"] and b["amount"] is None
    assert c["first"]+c["second"]==c["conditional_total"]==24 and c["second_hand"] and c["account_reconciliation"] is None
    v=F(d["base"])+sum(map(F,d["fraction_parts"]))+sum(map(F,d["other_parts"])); w=F(d["base"])+sum(map(F,d["alternate_fraction_parts"]))+sum(map(F,d["other_parts"]))
    assert v==F(d["conditional_sum"]) and w==F(d["alternate_sum"]) and w-v==F(d["difference"]) and d["actual_reconciliation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R116 petition, temple-tax amount gap, handshift and grain apparatus.")
def verify_r117():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R117.json").read_text(encoding="utf-8")); m=p["model"]; a=m["rent"]; b=m["order"]; c=m["seed"]; d=m["store"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["wheat"])==F(16,3) and F(a["barley"])==F(5,2) and a["common_measure"] and a["commodity_total"] is None and a["price_conversion"] is None
    assert b["ordered"]==b["restated_total"]==b["second_hand_noted"]==2 and b["actual_transfer"] is None
    assert F(c["initial"])-F(c["first_deduction"])==F(c["intermediate"]) and F(c["intermediate"])-sum(map(F,c["second_deduction_parts"]))==c["final"]==11 and c["deduction_reconstructed"]
    assert sum(map(F,c["subtotal_entries"]))==F(c["stated_subtotal"])==F(106,3) and c["actual_reconciliation"] is None
    assert d["amount"]==d["restatement"]==12 and d["chi_rho"] and d["institution_identity"] is None and d["actual_transfer"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R117: grain type, order acknowledgment, supplied deductions, store issue.")
def verify_r119():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R119.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan"]; b=m["release"]; c=m["share"]; d=m["stub"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["acknowledged_principal"]==160 and a["promised_repayment_month"]=="Pauni" and a["notary_registration"] and a["actual_repayment"] is None and a["interest"] is None
    assert b["all_owed_textual"] and b["amount"] is None and b["ages"]==[45,35] and b["cannot_sum_ages"] and b["actual_payment"] is None
    assert c["assigned_share_acknowledged"] and c["total"] is None and c["share_fraction"] is None and c["actual_payment"] is None
    assert not d["transcription_available"] and d["amount"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R119: loan promise, all-obligation release, partial share and unavailable transcription.")
def verify_r120():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R120.json").read_text(encoding="utf-8")); m=p["model"]; a=m["deacon"]; b=m["soldier"]; c=m["taxjoint"]; d=m["taxsplit"]; e=m["wheatprice"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["nomismata"]*a["deduct_per_coin_keratia"]==a["deduct_total_keratia"]==10 and a["months"]==2 and a["interest_stated_zero"] and a["private_need_stated"] and a["actual_repayment"] is None and a["keratia_conversion"] is None
    assert b["denarii"]==100 and b["amount_unclear_characters"] and b["repayment_on_demand"] and b["actual_repayment"] is None
    assert [c["drachmas"],c["obols"],c["chalcous"]]==[9,4,3] and c["obol_expansion_low"] and c["split_unknown"] and c["conversion"] is None
    assert sum(d["per_person_drachmas"])==d["conditional_total_drachmas"]==4 and sum(d["per_person_obols"])==d["conditional_total_obols"]==4 and d["conversion"] is None
    assert e["amount"] is None and e["price_per_quantity"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R120: weight deduction, party role, on-demand loan and joint vs split tax.")
def verify_r121():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R121.json").read_text(encoding="utf-8")); m=p["model"]; a=m["council"]; b=m["inheritance"]; c=m["draft"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["additional_talents"]==12 and a["decision_or_proposal"] and all(a[k] is None for k in ("previous_amount","total","quantity_to_be_reported","transfer_confirmed"))
    assert b["will_regnal_year"]==27 and b["marriage_condition"] and b["kin_and_priest_office_distinct"] and all(b[k] is None for k in ("postmarriage_years","income_amount","actual_distribution"))
    assert c["priest_and_public_farmer_roles"] and not c["allegation_complete"] and all(c[k] is None for k in ("scope_exemption","financial_amount","outcome"))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R121: council additional appropriation, conditional inheritance and incomplete petition.")
def verify_r122():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R122.json").read_text(encoding="utf-8")); m=p["model"]; a=m["application"]; b=m["office_account"]; c=m["variant"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["total_offer"]-a["previous_offer"]==a["conditional_delta"]==1560
    assert [F(v)/F(a["share"]) for v in a["net_share"]]==list(map(F,a["implied_net_total"])) and a["approved"] is None and a["paid"] is None
    assert sum(b["components"])==b["stated_total_drachmas"]==447 and b["stated_total_obols"]==3 and b["full_price_reconciled"] is None
    assert c["alternate_reading"]-c["current_reading"]==c["difference"]==1000 and sum(c["later_two_mentions"])==c["stated_residual"]==3000 and c["same_event_identity"] is None and c["talent_conversion"] is None and c["actual_transfer"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R122: office purchase, typed revenue share and editorial alternative.")
def verify_r123():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R123.json").read_text(encoding="utf-8")); m=p["model"]; a=m["repair"]; b=m["survey"]; c=m["inventory"]; d=m["temple_list"]; e=m["rent"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["components_drachmas"])==a["visible_partial_drachmas"]==103 and a["stated_subtotal_drachmas"]==210 and a["full_reconciliation"] is None and a["unit_price"] is None
    assert sum(map(F,b["part_values"]))==F(b["survey_total"])==F(63,4) and F(b["survey_total"])-b["initial_record"]==F(b["difference"])==F(3,4) and b["actual_area_confirmed"] is None
    assert c["price"] is None and c["portfolio_total"] is None
    assert sum(d["adult_priest_counts"])==d["conditional_partial"]==15 and d["whole_population"] is None and d["minor_count"] is None
    assert e["installments"]==3 and e["amount"] is None and e["full_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R123: partial typed repair account, survey fraction and scope gaps.")
def verify_r124():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R124.json").read_text(encoding="utf-8")); m=p["model"]; a=m["letter"]; b=m["dike"]; c=m["shared"]; d=m["camel"]; e=m["margin"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["reported_receipt"]-sum(a["reported_allocations"])==a["conditional_remainder"]==88 and a["per_association_amount"] is None and a["actual_balance"] is None
    assert F(b["current_restated_obols"])-F(b["prior_restated_obols"])==F(b["difference"])==F(1,2) and b["actual_reconciliation"] is None
    assert c["per_party"]*c["parties"]==c["restored_total"]==8 and c["total_restored"] and c["exchange_rate"] is None
    assert d["base_drachmas"]+d["extra_drachmas"]==d["conditional_drachmas"]==21 and sum(map(F,d["obol_parts"]))==d["conditional_obols"]==3 and d["second_fee_editorial"] and d["actual_total"] is None
    assert sum(e["entries"])==e["conditional_partial"]==60 and F(e["margin_value"])==F(523,6) and e["margin_unit"] is None and e["whole_balance"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R124: letter allocation, receipt editorial variants, shared payment and marginal scope.")
def verify_r125():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R125.json").read_text(encoding="utf-8")); m=p["model"]; a=m["monastic_order"]; b=m["tax4"]; c=m["tax1"]; d=m["loan_stub"]; e=m["cross"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["wine_containers"]==3 and a["birds"]==2 and a["other_unit"] is None and a["homogeneous_quantity"] is None and a["money_value"] is None and a["actual_delivery"] is None
    assert F(b["keratia"])==F(b["restated"])==F(23,2) and b["other_context_damaged"] and b["actual_total"] is None
    assert c["keratia"]==c["restated"]==11 and c["restatement_supplied"] and c["actual_total"] is None
    assert not d["text_available"] and d["amount"] is None
    assert b["indiction"]!=c["indiction"] and e["shared_name"] and F(b["keratia"])-c["keratia"]==F(e["conditional_difference"])==F(1,2) and e["same_event"] is None and e["aggregate"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R125: monastic typed order and distinct tax event scope.")
def verify_r126():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R126.json").read_text(encoding="utf-8")); m=p["model"]; a=m["gold_tax"]; c=m["debt"]; d=m["expense"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    predicted=[sum(map(F,r["parts"]))*a["candidate_factor"] for r in a["pairs"]]
    observed=[r["talents"] for r in a["pairs"]]
    assert predicted==[100,25,25,F(35,2),210] and observed==[100,25,25,17,210] and observed[3]-predicted[3]==F(a["exception_difference"]) and a["conversion_proven"] is None
    assert c["principal_stated"]==48 and c["additional_number"]==56 and c["annual_rate"] is None and c["actual_repayment"] is None
    assert d["allocated_share_acknowledged"] and d["amount"] is None and d["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R126: local fraction-rate candidate and contrary row, debt scope.")
def verify_r127():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R127.json").read_text(encoding="utf-8")); m=p["model"]; a=m["tax"]; c=m["debt"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    import xml.etree.ElementTree as ET
    ns={"t":"http://www.tei-c.org/ns/1.0"}
    root=ET.fromstring(documents["tax"])
    # Values from individual line segments, not a global token count.
    for i,parts,res in zip(a["lines"],a["addends"],a["results"]):
        line=re.search(r'<lb n="'+str(i)+r'"[^>]*>[^\n]*',documents["tax"])[0]
        nums=list(map(int,re.findall(r'<num value="(\d+)"',line)))
        assert nums==[parts[0],parts[1],parts[2],res[0],res[1]]
        assert [parts[0]+parts[1],parts[2]]==res
    for i in a["repeated_amount_lines"]:
        line=re.search(r'<lb n="'+str(i)+r'"[^>]*>[^\n]*',documents["tax"])[0]
        assert re.findall(r'<num value="([^"]+)"',line)==["27","5","1/2"]
    assert a["independent_event_count"] is None and a["actual_payment"] is None
    assert sum(map(F,c["other_deduction_parts"]))==F(c["other_deduction"])==F(13,8)
    assert c["deduction"] is None and c["net_debt"] is None and c["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R127: scoped mixed-unit fiscal subtotals and incomplete debt deductions.")
def verify_r128():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R128.json").read_text(encoding="utf-8")); m=p["model"]; a=m["account"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    def values(source,line):
        txt=re.search(r'<lb n="'+str(line)+r'"[^>]*>[^\n]*',documents[source])[0]
        return re.findall(r'<num value="([^"]+)"',txt)
    for line,parts in zip(a["lines"],a["parts"]):
        assert values("account",line)==parts
    assert values("account",10)==[str(a["stated_total"])]
    total=sum(F(v) for parts in a["parts"] for v in parts)
    assert total==F(a["computed_total"])==F(623,6) and a["stated_total"]-total==F(a["stated_minus_computed"])==F(1,6)
    for k,line in [("included",4),("plain",3),("excluded",3)]:
        assert values(k,line)==m[k]["parts"]
        assert sum(map(F,m[k]["parts"]))==F(m[k]["total"])
    assert m["included"]["twentieth_included"] and m["included"]["freight_excluded"] and m["included"]["base"] is None
    assert m["plain"]["surcharge_status"] is None and m["excluded"]["hundredths_excluded"] and m["excluded"]["annual_allocation"] is None and a["explanation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R128: four grain source scopes and 1/6 account residual.")
def verify_r129():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R129.json").read_text(encoding="utf-8")); m=p["model"]; a=m["estate"]; b=m["installments"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    def line(source,i):
        return re.search(r'<lb n="'+str(i)+r'"[^>]*>[^\n]*',documents[source])[0]
    residuals=[]
    for r in a["rows"]:
        nums=list(map(int,re.findall(r'<num value="(\d+)"',line("estate",r["line"]))))
        nums=[x for x in nums if x not in r["ignore"]]
        expected=[r["qty"],r["rate"],r["drachmas"]]+([r["obols"]] if r["obols"] else [])
        assert nums==expected
        residuals.append(a["candidate_obols_per_drachma"]*r["drachmas"]+r["obols"]-r["qty"]*r["rate"])
    assert residuals==a["residuals"]==[0,-1,0,0,0,0]
    assert '<del rend="erasure">' in line("estate",26) and a["deleted_rate_excluded"]
    assert a["priest_role_documented"] and a["grain_verso_conversion"] is None and a["actual_payment"] is None
    for i in (3,6):
        assert re.findall(r'<num value="([^"]+)"',line("installments",i))==["5","6"]
    assert [int(re.findall(r'<num value="(\d+)"',line("installments",i))[0]) for i in (10,11,14)]==[28,18,36]
    assert sum(b["stated_amounts"])==b["subtotal"]==194 and sum(b["explicit_same_beneficiary"])==b["beneficiary_subtotal"]==148
    assert b["beneficiary_subtotal"]+b["other_beneficiary"]+b["remaining_payer_only"]==194 and b["damaged_tail_total"] is None and b["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R129: local estate multiplications and installment role scope.")
def verify_r130():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R130.json").read_text(encoding="utf-8")); m=p["model"]; a=m["landlord_tax"]; b=m["tenant_tax"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert F(a["amount"])/sum(map(F,a["area_parts"]))==F(a["nominal_ratio"])==F(124,3)
    assert sum(map(F,b["area_parts"]))==F(25,2) and b["amount"] is None
    assert a["tax_role"]=="landowner" and b["tax_role"]=="tenant" and b["tax_receipt_future"]
    assert a["actual_tax_payment"] is None and b["actual_tax_payment"] is None
    z=m["lease"]; r=m["monastic_receipt"]; c=m["partial"]
    assert z["scope"]=="obligation" and z["joint_guarantee"] and z["at_lessee_expense"] and z["vegetables_due"] and all(z[k] is None for k in ("term_exact","quantified_due","actual_delivery"))
    assert r["scope"]=="full_receipt_claim" and r["indiction"]==5 and all(r[k] is None for k in ("amount","actual_payment","same_event_as_lease"))
    assert c["scope"]=="partial_receipt" and c["amount_artabas"]==84 and c["residual_claim_retained"] and c["balance"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R130: obligation vs full/partial receipt and contrasting tax roles.")
def verify_r131():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R131.json").read_text(encoding="utf-8")); m=p["model"]; a=m["partial"]; b=m["copy"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["principal_talents"]-a["principal_paid"]==a["principal_remaining"]==4
    assert F(a["principal_paid"],a["principal_talents"])==F(a["paid_fraction"])==F(1,3)
    assert a["interest_paid_in_full_to_cutoff"] and a["interest_amount"] is None and a["actual_repayment"] is None
    assert b["principal_drachmas"]-b["remaining_reading"]==b["conditional_paid_difference"]==2933 and b["actual_paid_amount"] is None and b["registration_completed"] is None
    assert m["advance"]["principal"] is None and m["advance"]["actual_repayment"] is None and m["advance"]["repayment_due_day"]==30
    assert m["grain"]["principal_artabas"]==125 and m["grain"]["interest_amount"] is None and m["grain"]["total_paid"] is None
    assert m["cancel"]["monastic_witness"] and m["cancel"]["earlier_vouchers_invalidated_text"] and m["cancel"]["actual_invalidation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R131: distinguish loan acknowledgment, principal/interest and cancellation/copy.")
def verify_r132():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R132.json").read_text(encoding="utf-8")); m=p["model"]; a=m["bank"]; b=m["pledge"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["principal"]-a["earlier_receipt"]==a["remaining"]==168
    assert a["months"]*a["monthly"]==a["nominal_schedule"]==750
    assert a["nominal_schedule"]-a["principal"]==a["schedule_minus_principal"]==50 and a["interest_attributed"] is None and a["actual_settlement"] is None
    assert b["first_share"]+b["second_word_reading"]==b["word_sum"]==b["stated_total"]==5
    assert b["first_share"]+b["second_annotation"]==b["annotation_sum"]==6 and b["annotation_sum"]-b["stated_total"]==b["annotation_residual"]==1
    assert b["pledged_jewelry"] and b["additional_mention_talents"]==2400 and b["conversion"] is None and b["actual_repayment"] is None
    assert m["advance"]["amount"]==300 and m["advance"]["no_claim_statement"] and m["advance"]["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R132: principal identity, installment schedule difference and literal/annotation mismatch.")
def verify_r133():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R133.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan20"]; b=m["loan24"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["interest_free_text"] and b["interest_free_text"] and a["royal_cult_preamble"] and b["royal_cult_preamble"]
    assert a["grain_artabas"]*a["default_price_drachmas"]==a["all_quantity_scenario"]==60000
    assert F(b["default_base"])*(1+F(b["additional_fraction"]))==b["conditional_price"]==4500
    assert b["grain_artabas"]*b["conditional_price"]==b["all_quantity_scenario"]==108000
    assert a["actual_default"] is None and b["actual_default"] is None
    for k,n,v in [("receipt250",250,125),("receipt40",40,10),("receipt60",60,20)]:
        r=m[k]; assert r["grain_artabas"]==n and r["conditional_penalty_bronze_talents"]==v and r["actual_penalty"] is None and r["same_loan_as_contracts"] is None
    assert m["receipt40"]["royal_treasury_drachmas"]==100 and m["receipt60"]["royal_treasury_amount"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R133: grain contracts and receipt conditional clauses, no historical enforcement inference.")
def verify_r134():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R134.json").read_text(encoding="utf-8")); m=p["model"]; a=m["loan40"]; b=m["receipt60"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    for k in ("loan150","loan40","loan54"):
        r=m[k]; assert r["principal"]+r["interest"]==r["due"] and F(r["interest"],r["principal"])==F(r["ratio"])==F(1,2) and r["actual_payment"] is None
    assert a["due"]==b["claimed_quantity"]==60 and a["contract_date_tokens"]==b["original_contract_date_tokens"]==[12,9,7,7]
    assert b["same_issuer_and_borrower_roles"] and b["matching_amount_due"] and b["matching_original_contract_date"] and b["source_restorations_present"] and b["independent_payment"] is None
    assert b["link_status"]=="documentary_candidate_strong_not_independently_verified"
    z=m["carry150"]; assert z["prior_loan_reference"] and z["interest_free_text"] and z["new_disbursement"] is None and z["actual_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R134: grain principal/interest and strongly matching documentary contract/receipt candidate.")
def verify_r135():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R135.json").read_text(encoding="utf-8")); m=p["model"]; a=m["contract"]; b=m["receipt"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["principal"]+a["interest"]==a["due"]==b["stated_amount"]==81
    assert a["date_tokens"]==b["original_date_tokens"]==[14,11,6]
    assert b["role_match_restored"] and b["amount_recto_restored"] and b["amount_verso_unclear"] and b["possible_editorial_dependence"] and b["independent_payment"] is None
    assert m["carry"]["prior_transactions"] and m["carry"]["stated_grain"]==142 and m["carry"]["new_disbursement"] is None
    assert m["proxy"]["stated_amount"]==45 and m["proxy"]["recto_verso_repeat"] and m["proxy"]["spouse_acts_on_behalf"] and m["proxy"]["other_scribe"] and m["proxy"]["actual_payment"] is None
    z=m["fraction"]; assert sum(map(F,z["quantity_parts"]))==F(z["quantity"])==F(100,3)
    assert z["conditional_base"]*(1+F(z["additional_fraction"]))==z["conditional_unit_price"]==3000 and z["actual_default"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R135: restoration-limited receipt linkage, proxy and carry-forward scope.")
def verify_r136():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R136.json").read_text(encoding="utf-8")); m=p["model"]; a=m["metal"]; b=m["account"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert [x*y for x,y in a["quantity_rate"]]==[u*a["candidate_factor"]+v for u,v in a["stated_pairs"]]==[18000,27000,7000,4500]
    assert a["actual_conversion"] is None
    total=sum(F(v) for parts in b["deductions"] for v in parts)
    assert total==F(b["deduction_total"])==F(211,6)
    assert F(b["gross"])-total==F(b["remaining"])==F(160,3)
    assert F(b["remaining"])/2==F(b["half"])==F(80,3)
    assert F(b["half"])-b["sale"]==F(b["intermediate_expected"])==F(65,3)
    assert F(b["intermediate_stated"])-F(b["intermediate_expected"])==F(b["intermediate_residual"])==F(1,4)
    assert F(b["intermediate_stated"])-F(b["priest"])-b["ferryman"]==F(b["final_from_stated_intermediate"])==F(221,12)
    assert F(b["intermediate_expected"])-F(b["priest"])-b["ferryman"]==F(b["final_from_expected_intermediate"])==F(b["final_stated"])==F(109,6)
    assert b["explanation"] is None and b["actual_settlement"] is None
    assert m["fragment"]["unit"] is None and m["fragment"]["context"] is None and m["date_fragment"]["amount"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R136: local metal rate candidate and fraction residual propagation.")
def verify_r137():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R137.json").read_text(encoding="utf-8")); m=p["model"]; a=m["grain"]; b=m["arrears"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert documents["grain"].count('<num value="20">κ')==2
    assert a["amount_artabas"]+a["repeated_second_hand_amount"]==a["naive_sum"]==40
    assert a["single_document_claim"]==a["amount_artabas"]==20 and a["co_measurer"] and a["actual_delivery"] is None
    assert b["amount_drachmas"]==500 and b["dispute_clause"] and b["actual_collection"] is None
    assert m["petition"]["royal_dues_referenced"] and m["petition"]["amount"] is None and m["petition"]["actual_collection"] is None
    assert not m["report"]["underlying_report_seen"] and m["report"]["reported_count"] is None and m["report"]["actual_count"] is None
    assert m["complaint"]["housing_loss_claim"] and m["complaint"]["remedy_granted"] is None and m["complaint"]["independent_confirmation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R137: measurement claim vs administrative and petition act boundaries.")
def verify_r138():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R138.json").read_text(encoding="utf-8")); m=p["model"]; a=m["balance"]; b=m["seed"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert a["opening"][0]-a["spent"][0]==a["remaining"][0]==2
    assert F(a["opening"][1])-F(a["spent"][1])==F(a["remaining"][1])==F(1,2)
    assert a["component_total"] is None and a["actual_settlement"] is None
    assert documents["seed"].count('<num value="40"/>')==2 and documents["seed"].count('<num value="4"/>')==2
    assert b["external_quantity"]+b["internal_quantity"]==b["duplicate_sum"]==80 and b["document_grain_amount"]==40
    assert b["royal_seed_context"] and b["guarantor_text"] and b["religious_preamble"] and b["actual_repayment"] is None
    assert m["rent"]["amount_artabas"]==184 and m["rent"]["actual_settlement"] is None
    assert m["lease"]["amount_drachmas"]==1000 and m["lease"]["same_contract_as_rent"] is None and m["lease"]["actual_claim"] is None
    assert m["supply"]["quantity"]==2 and m["supply"]["actual_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R138: mixed-unit balance and double-document seed loan scope.")
def verify_r139():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R139.json").read_text(encoding="utf-8")); m=p["model"]; a=m["wool"]; b=m["loan70"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert documents["wool"].count('<num value="580"')==a["mentions"]==2
    assert a["stated_amount"]*a["mentions"]==a["naive_sum"]==1160 and a["document_amount"]==580 and a["actual_transfer"] is None
    assert documents["loan70"].count('<num value="70"')==b["mentions"]==3
    assert b["quantity"]*b["mentions"]==b["naive_sum"]==210 and b["document_quantity"]==70 and b["actual_delivery"] is None
    assert b["issue_year"]==m["loan50"]["issue_year"]==35 and b["return_year"]==m["loan50"]["return_year"]==36
    assert m["loan50"]["quantity"]==50 and m["loan50"]["actual_delivery"] is None
    assert m["loanUnknown"]["quantity"] is None and m["loanUnknown"]["amount_missing"] and m["loanUnknown"]["return_year"]==35
    z=m["animals"]; assert sum(z["known_counts"])==z["known_subtotal"]==15 and z["complete_count"] is None and z["actual_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R139: duplicate textile and agricultural order claims, incomplete quantity scope.")
def verify_r140():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R140.json").read_text(encoding="utf-8")); m=p["model"]; a=m["order26"]; b=m["prior24"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    assert sum(a["quantities"])==a["document_subtotal"]==150 and a["actual_delivery"] is None
    assert a["quantities"][1]==b["amount"]==50 and a["year"]==b["year"]==35 and (a["month"],a["day"])!=(b["month"],b["day"]) and b["same_event_as_order26"] is None
    assert m["order27"]["amount"]==100 and m["order27"]["beneficiary"] is None and m["order27"]["related_order26"] is None
    assert m["order28"]["amount"] is None and m["order28"]["second_amount"] is None
    assert m["order30"]["recipient_match_prior23"] and m["order30"]["return_year"]==m["prior23"]["return_year"]==36 and m["order30"]["amount"] is None and m["order30"]["related_order23"] is None
    assert m["order31"]["amount"]==60 and m["order31"]["authority_chain_text"] and m["order31"]["delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R140: repeated order candidate gates and missing quantities.")
def verify_r141():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R141.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["wheatLetter"]; b=m["cedarLetter"]
    assert a["quantity_artabas"]*a["margin_obols_per_artaba"]==a["conditional_margin_obols"]==150
    assert a["quantity_artabas"]*a["reported_price_drachmas_per_artaba"]==a["conditional_price_drachmas"]==150 and a["actual_cash"] is None and a["agreed_price"] is None
    assert b["quantity_metretes_unclear"]*b["price_drachmas_per_metretes"]==b["conditional_product"]==16800 and b["linked_price_quantity"] is None and b["actual_cash"] is None
    assert m["oath"]["royal_oath"] and m["oath"]["actual_collection"] is None and m["oath"]["quantity"] is None
    assert m["saltGuarantee"]["nominal_drachmas"]==455 and m["guarantee"]["nominal_drachmas"]==200 and m["saltGuarantee"]["month"]!=m["guarantee"]["month"]
    assert all(m[k]["independent_payment"] is None for k in ("saltGuarantee","guarantee")) and m["barleyLoan"]["actual_loan"] is None and m["barleyLoan"]["quantity"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R141: oath and fiscal guarantees, conditional price vs margin units.")
def verify_r142():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R142.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["loanClasses"]; b=m["leaseDispute"]
    assert sum(a["class_labels_arouras"])==a["conditional_sum_if_independent"]==100 and a["actual_area"] is None and a["loan_amount"] is None
    assert b["recto_amount"]==b["verso_arouras"]==b["document_scope_arouras"]==10 and b["recto_amount"]+b["verso_arouras"]==b["naive_sum"]==20
    assert b["recto_unit_restored_low"] and b["actual_land_transfer"] is None
    assert m["sieveWorkers"]["year"]==m["sieveWorkers"]["day"]==26 and m["sieveWorkers"]["quantity"] is None and m["sieveWorkers"]["fulfilled"] is None
    assert m["grainTransport"]["grain_quantity"] is None and m["grainTransport"]["actual_delivery"] is None
    assert m["growerArrears"]["owed_amount"] is None and m["growerArrears"]["actual_recovery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R142: land category and repeated docket scope, no completed payment inference.")
def verify_r143():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R143.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["grainOrPrice"]; b=m["workRelease"]
    assert a["wheat_artabas"]+a["barley_artabas"]==a["stated_total_artabas"]==24 and a["wheat_label_low_confidence"] and a["alternative_price"]
    assert all(a[k] is None for k in ("actual_delivery","actual_payment","price_amount"))
    assert b["docket_day"]-b["letter_day"]==b["day_difference"]==2 and b["completion_claim"] and b["release_claim"]
    assert b["actual_independent_completion"] is None and b["worker_count"] is None
    assert m["landComplaint"]["complaint_claim"] and m["landComplaint"]["return_order"] and m["landComplaint"]["actual_return"] is None and m["landComplaint"]["land_area"] is None
    assert all(m[k]["financial_amount"] is None for k in ("letterDelivery","agriculturalLetter"))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R143: alternate grain-or-price remedy, completion and complaint scope.")
def verify_r144():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R144.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["grainRegister"]; b=m["jointReceipt"]
    assert F(a["seed"]["wheat"])==219+F(1,3) and F(a["seed"]["barley"])==72+F(1,6) and F(a["seed"]["olyra"])==114+F(1,2)+F(1,3)
    assert F(a["rent"]["wheat"])==262+F(1,3)+F(1,12) and F(a["rent"]["barley"])==384+F(1,12)
    assert F(a["seed"]["wheat"])+F(a["rent"]["wheat"])==F(a["within_wheat_numeric"])==F(1927,4)
    assert F(a["seed"]["barley"])+F(a["rent"]["barley"])==F(a["within_barley_numeric"])==F(1825,4)
    assert a["same_unit_assumed"] and a["full_register_total"] is None and a["actual_independent_delivery"] is None
    assert b["year1_wheat_artabas"]==6 and b["year2_wheat_artabas"] is None and b["year2_label_restored_low"] and b["actual_independent_settlement"] is None
    assert all(m[k]["quantity"] is None and m[k]["delivery"] is None for k in ("grainFragment","grainRequest","seedFragment"))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R144: exact fractional source register, separate fiscal categories and receipt scope.")
def verify_r145():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R145.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["fractionReceipt"]; b=m["grainPriceReport"]
    assert F(a["quantity_artabas"])==F(a["subtotal"])==F(a["endorsement"])==F(a["document_scope"])==F(9,4)
    assert sum(F(a[k]) for k in ("quantity_artabas","subtotal","endorsement"))==F(a["naive_sum"])==F(27,4) and a["independent_payment"] is None
    assert b["known_day8_quantity"]*b["reported_unit_price"]==b["conditional_reported_value"]==8840
    assert b["known_day8_quantity"]*b["comparable_market_rate"]==b["conditional_market_value"]==9360
    assert b["conditional_market_value"]-b["conditional_reported_value"]==b["conditional_difference"]==520 and b["actual_cash"] is None and b["complete_total"] is None
    assert m["cropComplaint"]["claimed_cattle"]==3 and m["cropComplaint"]["actual_damage"] is None and m["cropComplaint"]["actual_compensation"] is None
    assert m["rentFragment"]["birds"]==4 and m["rentFragment"]["eggs"]==20 and m["rentFragment"]["actual_delivery"] is None
    assert m["historicalSlaveryRecord"]["legal_enslavement_record"] and m["historicalSlaveryRecord"]["regnal_cult_formula"] and m["historicalSlaveryRecord"]["price_amount"] is None and m["historicalSlaveryRecord"]["actual_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R145: repeated fractional receipt, conditional price difference, historical rights scope.")
def verify_r146():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R146.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["wineTax"]; b=m["loanContract"]
    assert a["metretes"]*a["rate_drachmas"]==a["computed_total"]==31500
    assert a["stated_talents"]*a["assumed_drachmas_per_talent"]+a["stated_extra_drachmas"]==31500
    assert a["computed_total"]+a["separate_fig_drachmas"]==a["conditional_combined_if_same_scope"]==31530 and a["actual_bank_payment"] is None
    assert b["rate_restored"] and b["principal"] is None and b["actual_interest"] is None and b["actual_repayment"] is None
    assert m["registrationNotice"]["editorial_alternative"] and m["registrationNotice"]["actual_registration"] is None
    assert m["familyPetition"]["related_memorandum_candidate"] and m["familyPetition"]["same_legal_event"] is None and m["familyPetition"]["actual_adjudication"] is None
    assert m["landMemorandum"]["seed_amount"] is None and m["landMemorandum"]["actual_adjudication"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R146: wine tax obligation arithmetic and no independent royal bank payment.")
def verify_r147():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R147.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["wineMonthly"]; b=m["taxOath"]
    assert F(a["month1"])==2871+F(1,4) and F(a["month2"])==6327+F(1,2)+F(1,12)
    assert F(a["month1"])+F(a["month2"])==F(a["stated_total"])==9198+F(1,2)+F(1,3)
    assert F(a["month1"])*a["rate_month1"]==a["conditional_value"]==1148500==a["restored_talents"]*a["assumed_drachmas_per_talent"]+a["restored_drachmas"]
    assert a["month2_rate"] is None and a["actual_cash"] is None
    assert F(b["quantity_wine"])*b["rate"]==b["conditional_value"]==346200==b["restored_talents"]*a["assumed_drachmas_per_talent"]+b["restored_drachmas"]
    assert b["initial_quantity"]-b["deduct_quantity"]==F(b["computed_residual"])==18184
    assert F(b["reported_residual"])-F(b["computed_residual"])==F(b["difference"])==F(3,2) and b["scope_identity"] is None and b["actual_cash"] is None
    assert m["familyAdministration"]["actual_grant_return"] is None and m["grainCollection"]["actual_delivery"] is None and m["honeyRequest"]["actual_purchase"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R147: fractional wine accounting, restored amounts and unresolved residual.")
def verify_r148():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R148.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["aggregateTax"]
    assert F(a["new_vines_quantity"])*F(a["conditional_rate_fraction"])==F(a["tax_quantity"])==F(463,12)
    assert F(a["tax_quantity"])*a["rate"]==F(a["conditional_price"])==F(46300,3)
    assert F(a["conditional_price"])-(a["stated_talents"]*a["assumed_drachmas_per_talent"]+a["stated_drachmas"])==F(a["conditional_fraction_residual"])==F(1,3)
    assert sum(a["component_talents"])*a["assumed_drachmas_per_talent"]+sum(a["component_drachmas"])==a["conditional_whole_component_sum"]==15559988
    assert a["stated_total_talents"]*a["assumed_drachmas_per_talent"]+a["stated_total_drachmas"]==a["conditional_whole_stated"]==15558393
    assert a["conditional_whole_component_sum"]-a["conditional_whole_stated"]==a["conditional_whole_difference"]==1595 and a["component_obols_visible"]==[4,None] and a["stated_total_obols"]==2
    assert a["scope_identity"] is None and a["actual_cash"] is None and m["taxFragment"]["complete_tax_amount"] is None
    assert m["breweryNotice"]["actual_remedy"] is None and m["workshopInstruction"]["actual_access"] is None and m["oathLetter"]["actual_adjudication"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R148: conditional new vine tax fraction and damaged fiscal total scope.")
def verify_r149():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R149.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["propertyNotice"]; b=m["assentFragments"]
    assert a["length_cubits"]*a["width_cubits_unclear"]==a["conditional_rectangular_area_square_cubits"]==400 and a["actual_area"] is None and a["actual_sale"] is None
    assert b["fragment_A_assent_rows"]+b["fragment_C_assent_rows"]==b["visible_assent_rows"]==16 and b["fragment_B_names_without_surviving_assent"]==5 and b["unique_people"] is None and b["actual_authorization"] is None
    assert m["taxFragment"]["adjacent_untyped_22"]==22 and F(m["taxFragment"]["quarter_fragment"])==1194+F(1,4) and m["taxFragment"]["complete_total"] is None and m["taxFragment"]["actual_payment"] is None
    assert m["claimReferral"]["actual_adjudication"] is None and m["cropRiskComplaint"]["actual_loss"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R149: conditional area and visible assent line scope, no completed authorization.")
def verify_r150():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R150.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["accountFragments"]; b=m["cargoReceipt"]; q=F(1,a["obols_per_drachma_assumed"])/4
    assert q==F(a["quarter_obol"])==F(1,24)
    assert F(a["outflow1"])==40+F(3,6) and F(a["outflow2_q_obol"])==42+q
    assert F(a["outflow1"])+F(a["outflow2_q_obol"])==F(a["total_out_q_obol"])
    assert F(a["starting"])-F(a["total_out_q_obol"])==F(a["computed_remaining_q_obol"])==F(a["stated_remaining_q_obol"])==37+F(5,12)+q
    assert F(a["starting"])-F(a["outflow1"])-F(a["outflow2_q_drachma"])==F(a["computed_remaining_q_drachma"])
    assert F(a["stated_remaining_q_drachma"])-F(a["computed_remaining_q_drachma"])==F(a["quarter_drachma_difference"])==F(5,12)
    assert F(a["computed_remaining_q_obol"])-sum(a["wages"])==F(a["remaining_after_wages"]) and F(a["remaining_after_wages"])+a["plus_held_low_confidence"]==F(a["final_q_obol"]) and a["actual_balance"] is None
    assert F(b["acknowledged_loading_artabas"],b["vessel_capacity_artabas"])==F(b["conditional_capacity_fraction"])==F(16,125) and b["naive_repeated_sum"]==3*b["acknowledged_loading_artabas"] and b["actual_arrival"] is None
    assert F(m["templeGarden"]["arouras"])==3+F(1,4)+F(1,8) and m["templeGarden"]["declared_produce_valuation_drachmas"]/10==m["templeGarden"]["conditional_tenth_of_valuation"] and m["templeGarden"]["valuation_tax_basis"] is None
    assert m["cargoConflict"]["recto_untyped"]-m["cargoConflict"]["verso_wheat_artabas_low_confidence"]==50 and m["cargoConflict"]["same_scope"] is None and m["leasePenalty"]["actual_penalty"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R150: alternative fraction units, temple tithe and repeated cargo scope.")
def verify_r151():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R151.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["cargoLoading"]; b=m["seedOrder"]; d=m["lossComplaint"]
    assert a["document_quantity"]==a["duplicate_header_amount"]==a["duplicate_body_amount"]==300 and a["naive_sum"]==600 and a["harvest_year_corrected"]==25 and a["deleted_year"]==26 and a["actual_arrival"] is None
    assert b["reported_existing_seed"]+b["new_order"]==b["conditional_available_total"]==100 and b["conditional_available_total"]+b["other_mixed_grain_order"]==b["naive_mixed_total"]==120
    assert b["actual_seed_available"] is None and b["actual_delivery"] is None
    assert sum(d["claimed_values"])==d["stated_total"]==27 and d["stated_total"]+d["repeated_first_item_value"]==d["naive_duplicate_total"]==33 and d["actual_loss"] is None and d["actual_compensation"] is None
    assert m["transportBudget"]["actual_spending"] is None and m["detentionPetition"]["actual_release"] is None and m["detentionPetition"]["adjudication"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R151: duplicated cargo and complaint, conditional seed scope.")
def verify_r152():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R152.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["templeGrainRegister"]; b=m["livestockComplaint"]
    assert sum(F(v) for v in a["listed_values"])==F(a["sum"])==F(a["corrected_total"])==365+F(1,8)
    assert F(a["corrected_total"])-F(a["deleted_total"])==a["correction_difference"]==19 and a["actual_independent_receipt"] is None
    assert b["ox_pairs"]*2+b["female_donkeys"]+b["foals"]==b["conditional_animal_count"]==8 and b["actual_return"] is None and b["actual_debt"] is None
    assert m["oilSesameObligation"]["oil_metretes"]==3 and m["oilSesameObligation"]["sesame_artabas_edition_reading"]==60 and m["oilSesameObligation"]["quantity_conversion"] is None and m["oilSesameObligation"]["actual_payment"] is None
    assert m["transportObstacle"]["pack_animals"]==50 and m["transportObstacle"]["grain_quantity"] is None and m["transportObstacle"]["actual_delivery"] is None
    assert m["royalRecoveryOrder"]["year_lemma"]==9 and m["royalRecoveryOrder"]["year_variant"]==5 and m["royalRecoveryOrder"]["actual_recovery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R152: temple grain corrected arithmetic, distinct commodity and resource roles.")
def verify_r153():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R153.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["grainDeductions"]; b=m["accountRouting"]; z=m["lentilCargo"]
    for k in ("row1","row2"):
        r=a[k]; assert sum(F(v) for v in r["deductions"])==F(r["stated_deduction"]) and F(r["gross"])-F(r["stated_deduction"])==F(r["stated_net"])
    assert F(a["row1"]["stated_net"])==26+F(1,3) and F(a["row2"]["stated_net"])==500+F(1,4) and a["actual_independent_delivery"] is None
    assert b["first_drachmas"]==b["restated_drachmas"]==b["document_scope"]==40 and b["naive_sum"]==80 and b["actual_payment"] is None
    assert z["nominal_artabas"]==z["repeated_quantity"]==2000 and z["naive_sum"]==4000 and z["actual_arrival"] is None
    assert m["competingRequests"]["combined_obligation"] is None and m["competingRequests"]["actual_delivery"] is None and m["grainOrder"]["actual_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R153: fractional ledger deductions and alternative account scope.")
def verify_r154():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R154.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["travelAccount"]; b=m["seedAndLandAccount"]
    for k in ("route1","route2"):
        r=a[k]; assert r["days"]*r["rate_drachmas_per_day"]==r["stated"]
    assert a["route1"]["stated"]+a["route2"]["stated"]==a["conditional_combined"]==26 and a["actual_independent_payment"] is None
    assert F(b["wheat"])==55+F(1,2)+F(1,8)+F(1,16)
    assert F(b["wheat"])+b["barley"]+b["arakos"]==F(b["stated_sown"])==97+F(1,2)+F(1,8)+F(1,16)
    assert F(b["stated_sown"])+F(b["restored_unsown"])==b["total"]==100
    assert [F(v)-F(w) for v,w in zip(b["corrected_totals"],b["deleted_totals"])]==b["correction_differences"]==[12,12] and b["actual_independent_delivery"] is None
    assert m["droughtLetter"]["actual_weather_measurement"] is None and m["droughtLetter"]["actual_allocation"] is None
    assert m["mediationRecord"]["appearance_days"]==10 and m["mediationRecord"]["corrected_day"]==29 and m["mediationRecord"]["deleted_day"]==28 and m["mediationRecord"]["actual_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R154: transport expense and corrected agricultural accounting scope.")
def verify_r155():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R155.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["landSownA"]; b=m["landSownB"]; c=m["landSownC"]; d=m["unclearSubtotal"]; e=m["saleAccount"]
    assert sum(F(v) for v in a["components"])==F(a["stated_total"])==145+F(11,16) and a["actual_harvest"] is None
    assert F(b["sown"])+F(b["unwatered"])==b["stated_sowable"]==288 and b["actual_harvest"] is None
    assert sum(F(v) for v in c["components"])==F(c["stated_sown"])==285+F(3,8)
    assert F(c["stated_sown"])+F(c["unwatered"])==F(c["stated_sowable"])==329+F(11,16) and c["actual_harvest"] is None
    assert sum(d["components"])==d["conditional_sum"]==159 and d["conditional_sum"]-d["stated_unclear_total"]==d["difference"]==7 and d["same_scope"] is None
    assert e["quantity"]*(e["rate_drachmas"]+F(e["rate_obols"],e["assumed_obols_per_drachma"]))==e["conditional_total"]==e["stated_total"]==63 and e["actual_independent_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R155: exact sown-area arithmetic, discrepancy and sale conversion scope.")
def verify_r156():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R156.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["cropSaleLedger"]
    assert F(a["arakos_gross"])-sum(F(v) for v in a["arakos_deductions"])==F(a["arakos_corrected_net"])==114+F(13,16)
    assert F(a["arakos_deleted_net"])-F(a["arakos_corrected_net"])==3 and F(a["hay_gross"])-a["hay_deduction"]==F(a["hay_net"])==38+F(7,8)
    assert sum(F(v)*F(w) for v,w in zip(a["sale_quantities"],a["sale_rates"]))==F(a["sale_total"])==a["source_total_drachmas"]+F(a["source_total_obols"],a["obols_per_drachma_assumed"])==F(45,2)
    assert F(a["exchange_input"])*a["exchange_rate"]==F(a["exchange_output"])==342+F(3,8) and a["actual_payment"] is None
    for k in ("jointLoan","plotLoan"):
        z=m[k]; assert z["nominal_artabas"]*z["repeat_count"]==z["naive_sum"] and z["actual_delivery"] is None
    z=m["sesameLoan"]; assert sum(z["recipient_amounts"])==z["document_total"]==60 and z["document_total"]*z["repeat_count"]==z["naive_sum"]==120 and z["actual_delivery"] is None
    assert m["unclearLoan"]["exterior_amount"] is None and m["unclearLoan"]["actual_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R156: corrected crop fractions, conditional conversion and loan copies.")
def verify_r157():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R157.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    for k in ("loan30","loan120","loan40"):
        a=m[k]; assert a["amount"]*a["copies"]==a["naive_sum"] and a["actual_delivery"] is None
    a=m["twoLoans"]; assert sum(a["amounts"])==a["document_total"]==100 and a["document_total"]*a["copies"]==a["naive_sum"]==200 and a["actual_delivery"] is None
    b=m["villageLoan"]; assert sum(F(v) for v in b["amounts"])==F(b["document_total"])==1309+F(1,2)
    assert F(b["document_total"])*2==F(b["naive_duplicate"])==2619 and b["corrected_amount_outer_confirmed"] and b["inner_day"]==1 and b["outer_day"]==11 and b["actual_delivery"] is None
    assert m["woodLoan"]["other_number_scope"] is None and m["woodLoan"]["actual_delivery"] is None and m["woodLoan"]["commodity_alternative"]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R157: corrected village loan allocation, duplicate copies and alternative goods.")
def verify_r158():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R158.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["freightPolicy"]; b=m["expenseAccount"]; c=m["brewTaxRegister"]
    assert (a["rate_copper_drachmas"]+F(a["rate_obols"],a["obols_per_drachma_assumed"]))/a["quantity_basis_artabas"]==F(a["conditional_rate_per_artaba"])==F(1,30)
    assert a["revision_day"]==23 and not a["carrier_offset_after_revision"] and a["actual_payment"] is None
    assert sum(F(v) for v in b["obol_line_components"])+F(b["chalkous_count"],b["chalkous_per_obol_assumed"])==F(b["conditional_subtotal_obols"])==F(b["stated_subtotal_obols"])==F(21,4)
    assert F(b["gross_drachmas"])==39+F(2,6) and F(b["expense_drachmas"])==15+F(5,24)
    assert F(b["gross_drachmas"])-F(b["expense_drachmas"])==F(b["remaining_drachmas"])==24+F(3,24) and b["actual_balance"] is None
    assert sum(c["group1"])==c["stated1"]==1505 and sum(c["group2"])==c["stated2"]==1215 and c["regnal_cult_formula"] and c["actual_independent_payment"] is None
    assert m["seedMemorandum"]["complete_amount"] is None and m["barleyOrder"]["amount"]*m["barleyOrder"]["copies"]==m["barleyOrder"]["naive_sum"]==744 and m["receiptInstruction"]["actual_receipt"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R158: freight policy date, conditional expense conversions and tax subtotals.")
def verify_r159():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R159.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["releaseConditional"]; b=m["landSurvey"]; c=m["foodFragment"]; d=m["measureToken"]
    assert F(a["release_nominal"])+a["additional_wheat_artabas"]==F(a["conditional_sum"])==F(317,2) and a["alternate_first_notice"] and a["actual_release"] is None
    assert sum(b["visible_components"])==b["conditional_sum"]==806 and b["edited_total"]-b["conditional_sum"]==b["residual"]==4
    assert b["area_gross"]-b["deduction"]==b["net"]==1500 and b["actual_land_right"] is None
    assert c["drachmas_uncertain"]+F(c["obols"],6)==F(c["conditional_same_amount"])==F(8,3) and c["same_event_proven"] is None
    assert d["quantity"]*d["rate"]==d["total"]==100 and F(d["alternative_editorial_obols"])==F(3,2)
    assert m["foodReceipt"]["unit_first_number"] is None and m["loanObols"]["actual_repayment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R159: conditional release, land arithmetic discrepancy and typed monetary fragments.")
def verify_r160():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R160.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["shipping"]; b=m["boundedFragment"]; c=m["correction"]
    assert a["a_quantity"]==8500 and a["a_mentions"]==2 and a["b_quantity"]*a["b_mentions"]==a["b_naive_sum"]==50000
    assert F(a["b_quantity"],a["b_rate_basis"])*a["b_rate_denary"]==a["b_conditional_tax"]==125 and a["b_freight_talents"]==4 and a["b_freight_mentions"]==2
    assert a["b_future_delivery"] and a["actual_endpoint_delivery"] is None and a["actual_independent_payment"] is None
    assert [F(v)+sum(F(w) for w in b["fraction_components"]) for v in b["integer_range"]]==[F(v) for v in b["conditional_range"]] and b["actual_total"] is None
    assert F(c["deleted"])-F(c["corrected"])==F(c["difference"])==F(1,6) and c["actual_balance"] is None
    assert m["brokenLink"]["actual_amount"] is None and m["areaFragment"]["relationship"] is None and m["datedCleaning"]["dated_commodity_amounts"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R160: public shipping receipt scope, conditional rate and damaged fragments.")
def verify_r161():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R161.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["cropTotals"]; b=m["correctedAssessment"]
    assert sum(F(v) for v in a["first_components"])==F(a["first_calculated"])==1207+F(11,12) and int(F(a["first_calculated"]))==a["visible_total_prefix"] and a["first_tail_unknown"]
    assert sum(F(v) for v in a["second_components"])==F(a["second_total"])==F(2419,2) and a["actual_balance"] is None
    assert b["gross"]-F(b["dry"])==F(b["corrected_net"])==F(505,2) and F(b["corrected_net"])-F(b["deleted_net"])==30
    n=b["conditional_rate_obols_per_drachma"]
    assert b["silver_drachmas"]+b["copper_drachmas"]+(F(b["silver_obols"])+F(b["copper_obols"]))/n==F(b["conditional_split_total"])
    assert b["assessment_drachmas"]+F(b["assessment_obols"])/n==F(b["conditional_assessment"])
    assert F(b["conditional_split_total"])-F(b["conditional_assessment"])==b["conditional_residual"]==3 and b["actual_balance"] is None
    assert m["erasedAssessment"]["independent_event"] is None and m["brokenAssessment"]["gross"] is None and m["copperRange"]["copper_range"]==[30,39] and m["damagedDikeExpense"]["same_event_proven"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R161: crop totals, corrected area and conditional metal denomination scope.")
def verify_r162():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R162.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["census"]; b=m["woolDeposit"]
    assert sum(a["classified_counts"])==a["document_total"]==49584 and sum(a["nonpaying_row"])==a["nonpaying_total"]==1656
    assert F(a["nonpaying_total"],a["document_total"])==F(a["conditional_share"])==F(69,2066) and a["complete_rate_proven"] is None
    assert F(m["cropFragment"]["first_value"])==509+F(1,2)+F(1,3)+F(1,16) and m["cropFragment"]["barley_complete_total"] is None
    n=b["conditional_obols_per_drachma"]; k=b["conditional_chalkous_per_obol"]
    assert b["fleeces"]*(b["unit_drachmas"]+F(b["unit_obols"],n)+F(b["unit_chalkous"],n*k))==F(b["conditional_gross"])==F(2301,4)
    assert F(b["conditional_gross"])-b["alleged_deposit"]==F(b["conditional_remainder"])==F(1997,4)
    assert b["actual_delivery"] is None and b["actual_adjudication"] is None and m["inheritance"]["ownership_proven"] is None and m["woolDispute"]["actual_finding"] is None and m["exchangeFragment"]["actual_exchange_rate"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R162: census row scope, exchange gap and conditional wool deposit.")
def verify_r163():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R163.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["woolPetition"]; b=m["isisRebuild"]; c=m["gymnasiumPetition"]; d=m["houseRentPetition"]
    assert a["reported_return_fleeces"]==40 and a["original_total"] is None and a["remaining"] is None and a["conditional_investigation"]
    assert all(z["mediation_first"] and z["referral_fallback"] for z in (a,c,d))
    assert b["official_inspection"] and b["conditional_demolition"] and b["rebuild_not_worse"] and b["actual_inspection"] is None and b["actual_completion"] is None
    assert b["recto_date"]==b["verso_date"]==[25,26,13] and c["recto_date"]==c["verso_date"]==[1,30,13]
    assert c["prior_adjudication_referenced_year"]-c["prior_demolition_referenced_year"]==c["conditional_elapsed_years"]==4
    assert d["rent_rate_drachmas"]==5 and d["period_unit"] is None and d["period_count"] is None and d["actual_claim_total"] is None
    assert m["rebuildFragment"]["official_permission"] is None and m["rebuildFragment"]["response_text_missing"] and c["actual_current_ruling"] is None and a["actual_resolution"] is None and d["actual_resolution"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R163: historical petition and conditional official response scope.")
def verify_r164():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R164.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["houseRoyalLand"]; b=m["farmerHousing"]; c=m["quarteringCopy"]; d=m["sacredWall"]; e=m["pledgedHousing"]; g=m["vineyardRenewal"]
    assert a["royal_land_arouras_claimed"]==50 and a["official_fallback_text_damaged"]
    assert sum(z.get("mediation_first",False) for z in m.values())==3 and b["court_referral_if_failed"] and d["referral_fallback"]
    assert b["recto_date"]==b["verso_date"]==[1,28,12] and c["recto_month"]!=c["verso_month"] and c["copy_sent"] and c["conditional_assignment_verification"]
    assert d["sacred_site_mentioned"] and d["conditional_wall_ownership"] and d["actual_wall_title"] is None and d["actual_completion"] is None
    assert e["official_clarification"] and e["actual_deposit"] is None and e["actual_resolution"] is None
    assert g["reported_copper_principal"]==3000 and g["official_renewal_word_corrected"] and g["conditional_legal_acceptance"] and g["recto_date"]==g["verso_date"]==[4,27,29]
    assert g["actual_interest"] is None and g["actual_renewal"] is None and all(z["actual_resolution"] is None for z in (a,b,c,e))
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R164: conditional historical petition response and loan-renewal scope.")
def verify_r165():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R165.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["inheritanceRegistration"]; b=m["estateShares"]; c=m["burialAssociation"]; d=m["guardianPetition"]; e=m["maritalContract"]
    assert a["registration_statement"] and a["dated_register_note"]==[4,27,29] and a["actual_delivery"] is None and a["actual_final_title"] is None
    assert b["claimed_parts"]==2 and b["total_parts"] is None and b["share_fraction"] is None
    assert c["priesthood_years_reported"]==4 and c["burial_claim_amount"] is None and c["referral_day"]==10 and c["recto_date"]==c["verso_date"]==[4,27,29]
    assert b["mediation_first"] and b["referral_fallback"] and c["mediation_first"] and c["referral_fallback"]
    assert d["first_death_year"]==23 and d["second_death_year"]==4 and d["regnal_sequence_matched"] is None and d["guardian_appointment"] is None and d["actual_estate_control"] is None
    assert e["visible_drachmas"]==100 and e["amount_legal_role"] is None and e["official_response_illegible"] and e["actual_resolution"] is None
    assert c["actual_burial_payment"] is None and b["actual_resolution"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R165: historic registration, estate share and burial benefit boundaries.")
def verify_r166():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R166.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["maintenanceAgreement"]; b=m["oathMaintenance"]; c=m["partialReturn"]; d=m["propertyClaim"]; e=m["maritalPetition"]
    assert a["earlier_claim_monthly_drachmas"]*a["conditional_months"]==a["earlier_cash_projection"]==48 and a["earlier_claim_monthly_wheat_artabas"]*a["conditional_months"]==a["earlier_wheat_projection"]==12
    assert a["later_agreement_monthly_copper_drachmas"]*a["conditional_months"]==a["later_cash_projection"]==24 and a["later_agreement_reported"] and a["petitioner_acceptance_reported"] and a["actual_payments"] is None
    assert a["recto_day"]!=a["verso_day"] and F(b["reported_alternative_penalty"],b["reported_monthly_drachmas"])==b["conditional_penalty_month_equivalence"]==25 and b["actual_penalty"] is None
    assert c["repeated_cash_drachmas"]*c["mentions"]==c["naive_sum"]==72 and c["cup_return_reported"] and c["cash_nonreturn_reported"] and c["actual_cash_payment"] is None and c["actual_return"] is None
    assert e["claimed_copper_drachmas"]*e["mentions"]==e["naive_sum"]==780 and e["actual_payment"] is None
    assert sum(d["visible_item_drachmas"])+d["visible_cash_drachmas"]+F(d["visible_item_obols"],d["conditional_obols_per_drachma"])==F(d["conditional_visible_sum"])==F(59,2) and d["complete_total"] is None
    assert m["stormShip"]["actual_loaded_quantity"] is None and m["stormShip"]["actual_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R166: actual agreement statement, reported return and receipt boundaries.")
def verify_r167():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R167.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["wineInventory"]; b=m["winePromise"]
    def volume(q): return sum(v*w for v,w in zip(q,a["jar_sizes"]))
    assert sum(a["ordered_jars"])==a["stated_jars"]==126 and volume(a["ordered_jars"])==a["conditional_total_volume"]==702
    assert volume(a["reported_withdrawals"])==a["conditional_withdrawn_volume"]==210 and F(volume(a["reported_withdrawals"])*a["rate_per_six"],6)==a["reported_withdrawal_value"]==490
    assert a["reported_initial_deposit"]+a["reported_additional"]==a["reported_total_deposit"]==190 and sum(a["shortage_jars"])==a["reported_shortage"]==14
    assert volume(a["shortage_jars"])==a["conditional_shortage_volume"]==76 and F(volume(a["shortage_jars"])*a["rate_per_six"],6)==F(a["conditional_shortage_value"])==F(532,3)
    assert a["reported_shortage"]*a["rate_per_six"]==196 and F(a["conditional_shortage_value"])!=196 and a["actual_receipt"] is None
    assert b["reported_original_wine"]-b["reported_promised_wine"]==b["conditional_difference"]==5 and b["deadline_days"]==30 and b["market_price"] is None and b["actual_delivery"] is None
    assert sum(m["damagedValuations"]["visible_values"])==m["damagedValuations"]["conditional_partial_sum"]==45 and m["damagedValuations"]["complete_total"] is None
    assert m["garmentCustody"]["price"] is None and m["burialPawn"]["interest_amount"] is None and m["jewelryPawn"]["adjacent_role"] is None and m["jewelryPawn"]["actual_redemption"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R167: wine jar composition, conditional values and redemption evidence.")
def verify_r168():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R168.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["hayPrice"]; b=m["bankTransport"]; c=m["animalLoan"]
    assert a["reported_price_copper_drachmas"]*a["mentions"]==a["naive_total"]==10 and a["area"] is None and a["actual_payment"] is None
    assert b["reported_hired_animals"]==73 and b["bank_official_reported_role"] and b["royal_funds_transport_purpose"] and b["actual_funds_amount"] is None and b["actual_transport_endpoint"] is None
    assert c["visible_drachmas"]==40 and c["amount_role"] is None and c["reported_loan_year"]==26 and c["petition_year"]==1 and c["regnal_sequence_matched"] is None and c["corrected_legal_referral"] and c["actual_return"] is None
    assert sum(z.get("mediation_first",False) for z in m.values())==3
    assert m["woodAuction"]["wood_quantity"] is None and m["ringFragment"]["approx_illegible_lines"]==13 and m["ringFragment"]["claimed_amount"] is None and m["garmentForward"]["actual_return"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R168: bank transport purpose, petition price and missing endpoint.")
def verify_r169():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R169.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["jointLoan"]; b=m["jointUseLoan"]; c=m["barleyPromise"]
    assert sum(a["reported_lender_amounts"])==a["document_total"]==24 and a["document_total"]*a["total_mentions"]==a["naive_double_total"]==48 and a["actual_payment"] is None
    assert b["reported_joint_copper_amount"]*b["mentions"]==b["naive_sum"]==600 and b["individual_allocation"] is None and b["actual_payment"] is None
    assert a["conditional_acknowledgment"] and b["conditional_acknowledgment"]
    assert c["reported_barley_artabas"]*c["mentions"]==c["naive_sum"]==30 and c["denial_oath_alternative_requested"] and c["actual_delivery"] is None
    assert m["toolsCashLoan"]["tool_quantity"] is None and m["witnessedClaim"]["actual_witness_statement"] is None and m["serviceOath"]["actual_wage_amount"] is None
    assert sum(z.get("mediation_first",False) for z in m.values())==4
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R169: historical joint loan attribution and conditional evidentiary procedure.")
def verify_r170():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R170.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["wageContract"]; b=m["disputedLoanDocument"]; c=m["deniedSignature"]; d=m["documentCustody"]; e=m["grainDocument"]; g=m["leasePartnership"]
    assert a["reported_wage_arrears"]*a["mentions"]==a["naive_sum"]==30 and a["monthly_wage_amount"] is None and a["actual_payment"] is None
    assert b["reported_document_face"]==1000 and b["actual_funding_disputed"] and b["actual_funding"] is None and b["actual_invalidity"] is None
    assert c["reported_document_face"]==420 and c["signature_denied"] and c["actual_authorship"] is None and c["actual_liability"] is None
    assert d["copy_requested"] and d["alteration_risk_claim"] and d["actual_copy_received"] is None and d["actual_alteration"] is None
    assert e["reported_wheat_artabas"]==75 and e["document_recovery_requested"] and e["actual_grain_delivery"] is None and e["actual_document_recovery"] is None
    assert g["lease_document_requested"] and g["actual_contract_executed"] is None and g["actual_payment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R170: historical contract face, disputed funding and document custody.")
def verify_r171():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R171.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["seedLease"]; b=m["rentClaim"]; c=m["riskLease"]
    assert a["reported_wheat_seed"]*F(a["conditional_repayment_multiplier"])==F(a["conditional_seed_return"])==F(33,2) and a["rent_amount"] is None and a["actual_seed_receipt"] is None and a["actual_repayment"] is None
    assert F(b["reported_area"])*F(b["reported_rent_rate"])==F(b["whole_year_volume"])==F(1485,4) and F(b["whole_year_volume"])/2==F(b["half_year_volume"])==F(1485,8)
    assert F(b["whole_year_volume"])+F(b["half_year_volume"])==F(b["conditional_total"])==F(4455,8)
    assert F(b["reported_area"])*F(3,2)*b["requested_silver_rate"]==b["conditional_silver_total"]==495 and b["actual_collection"] is None
    assert c["first_rate"]+F(c["second_rate"])==F(c["conditional_per_aroura_total"])==F(13,2) and c["dry_flood_exception"] and c["sowing_cutoff_day"]==10 and c["actual_eligible_area"] is None
    assert m["leaseFragment"]["rate"] is None and m["doubleRentFragment"]["base_rent"] is None and m["sesameLease"]["actual_seed_amount"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R171: seed and rent conditional arithmetic, risk-adjusted scope.")
def verify_r172():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R172.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["floodClaim"]; b=m["purchaseRedemption"]; c=m["rentCollector"]; d=m["leaseDispute"]; e=m["palmProceeds"]; g=m["vineyardDispute"]
    assert a["visible_area_two"]==2 and a["preceding_lost_area_text"] and a["actual_complete_area"] is None and a["actual_compensation"] is None
    assert b["visible_purchase_price"]==200 and b["redemption_window_days"]==60 and b["purchase_object_uncertain"] and b["actual_redemption"] is None
    assert c["reported_rent_payment"] and c["recipient_disputed"] and c["rent_amount"] is None and c["actual_verified_payment"] is None
    assert d["historical_land_status_labels"]==[100,30,70] and d["actual_eligible_area"] is None and d["seed_amount"] is None
    assert e["reported_requested_drachmas"]==100 and e["crop_quantity"] is None and e["actual_payment"] is None
    assert g["reported_delay_days"]==20 and g["damage_quantity"] is None and g["actual_compensation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R172: historic flood allegation, rent recipient and endpoint scope.")
def verify_r173():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R173.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["accessPartition"]; b=m["sharedBuilding"]; c=m["boundarySurvey"]; d=m["constructionHold"]; e=m["religiousOfficerClaim"]; g=m["animalValue"]
    assert a["reported_joint_lease_years"]==99 and a["reported_encroachment_area_cubits_worded"]==70 and a["plot_dimensions"] is None and a["actual_access_grant"] is None and a["actual_partition"] is None
    assert b["contract_requested"] and b["response_illegible"] and b["actual_partition"] is None
    assert c["surveyor_request"] and c["actual_survey"] is None and c["actual_boundary"] is None
    assert d["interim_no_build_requested"] and d["actual_stop_order"] is None and d["actual_land_title"] is None
    assert e["religious_officer_label"] and e["claimed_value_amount"] is None and e["actual_compensation"] is None
    assert g["reported_young_animal_count"]==8 and g["individual_value_missing"] and g["actual_total"] is None and g["actual_compensation"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R173: historic access, survey and compensation evidence boundaries.")
def verify_r174():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R174.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["compensation200"]; b=m["rentReceiptClaim"]; c=m["itemReturnClaim"]; d=m["damagedChronology"]
    assert a["requested_drachmas"]*a["mentions"]==a["naive_sum"]==400 and a["actual_award"] is None
    assert b["receipt_possession_reported"] and b["receipt_amount"] is None and b["verso_dispute_drachmas"]==1000 and b["verso_amount_not_rent"] and b["actual_receipt"] is None
    assert c["reported_grazed_plot_count"]==1 and c["reported_item_return"] and c["prior_petition_forwarded_reported"] and c["actual_independent_item_return"] is None and c["actual_other_award"] is None
    assert d["reported_event_year"]==2 and d["annotation_year"]==1 and d["matched_regnal_sequence"] is None and d["actual_adjudication"] is None
    assert m["witnessRequest"]["requested_valuation_missing"] and m["witnessRequest"]["actual_award"] is None and m["damagedReferral"]["response_damaged"] and m["damagedReferral"]["actual_award"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R174: historic petition valuation, claimed receipt and partial return scope.")
def verify_r175():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R175.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["value30"]; b=m["referral"]; c=m["isisTemple"]; d=m["houseDocument"]
    assert a["claimed_item_value_drachmas"]==a["alternative_cash_requested"]==30 and a["mentions"]*30==a["naive_sum"]==60 and a["alternative_not_additive"]
    assert a["mediation_then_judges"] and all(a[k] is None for k in ("actual_return","actual_cash","actual_award"))
    assert b["handover_reported"] and b["referral_annotation_present"] and b["actual_inquiry_result"] is None
    assert c["temple_role_reported"] and c["event_year"]==6 and c["verso_year"]==5 and c["matched_chronology"] is None and c["actual_temple_title"] is None
    assert d["document_production_requested"] and d["actual_document"] is None and d["actual_title"] is None
    assert m["templeRefuge"]["investigation_conditional"] and m["templeRefuge"]["actual_award"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R175: temple/house documentary scope, alternative 30 not 60, referral not adjudication.")
def verify_r176():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R176.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["remainder"]; b=m["purchasedSix"]; c=m["loanFragment"]; d=m["contractPlot"]
    assert a["recto_price_drachmas"]-a["recto_remainder_drachmas"]==a["conditional_difference"]==14.5
    assert a["recto_price_drachmas"]-a["verso_drachmas"]==a["conditional_verso_subtraction"]==70 and 70!=85.5 and a["verso_link"] is None and a["actual_paid"] is None and a["actual_award"] is None
    assert b["reported_purchased_area_arouras"]==6 and b["per_artaba_rate_missing"] and b["actual_grain_quantity"] is None and b["actual_title"] is None
    assert c["petition_receipt_reported"] and c["actual_loan_amount"] is None and c["actual_repayment"] is None
    assert d["contract_mentioned"] and d["verso_plot_arouras"]==12 and d["actual_contract_amount"] is None and d["actual_delivery"] is None
    assert m["leaseSurety"]["role_seventy_aroura_label"] and m["leaseSurety"]["actual_leased_area"] is None and m["cowPrice"]["actual_price"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R176: fragmentary remainder, area versus commodity, receipt of petition not money.")
def verify_r177():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R177.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["orchardBank"]; b=m["wheat20"]; c=m["perUnit36"]; d=m["rentOffice"]
    assert a["reported_rent_drachmas"]-a["reported_deposit_drachmas"]==a["conditional_difference"]==a["claimed_retained_drachmas"]==a["requested_principal_drachmas"]==10
    assert a["number_mentions10"]*10==a["naive_sum10"]==40 and a["additional_interest_penalty_unquantified"] and a["actual_bank_receipt"] is None and a["actual_award"] is None
    assert b["requested_wheat_artabas"]*b["mentions"]==b["naive_sum"]==40 and b["non_delivery_reported"] and b["actual_delivery"] is None
    assert c["uncertain_per_unit_drachmas"]==36 and c["unit_count"] is None and c["actual_total"] is None and c["actual_receipt"] is None
    assert d["reported_sown_area_arouras"]==5 and d["accounting_office_check_requested"] and d["actual_rent_balance"] is None and d["actual_return"] is None
    assert m["mediation"]["actual_award"] is None and m["contractInquiry"]["actual_judgment"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R177: reported bank deposit and retained remainder, royal wheat not delivered per claim.")
def verify_r178():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R178.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["grainRemainder"]; b=m["grainCleaning"]; c=m["noDebtClaim"]; d=m["witnessLetter"]
    assert a["additional_wheat_promised_artabas"]-a["reported_measured_artabas"]==a["conditional_remainder"]==a["requested_remainder_artabas"]==53
    assert a["intermediate_order_artabas"]-a["reported_measured_artabas"]==a["conditional_order_difference"]==30 and 30!=53
    assert a["additional_wheat_promised_artabas"]/a["seed_area_arouras"]==a["conditional_promised_per_area"]==2 and a["actual_delivery"] is None and a["actual_award"] is None
    assert b["cleaning_wheat_artabas"]/b["grain_base_artabas"]==b["conditional_rate"]==0.12 and b["actual_net_delivery"] is None and b["actual_contract"] is None
    assert c["petitioner_claimed_debt_zero"] and c["actual_debt"] is None and c["actual_release"] is None
    assert d["letter_receipt_claimed"] and d["actual_title"] is None and d["actual_hearing"] is None
    assert m["memorandum"]["actual_remedy"] is None and m["forwarding"]["actual_adjudication"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R178: grain cleaning ratio, claimed measured quantity, promised remainder versus intermediate order.")
def verify_r179():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R179.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["deposit1300"]; b=m["parallel_case"]; c=m["parallelTempleA"]; d=m["parallelTempleB"]
    assert a["reported_custodial_deposit"]==a["reported_return_of_principal"]==1300 and a["principal_mentions"]*1300==a["naive_sum_principal"]==5200
    assert a["conditional_penalty"]-a["reported_custodial_deposit"]==a["conditional_penalty_minus_principal"]==1100 and a["actual_independent_receipt"] is None and a["actual_award"] is None
    assert c["lead_objects_reported"]==b["objects_documentA"]==2 and d["lead_objects_unspecified"] and b["objects_documentB"] is None and b["actual_count"] is None and b["independent_witness_proven"] is None
    assert c["reported_custodian"] and d["reported_custodian"] and c["actual_independent_custody"] is None and d["actual_independent_custody"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R179: temple deposit principal, conditional penalty, parallel custody accounts not independent settlement.")
def verify_r180():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R180.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["parallel"]; b=m["oilAllowance"]; c=m["propertyA"]; d=m["propertyB"]
    assert a["property_claim_value_a"]+a["property_claim_value_b"]+a["requested_payment_b"]==a["naive_cross_document_sum"]==60
    assert c["claimed_goods_value_talents"]==d["claimed_goods_value_talents"]==d["requested_goods_value_talents"]==20 and c["explicit_copper"] and a["independent_witness_proven"] is None and a["actual_payment"] is None
    assert c["actual_title"] is None and d["actual_title"] is None and d["requested_representative_payment"] and d["actual_payment"] is None
    assert b["requested_annual_oil_metretes"]==1 and b["prior_receipt_reported"] and b["prior_year"]==6 and b["reported_nonreceipt_from_year"]==7 and b["prior_end_day"]==30 and b["actual_oil_receipt"] is None and b["actual_allocated_amount"] is None
    assert m["householdBread"]["actual_support_quantity"] is None and m["purchaseChoice"]["actual_price"] is None and m["purchaseChoice"]["actual_receipt"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R180: parallel property claims and jointly requested annual oil, no independent receipt.")
def verify_r181():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R181.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["authorization"]; b=m["accountReport"]; c=m["oilRegister"]; d=m["measureOrder"]; e=m["review"]
    assert a["year18_sesame"]+a["year19_sesame"]==a["base_sesame"]==2 and a["year18_castor"]+a["year19_castor"]==a["base_castor"]==2
    assert a["base_sesame"]+a["replacement_sesame"]==a["authorized_sesame_total"]==3 and a["receipt_creation_instruction"] and a["actual_receipt"] is None
    assert b["prior_sesame_choes"]==b["prior_castor_choes"]==6 and b["prior_delivery_administratively_reported"] and b["year19_instruction_missing"] and b["actual_new_delivery"] is None
    assert c["register_rate_normalized_drachmas"]==21 and c["register_rate_original_drachmas"]==24 and c["rate_obols"]==2 and c["actual_new_delivery"] is None
    assert d["measure_instruction_present"] and d["year18_editorial_original19"] and d["substitution_sesame_total"]==e["parallel_order_sesame_total"]==3 and d["actual_receipt"] is None and e["actual_receipt"] is None and e["reviewer_year_scope_question"]
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R181: administrative ration report, substitution order, recipient receipt still absent.")
def verify_r182():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R182.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["representativeReceipt"]; b=m["onwardReceipt"]; c=m["linked_scope"]; d=m["parallelAccounting"]; e=m["missingSubstitution"]
    assert a["documented_representative_receipt_sesame_metretes"]==b["documented_onward_receipt_sesame_metretes"]==c["documented_representative_received"]==c["documented_onward_received"]==2 and b["distinct_transfer_stage"] and a["scope_years"]==b["scope_years"]==[18,19]
    assert c["authorized_sesame_metretes"]-c["documented_representative_received"]==c["conditional_missing"]==c["reported_missing"]==e["requested_remainder"]==1 and c["naive_sum_stages"]==4 and c["actual_whole_settlement"] is None and c["final_personally_received"] is None
    assert 2*a["rate_each_drachmas"]==a["arithmetic_drachmas"]==d["prior_erased_total_drachmas"]==42 and 2*a["rate_each_obols"]==a["arithmetic_obols"]==a["corrected_total_obols"]==d["corrected_total_obols"]==4
    assert a["corrected_total_drachmas"]==d["corrected_total_drachmas"]==43 and 43-42==a["unexplained_drachma_difference"]==1 and a["actual_cash_transfer"] is None and d["additional_independent_oil_delivery"] is None
    assert b["receipt_day_normalized"]==27 and b["receipt_day_original"]==7 and b["ultimate_beneficiary_individual_receipt"] is None and e["actual_later_delivery"] is None and m["futureYear"]["actual_year20_delivery"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R182: documented receipt two linked stages, authorized three, one disputed remainder; full settlement unknown.")
def verify_r183():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R183.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["adminConfirmation"]; b=m["reviewYear"]; c=m["beneficiaryReceiptReport"]; d=m["scope"]
    assert a["admin_report_sesame_metretes"]==b["admin_report_sesame_metretes"]==d["prior_receipt_R182"]==d["admin_confirmed_same_two"]==2 and a["year20_hathyr_delivery_for_years"]==b["allocation_years"]==[18,19] and d["matched_admin_same_event"]
    assert b["normalized_year"]==18 and b["original_year"]==b["administrative_review_issue_year"]==20 and b["additional_delivery"] is None
    assert c["beneficiaries_report_received_metretes"]==d["beneficiary_report_two"]==2 and c["reported_allocation_year"]==19 and c["new_request_years"]==[20,21] and c["same_transfer_as_R182_proven"] is None and not d["beneficiary_report_matches_year_scope"]
    assert d["prior_receipt_R182"]+d["admin_confirmed_same_two"]+d["beneficiary_report_two"]==d["naive_total"]==6 and d["supplemental_one_receipt"] is None and d["whole_settlement"] is None and c["actual_new_year_delivery"] is None
    assert a["year20_current_issue_reported_none"] and m["partialBeneficiary"]["actual_remainder_quantity"] is None and m["broaderAllowance"]["actual_total_arrears"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R183: linked admin corroboration and beneficiary-reported two with different year scope, no additional receipt.")
def verify_r184():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R184.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["rationAccount"]; b=m["grainClaim"]; c=m["breadA"]; d=m["breadB"]
    assert 2*b["two_year_claim_each_artabas"]==b["conditional_claim_total"]==d["claimed_grain_artabas"]==160 and b["year20_separate"] and b["actual_delivery"] is None
    assert c["reported_daily_bread"]==4 and d["reported_daily_bread"]==3 and c["actual_delivery"] is None and d["actual_delivery"] is None
    assert a["year19_component1"]+a["year19_component2"]+a["year19_component3"]+a["year19_epagomenal_artabas"]==a["year19_total_artabas"]==35.25
    assert a["year18_reported_arrears_artabas"]+a["year19_total_artabas"]==a["combined_component_artabas"]==91.25 and a["printed_combined_artabas"]-a["combined_component_artabas"]==a["difference_artabas"]==0.75
    assert a["year19_epagomenal_choenices_original"]==2 and a["year19_epagomenal_choenices_normalized"]==3 and a["year19_total_choenices"]==a["combined_component_choenices"]==a["printed_combined_choenices"]==2
    assert a["year20_bread_received_daily_reported"]+a["year20_bread_shortfall_daily_reported"]==a["year20_conditional_full_bread"]==8 and a["actual_complete_settlement"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R184: grain/bread ration scope, account discrepancy 3/4 artaba, no settlement.")
def verify_r185():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R185.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["versoAccount"]; b=m["dateAccount"]; c=m["marginAccount"]; d=m["letterMoney"]; e=m["breadDecision"]
    assert a["same_papyrus_R184_recto"] and a["year18_artabas"]==56 and a["year19_integer_artabas"]==35 and a["year19_adjacent_raw_numeral"]==4 and a["year19_fraction_confirmed"] is None and a["combined_artabas"]==92 and a["combined_choenices"]==2
    assert b["prior_recto_year19_end_day"]-b["year19_receipt_end_day"]==b["conditional_day_difference"]==15 and b["year21_wheat_fraction_artaba"]==0.25 and b["actual_total"] is None
    assert c["margin_year18_remainder"]+c["margin_year19_remainder"]==c["conditional_combined"]==68.25 and c["adjacent_80"]-c["conditional_combined"]==c["conditional_difference_if_total"]==11.75 and c["role_80_unknown"] and c["actual_total_balance"] is None
    assert d["documentary_sender_acknowledges_drachmas"]==1320 and d["actual_independent_onward_cash"] is None and d["linked_to_ration_proven"] is None
    assert e["prior_adjudication_reported"] and e["daily_bread_claim"]==3 and e["actual_new_award"] is None and e["actual_new_receipt"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R185: same-sheet account variant, date difference, margin scope, separate cash acknowledgement.")
def verify_r186():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R186.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["cowDeposit"]; b=m["loanCollection"]; c=m["penaltyClaim"]
    assert a["cow_valuation_talents"]*a["valuation_mentions"]==a["naive_sum_talents"]==7 and a["reported_received_drachmas"]==1000 and a["conditional_return_deposit"] and a["deposit_receipt_link"] is None and a["actual_sale"] is None and a["actual_refund"] is None
    assert b["loan_collection_reported"] and b["loan_collection_amount"] is None and b["prior_goose_purchase_funds_drachmas"]==1000 and b["actual_goose_purchase"] is None and b["actual_independent_loan_receipt"] is None
    assert c["reported_penalty_copper_talents"]==15 and c["actual_penalty_record"] is None and c["actual_payment"] is None
    assert m["balanceInquiry"]["actual_balance"] is None and m["oilRequest"]["requested_oil_choes"]==0.5 and m["oilRequest"]["actual_delivery"] is None
    assert m["parallelLetter"]["reported_dream"] and m["parallelLetter"]["actual_financial_event"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R186: separate purchase funds and collection report, valuation repeated, conditional refund, no actual closure.")
def verify_r187():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R187.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a=m["partialReceipt"]; b=m["separateSides"]; c=m["receiptAndSubtotal"]; d=m["cumulative"]; e=m["receipts3480"]
    assert a["acknowledged_component_uncertain"]-a["onward_receipt"]==a["conditional_remainder_first"]==a["printed_remainder"]==1600 and a["acknowledged_component_uncertain"]+a["other_acknowledged_component"]-a["onward_receipt"]==a["conditional_remainder_both"]==3100 and a["first_amount_uncertain"] and a["actual_entire_balance"] is None
    assert sum(b["recto_reported_components"])==b["recto_conditional_sum"]==1930 and sum(b["verso_related_components"])==b["verso_printed_sum"]==2800 and b["actual_cross_side_total"] is None
    assert sum(c["receipt_components"])==c["conditional_receipt_sum"]==10000 and sum(c["distinct_named_account_components"])==c["printed_named_subtotal"]==2800 and sum(c["verso_textile_components"])==c["verso_textile_subtotal"]==4100 and c["verso_silver_drachmas"]==8 and c["actual_whole_balance"] is None
    assert sum(d["first_components"])==d["first_printed_subtotal"]==435 and sum(d["next_components"])==d["next_component_sum"]==1050 and 435+1050==d["conditional_cumulative"]==1485 and 1485-d["printed_cumulative"]==d["difference"]==85 and d["actual_balance"] is None
    assert sum(e["listed_components"])==e["conditional_sum"]==3680 and e["conditional_sum"]-e["printed_total"]==e["difference"]==200 and e["actual_whole_balance"] is None
    assert all(r["actual_independent_settlement"] is None for r in p["rows"]) and len({r["id"] for r in p["lane_status"]})==8
    print("R187: dated receipt roles, subtotal agreement and discrepancy, whole balance unknown.")
def verify_r188():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R188.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("correction","letter","ack"))
    assert sum(a["new_components"])==a["subtotal"]==3680 and a["old_first"]!=a["new_components"][0] and sum(a["other_components"])==a["other_subtotal"]==2310
    assert sum(a["detail_components"])==a["detail_printed"]==1600 and a["detail_printed"]+250+a["detail_residual"]==a["detail_next_printed"]==1950 and a["detail_next_printed"]+460==a["detail_final_printed"]==2410
    assert b["copper_equivalent_reported"]+sum(b["other_components"])==b["conditional_source_basis"]==6140 and b["silver_drachmas"]==8 and sum(b["expenses"])==b["printed_expenses"]==5835
    assert b["conditional_source_basis"]-b["printed_expenses"]==b["arithmetic_remainder"]==305 and b["arithmetic_remainder"]-b["printed_remainder"]==b["unresolved"]==150 and b["other_subtotal"]+b["other_remainder"]==6140 and sum(b["verso_components"])==3700
    assert sum(c["bundles"])==c["bundle_sum"]==7600 and sum(c["cash"])==c["cash_sum"]==1900 and all(F(a,4)==b for a,b in zip(c["bundles"],c["cash"])) and len(c["cash"])==c["acknowledgments"]==7
    assert c["printed_initial"]-c["not_given"]==c["remaining"]==3000 and c["remaining"]-c["cash_sum"]==c["after_named"]==1100 and c["independent_receipt"] is None
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R188: correction and residuals; seven acknowledgments within one register")

def verify_r189():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R189.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("water","debt","temple"))
    rate=F(a["conditional_rate"]); assert a["initial_jars"]*rate==a["initial_value"]==2100 and a["subsequent_jars"]*rate==a["subsequent_value"]==2370 and a["boxed_jars"]*rate-a["boxed_value"]==a["boxed_residual"]==150 and a["partial_jars"]*rate-a["partial_printed_value"]==F(a["partial_residual"])==F(11,2) and a["receipt"]==1300 and a["actual_receipt_scope"] is None
    assert F(b["deleted_subtotal"])-F(b["corrected_subtotal"])==10 and F(b["corrected_subtotal"])+sum(b["next_components"])==F(b["next_total"])==F(1675,2) and sum(b["ack_components"])==b["ack_total"]==400 and b["grand_account"]-b["ack_total"]==b["printed_remaining"]==960 and b["independent_endpoint"] is None
    assert sum(c["debt_components"])==c["printed_debt"]==2195 and c["reported_principal"]==1000 and c["reported_interest"]==50 and c["another_acknowledgment"]==4500 and sum(c["pledge_objects"])==4 and c["pledge_silver"]==2 and c["settlement_relation"] is None
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R189: separate explicit acknowledgments 1300, 400, 1000/50 and 4500; scoped residuals")

def verify_r190():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R190.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("twins","waterGrain","petition"))
    assert sum(a["listed"])==a["conditional_sum"]==970 and sum(a["oil_parts"])==a["oil_printed"]==18 and a["actual_receipt"] is None
    assert b["grain_reported"]-b["grain_onward_ack"]==b["grain_remaining"]==200 and all(v==q*b["conditional_rate"] for q,v in zip(b["water_jars"],b["water_values"]))
    assert b["water_values"][-1]-b["water_ack"][0]==b["water_remaining"][0]==115 and b["water_remaining"][0]-b["water_ack"][1]==b["water_remaining"][1]==65
    assert [q*b["conditional_rate"]-v for q,v in zip(b["earlier_boxed_jars"],b["earlier_boxed_values"])]==b["earlier_conditional_residuals"]==[20,20] and b["independent_end"] is None
    assert c["royal_response"] and c["implementation_evidence"] is None and c["monetary_award"] is None and c["year"]==16 and c["day"]==29
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R190: distinguish grain and water acknowledgments, royal response versus implementation")

def verify_r191():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R191.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    for r in m["tags"]:
        s=documents[r["source"]].split("<text>")[1]; assert s.count('<supplied reason="lost"')==r["lostSupplied"] and s.count('<supplied reason="omitted"')==r["omittedSupplied"] and len(re.findall(r"<gap\b",s))==r["gaps"]
    assert len(m["stages"])==7 and len({r["class"] for r in m["stages"]})==7 and m["year"]==16 and m["orderDay"]==29 and m["forwardDay"]==5 and m["priorMonthVariants"]==["Θῶυθ","Φαωφί"] and m["postedLanguagesReported"]==2
    assert all(m[k] is None for k in ("independentPostingWitness","independentBreachWitness","renewedOrder","monetaryLoss","actualRemedy")) and len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R191: seven distinct administrative stages, reported implementation and later breach remain unverified")

def verify_r192():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R192.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("cultivation","amnesty","fiscal"))
    assert a["year"]==6 and a["day"]==24 and a["protectUnable"] and a["avoidShelteringAble"] and a["actualImplementation"] is None
    assert b["year"]==18 and b["cutoffEpiphDay"]==19 and b["documentMesoreDay"]==25 and b["actualEnforcement"] is None
    assert c["securityWindowDays"]==30 and c["winterHalfMonths"]*c["winterAccountingDays"]+c["summerHalfMonths"]*c["summerAccountingDays"]==c["conditionalAnnualAccountingDays"]==360 and c["actualCalendarDays"] is None
    assert c["stipendDrachmasPerTalent"]==600 and c["penaltyTalentsPerOffense"]==5 and c["penaltyTalentsPerUnreturnedSymbolon"]==1 and sum(c["unauthorizedShareRoles"])==c["conditionalTwoRolePenalty"]==40
    assert c["receiptRule"] and c["monthlyReportingRule"] and all(c[k] is None for k in ("actualPenaltyCollected","actualBankReceipt","actualRevenue")) and len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R192: fiscal receipt rules versus actual receipt; no implementation or collected amount inferred")

def verify_r193():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R193.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("bank","taxFragment","declaration")); T=a["talentDrachmasConditional"]; O=a["obolsPerDrachmaConditional"]
    base=a["baseTalents"]*T+a["baseDrachmas"]; sixth=F(a["sixtiethDrachmas"])+F(a["sixtiethObols"],O)
    assert base==a["baseConverted"]==16000 and sixth==F(base,60) and a["hundredthDrachmas"]==F(base,100)
    assert base+sixth+a["hundredthDrachmas"]==a["totalTalents"]*T+a["totalDrachmas"]+F(a["totalObols"],O) and a["documentedDeposit"] and a["sameReceiptInnerOuter"] and a["actualFullSettlement"] is None
    assert a["instructionDate"]==[31,3] and a["reviewDate"]==[31,4] and a["receiptDate"]==[31,6] and a["taxScopeYear"]==29
    assert a["antecedentGuaranteeTalents"]*T+a["antecedentGuaranteeDrachmas"]-a["antecedentReportedReduction"]==11*T and a["awardTalents"]*T+a["awardDrachmas"]+a["reportedGapPaid"]==11*T
    assert F(b["dimensions"][0])*F(b["dimensions"][1])==F(b["conditionalRectangle"])==155 and b["actualAmount"] is None
    assert sum(c["valuations"])==c["conditionalSum"]==c["printedTalents"]*T and c["houseDimensions"][0]*c["houseDimensions"][1]+c["yardDimensions"][0]*c["yardDimensions"][1]==c["conditionalArea"]==325 and c["actualSale"] is None
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R193: exact actual royal-bank deposit, repeated instrument not duplicate, full settlement unknown")

def verify_r194():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R194.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b=(m[k] for k in ("survey","case"))
    assert sum(map(F,a["components"]))==F(a["conditionalTotal"])==F(a["reportedArea"])==F(7,2) and a["uncertain"] and a["duplicateBoundaryNotSecondParcel"] and a["actualTitle"] is None and a["actualPrice"] is None
    assert b["claimedYears"]*b["annualGrainArtabas"]==b["claimedGrain"]==240 and b["claimedGrain"]*b["claimedGrainValuePerArtaba"]==b["conditionalGrainSilver"]==480 and b["claimedYears"]*b["annualSilver"]==b["conditionalAnnualSilver"]==288 and b["reportedLoanSilver"]+b["conditionalGrainSilver"]+b["conditionalAnnualSilver"]==b["claimedTotalSilver"]==1268 and b["claimedDamagesCopperTalents"]==5
    assert b["executionInstructionDay"]-b["judgmentDay"]==b["conditionalElapsedDays"]==10 and b["year"]==34 and b["approvedRequest"] and b["executionDirection"] and b["actualExecution"] is None and b["actualReceipt"] is None
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R194: source-local survey area and judicial claim arithmetic, no actual execution/receipt")

def verify_r195():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R195.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("dowry","grain","loan"))
    assert a["reportedCopperTalents"]*F(a["conditionalMultiplier"])==a["conditionalDueTalents"]==3 and a["reportedLoanCopper"]+a["reportedInterestCopper"]==a["conditionalSumCopper"]==3353 and F(a["reportedInterestCopper"],a["reportedLoanCopper"])==F(a["interestAmountRatio"]) and a["period"] is None and a["actualRepayment"] is None
    assert b["principalArtabas"]*F(b["conditionalMultiplier"])==b["conditionalDueArtabas"]==9 and b["summonsReportedDay"]-b["petitionDay"]==1 and b["actualDelivered"] is None
    assert c["principalSilverDrachmas"]==12 and c["termMonths"]==10 and c["interestFreeTerm"] and c["documentedReceipt"] and c["principalSilverDrachmas"]*F(c["defaultMultiplier"])==c["conditionalDefaultSilver"]==18
    assert c["lateCopperDrachmasPerStaterMonth"]==60 and c["royalFineSilver"]==4 and c["witnessCount"]==6 and all(c[k] is None for k in ("actualDefault","actualRepayment","actualLateInterest"))
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R195: petition claims versus actual documented loan principal receipt, repayment unknown")

def verify_r196():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R196.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    groups=m["groups"]; assert len(groups)==m["normalizedDateOfficerGroups"]==4 and sum(len(r["ids"]) for r in groups)==m["recordCount"]==7 and len({i for r in groups for i in r["ids"]})==7
    assert groups[2]["day"]-groups[1]["day"]==m["conditionalDayGap"]==3 and groups[2]["year"]==groups[1]["year"]==9 and groups[2]["month"]==groups[1]["month"]=="Tybi"
    for a,b in m["exactEditionBodyMatchPairs"]:
        get=lambda s: " ".join(re.search(r'<ab>([\s\S]*?)</ab>',documents[s]).group(1).split()); assert get(a)==get(b)
    assert m["actualUniqueTransactions"] is None and m["actualRepayment"] is None and all(r["registered"] and r["actualMonetaryAmount"] is None and r["actual_independent_settlement"] is None for r in p["rows"]) and len(p["lane_status"])==8
    print("R196: seven registration endorsements, four date/officer groups, actual transaction count unknown")

def verify_r197():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    from fractions import Fraction as F
    p=json.loads((DATA / "LM-HIST-REL-R197.json").read_text(encoding="utf-8")); m=p["model"]
    import re
    documents={}
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); documents[s["id"]]=txt; r=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and 'target="http://creativecommons.org/licenses/by/3.0/"' in txt and all(token in txt for token in r["tokens"]),s["id"]
        assert all(txt.count(token)==n for token,n in r.get("counts",{}).items()),s["id"]
    a,b,c=(m[k] for k in ("interest","procedure","deposit"))
    assert F(a["printedInterest"],a["monthlyAmount"])==a["conditionalMonths"]==16 and a["printedTotal"]-a["printedInterest"]==a["conditionalPrincipal"]==1000 and all(a[k] is None for k in ("actualMonths","actualPrincipal","actualRepayment"))
    assert b["instructionMonth"]=="Hathyr" and b["instructionDay"]==1 and b["implementationStartMonth"]=="Choiak" and b["implementationStartDay"]==9 and b["letterYear"]==36 and b["letterDay"]==13 and b["documentExecutionAndFilingDatesDistinct"] and b["actualSpecificContractPayment"] is None
    assert c["documentDeposit"] and c["year"]==16 and c["day"]==20 and F(c["contractAmount"],c["termYears"])==F(c["conditionalUniformAnnual"]) and c["actualAnnualPayment"] is None and c["actualCashReceipt"] is None
    assert len(p["lane_status"])==8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R197: conditional fragment arithmetic, distinct filing dates and actual contract deposit not cash receipt")


def verify_r198():
    from urllib.request import urlopen
    from urllib.error import HTTPError, URLError
    from time import sleep
    import hashlib
    p = json.loads((DATA / "LM-HIST-REL-R198.json").read_text(encoding="utf-8")); m = p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"], timeout=20) as response: raw = response.read()
                break
            except (HTTPError, URLError, TimeoutError):
                if i == 3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob " + str(len(raw)).encode() + bytes([0]) + raw).hexdigest() == s["blob"]
        txt = raw.decode("utf-8"); a = next(x for x in p["source_anchors"] if x["source"] == s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
        assert all(txt.count(t) == n for t, n in a["counts"].items())
    g=m["source_date_groups"]
    assert len({(x["year"],x["month"],x["day"]) for x in g}) == 3
    assert sum(x["numericMentions"] for x in g) == m["mention_count"] == 7
    assert sum(x["printedAmount"]*x["numericMentions"] for x in g) == m["naive_mention_total"] == 490
    assert sum(x["printedAmount"] for x in g) == m["conditional_date_group_total"] == m["printed_completion_reference"] == 210
    assert m["printed_completion_reference"]-m["conditional_date_group_total"] == m["conditional_residual"] == 0
    assert all(m[k] is None for k in ("actual_unique_cash_events","actual_total_paid","actual_land_title","actual_underlying_demotic"))
    assert len(p["lane_status"]) == 8 and all(r["actual_independent_settlement"] is None for r in p["rows"])
    print("R198: seven mentions vs three dated groups; equal conditional reference, cash uniqueness and title unknown")


def verify_r199():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R199.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,w=m["receipt"],m["works"]
    assert a["reported_silver_drachmas"]==20 and a["assayer_fee_excluded"] and a["actual_fee"] is None and a["actual_full_settlement"] is None
    assert w["initial_bodies_or_count"]*w["conditional_rate_naubia"]==w["reported_initial_naubia"]==32400
    assert w["reported_initial_naubia"]+w["additional_naubia"]==w["reported_total_naubia"]==32460
    assert w["reported_excluded_count"]*w["conditional_rate_naubia"]==w["reported_deduction_naubia"]==8460 and w["reported_total_naubia"]-w["reported_deduction_naubia"]==w["reported_available_naubia"]==24000
    assert sum(w["visible_conditional_count_groups"])==w["conditional_count_sum"]==281 and w["reported_excluded_count"]-w["conditional_count_sum"]==w["count_residual"]==1
    assert sum(w["canal_main"])==w["reported_canal_total"]==8980 and sum(w["canal_adjacent"])==4000
    assert sum(w["banks"])==w["reported_bank_total"]==1890 and sum(w["enclosures"])==w["reported_enclosure_total"]==1630 and w["excluded_adjacent_150"]==150
    assert w["reported_canal_total"]+w["reported_bank_total"]+w["reported_enclosure_total"]==w["reported_subtotal"]==12500
    assert w["reported_subtotal"]+w["other_1200"]==w["reported_total"]==13700 and w["reported_available_naubia"]-w["reported_total"]==w["reported_remaining"]==10300
    assert w["reported_remaining"]-w["planned_future_addition"]==w["reported_final_remaining"]==6150
    assert all(w[k] is None for k in ("actual_future_completion","actual_labor_or_payment","naubia_to_m3")) and len(p["lane_status"])==8
    print("R199: public works conditional arithmetic and future work scope; fee/full payment unknown")


def verify_r200():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R200.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    h=m["household"]; cum=h["day0PrintedSubtotal"]
    assert sum(h["day0Visible"])==cum==12 and cum+h["day0AmbiguousAdjacent"]==22
    for row in h["day1to9"]:
        assert sum(row["items"])==row["daily"]
        cum+=row["daily"]+row.get("additional",0)+row.get("additionalCandidate",0)
        assert cum==row["printedCumulative"]
        if row["day"]==3: assert row["daily"]+row["erasedBread"]==19
        if row["day"]==5: assert row["additionalCandidate"]+row["daily"]==row["conditionalCombinedGroup"] and row["conditionalCombinedGroup"]-row["printedAdjacentGroup"]==1
    assert cum==517 and h["actualIndependentPayment"] is None and h["overallSettlement"] is None
    a=m["receiptReturn"]; assert a["documentValueDrachmas"]==5 and a["requestedReturnOfDocument"] and a["actualReturnedDocument"] is None and a["actualPayment"] is None
    assert len(p["lane_status"])==8
    print("R200: conditional expense accumulation, unresolved residual, receipt return not money payment")


def verify_r201():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R201.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b=m["petition"],m["hearing"]
    assert a["reported_prior_years"]==b["quoted_prior_years"]==[46,49] and a["duplicate_parenthetical_clause_not_second_order"] and a["actual_delivery"] is None
    assert b["relative_year_differences"]==[49-46,51-49,51-46] and b["read_petition_copy"] and b["claimed_possession_years"]==35 and b["conditional_same_era_year51minus28"]==51-28==23 and b["chronological_era_identity"] is None
    assert sum(map(F,b["claimed_cubit_parts"]))==F(b["conditional_parts_sum"])==10 and 4*F(b["separate_quarter_share_cubits"])==F(b["conditional_whole_if_same_denominator"])==F(40,3)
    assert 3*F(1,7)==F(b["reported_horus_three_sevenths"]) and b["actual_additional_share"] is None
    assert b["recorded_decision"]["hermias_not_claim"] and b["recorded_decision"]["horus_group_retain_as_before"] and all(b[k] is None for k in ("actual_execution","actual_modern_title","actual_price"))
    assert len(p["lane_status"])==8 and a["actual_title"] is None
    print("R201: repeated petition narrative vs actual documented hearing decision, title/execution held")


def verify_r202():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R202.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    h,t=m["laterHearing"],m["transferTax"]
    assert h["year"]==54 and h["priorDecision"]["year"]==51 and h["priorDecision"]["day"]==8 and h["priorDecision"]["same_prior_decision"]
    assert h["laterPossessionClaim"]-h["priorPossessionClaim"]==h["conditional_claim_delta"]==2 and h["year"]-h["priorDecision"]["year"]==h["conditional_year_label_delta"]==3 and h["chronology_basis"] is None
    assert h["last_segment_year_labels"][1]-h["last_segment_year_labels"][0]+1==h["conditional_inclusive_count"]==29 and sum(h["defense_regnal_segments"])==h["printed_total_years"]==88
    assert h["first_reported_sellers"]==7 and h["broader_claimed_sellers"]==9 and h["actual_unique_sellers"] is None and h["other_dispute_area_aroura"]==20 and not h["other_dispute_is_same_house"]
    assert h["asserted_penalty_drachmas"]==10000 and h["actual_penalty_payment"] is None and h["recorded_decision"]["hermias_no_forced_entry"] and h["recorded_decision"]["horus_group_retain"] and h["actual_execution"] is None and h["actual_title"] is None
    assert t["documentary_deposit_verb"] and all(t[k] is None for k in ("amount","assessed_base","actual_paid_amount","linked_to_Hermias_case")) and len(p["lane_status"])==8
    print("R202: earlier decision citation, multi-regnal conditional arithmetic, new ruling and separate fragment")


def verify_r203():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R203.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    assert len(m["bankRows"])==6 and m["conditional_drachmas_per_talent"]==6000
    for r in m["bankRows"]:
        assert r["talents"]*6000+r["remainder"]==r["conditionalBase"] and F(r["reportedDuty"],r["conditionalBase"])==F(r["ratio"]) and r["actual_independent_payment"] is None
    assert [r["ratio"] for r in m["bankRows"]]==["1/20"]*4+["1/10"]*2
    a=m["registration49"]; assert a["bankDay"]-a["registrationDay"]==a["conditionalGap"]==3 and a["actual_area_entitlement"] is None
    assert m["registration50"]["day_damaged"] and m["registration50"]["actual_gap"] is None and m["earlier_contract_candidate"]["actual_unique_legal_title"] is None and m["aggregate_duty"] is None
    assert len(p["lane_status"])==8
    print("R203: six bank docket source-scoped twentieth/tenth ratios and separate date/contract scope")


def verify_r204():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R204.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d=(m[k] for k in ("petition","agreement","waiver","bank"))
    assert F(a["corrected_claim_cubits"],a["reported_whole_cubits"])==F(a["conditional_claim_fraction"])==F(7,16) and a["erased_claim_cubits"]==16
    assert b["recorded_settlement"] and b["counterparties"]==5 and b["subject"]==a["corrected_claim_cubits"] and b["original_claim_copper_talents"]==a["copper_claim_talents"]
    assert F(b["conditional_penalty_copper_talents"],b["original_claim_copper_talents"])==b["conditional_same_denomination_penalty_claim_ratio"]==4 and b["conditional_penalty_silver_drachmas"]==400
    assert all(b[k] is None for k in ("actual_breach","actual_penalty_payment","actual_sale_payment","actual_title")) and m["combined_currency_total"] is None
    assert c["year"]==45 and c["source_damaged"] and c["amount"] is None and c["actual_tax_paid"] is None
    assert d["bank_day"]-d["registration_day"]==d["conditional_gap_days"]==1 and F(d["reported_duty"],d["reported_copper_base"])==F(d["conditional_ratio"])==F(1,10) and d["base_unclear"] and d["different_counterparty_named"] and d["actual_link_to_agreement"] is None and d["actual_payment"] is None
    assert len(p["lane_status"])==8
    print("R204: corrected property share, settlement vs conditional penalties, subsequent non-claim and distinct bank docket")


def verify_r205():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R205.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    for r in m["bank_rows"]:
        assert r["talents"]*m["conditional_drachmas_per_talent"]+r["remainder"]==r["conditional_base"] and F(r["reported_duty"],r["conditional_base"])==F(r["ratio"])==F(1,20) and r["actual_payment"] is None
    a,b,c=(m[k] for k in ("translated_contract","year30","full_receipt"))
    assert F(1,2)*F(1,3)==F(a["half_of_third"]) and sum(a["line_witness_counts"])==a["stated_witness_total"]==16
    assert a["conditional_month_days"]-a["day"]+a["bank_day"]==a["conditional_elapsed_days"]==21 and a["price_acknowledged"] and a["explicit_contract_numeric_price"] is None and a["actual_cash_transfer"] is None
    assert b["bank_day"]-b["registration_day"]==b["conditional_gap"]==5 and b["actual_title"] is None
    assert c["date_supplied"] and c["full_price_acknowledged"] and c["amount"] is None and c["actual_currency"] is None and c["actual_cash_transfer"] is None and m["combined_amount"] is None
    assert len(p["lane_status"])==8
    print("R205: service-right fraction, witness count, separate bank assessment and full price acknowledgment scope")


def verify_r206():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R206.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b=m["bank_dockets"]; keys=["year","month","day","bank","banker","tax_farmer","reviewer","payer_role","talents","copper_duty"]
    assert len(keys)==m["document_identity"]["shared_bank_fields"] and tuple(a[k] for k in keys)==tuple(b[k] for k in keys)
    for r in (a,b): assert r["talents"]*6000==r["conditional_base_drachmas"] and F(r["copper_duty"],r["conditional_base_drachmas"])==F(r["ratio"])==F(1,10)
    i=m["document_identity"]; assert i["documentary_bank_key_count"]==1 and i["separate_TM_ids"] and all(i[k] is None for k in ("distinct_transactions","actual_aggregate_duty","actual_paid_amount"))
    c=m["agreement"]; assert c["conditional_month_length"]-c["day"]+c["bank_day"]==c["conditional_elapsed_days"]==49 and c["copy_age_original"]==60 and c["copy_age_normalized"]==c["full_age"]==69 and c["actual_title"] is None
    assert m["fragment"]["amount"] is None and m["unavailable"]["absence_of_transaction"] is None and m["stage"]["different_condition"] and m["stage"]["aggregate_fraction"] is None and len(p["lane_status"])==8
    print("R206: repeated bank key, editorial age correction, stage-specific rights and unavailable source controls")


def verify_r207():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R207.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    for r in m["bank_rows"]:
        assert r["year"][0]-r["year"][1]==3 and r["talents"]*6000+r["remainder"]==r["conditional_base"] and F(r["duty"],r["conditional_base"])==F(r["ratio"])==F(1,10) and r["actual_payment"] is None
    a,b,c=m["contract181"],m["year14"],m["year15_candidate"]
    assert a["conditional_month_span"]*a["conditional_days_per_month"]-a["contract_day"]+a["bank_day"]==a["conditional_elapsed_days"]==89 and a["reported_sellers"]==4 and F(a["printed_cubits"])==F(5,4) and a["actual_unique_area"] is None
    assert F(m["bank_rows"][1]["conditional_base"],m["bank_rows"][2]["conditional_base"])==b["conditional_base_ratio"]==4 and b["actual_same_property"] is None and b["actual_total_share"] is None
    assert F(m["bank_rows"][3]["conditional_base"],m["bank_rows"][0]["conditional_base"])==F(c["conditional_base_ratio"])==F(1,2) and c["earlier_bare_plot_later_house"] and c["actual_same_property"] is None and c["actual_resale_profit"] is None and m["aggregate_duty"] is None and len(p["lane_status"])==8
    print("R207: role/date dual year labels, repeated area and candidate property identity controls")


def verify_r208():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R208.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d=(m[k] for k in ("petition","seed","claim","bank"))
    assert 1-F(a["reported_claim_fraction"])==F(a["conditional_unclaimed_fraction"])==F(1,3) and a["group_supplied_parallel"] and a["actual_entitlement"] is None and a["actual_collected_amount"] is None
    assert b["sesame_area_aroura"]==20 and b["demotic_omitted"] and b["seed_mass"] is None and b["actual_delivery"] is None
    assert c["allegation_only"] and c["reported_value_copper_talents"]==10 and c["actual_loss"] is None and c["actual_payment"] is None
    assert F(d["reported_duty"],d["reported_copper_base"])==F(d["conditional_ratio"])==F(1,10) and d["base_occurrences"]==d["duty_occurrences"]==2 and d["actual_paid_amount"] is None and d["actual_title"] is None and m["aggregate_money"] is None and len(p["lane_status"])==8
    print("R208: customary claim, seed-area oath, property-loss allegation and nonduplicated bank docket")


def verify_r209():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R209.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c=(m[k] for k in ("inheritance","loan","petition_pair"))
    assert a["explicit_first"]+a["conditional_second"]==a["reported_houses"]==2 and a["actual_inheritance_title"] is None and a["actual_value"] is None
    assert F(b["wheat_principal_artabas"])-b["prior_father_wheat_debt_artabas"]==F(b["conditional_difference_artabas"])==F(17,2) and F(b["wheat_principal_artabas"])/b["prior_father_wheat_debt_artabas"]==F(b["conditional_prior_ratio"])==F(45,28)
    assert F(b["wheat_principal_artabas"])*F(b["conditional_default_market_price_factor"])==F(b["conditional_default_price_multiplier_artaba_equivalent"])==F(135,4) and b["interest_free_written"]
    assert b["conditional_month_steps"]*b["conditional_month_days"]-b["contract_day"]+b["due_day"]==b["conditional_elapsed_days"]==61 and all(b[k] is None for k in ("actual_increment_reason","actual_market_price","actual_paid_amount","actual_repayment","annual_interest_rate"))
    assert c["copy_mark"] and c["recorded_direction_against_new_charges"] and c["actual_distinct_petition_events"] is None and c["actual_collection"] is None and c["actual_execution"] is None and m["aggregate_money"] is None and len(p["lane_status"])==8
    print("R209: inheritance claim, interest-free grain obligation, conditional default and petition copy scope")


def verify_r210():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R210.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d=(m[k] for k in ("custom193","agreement_scope","reciprocal_complaints","chronology"))
    assert a["conditional_month_steps"]*a["conditional_month_days"]-a["first_day"]+a["last_day"]==a["conditional_elapsed_days"]==141 and a["year"]-a["earlier_source_year"]==a["regnal_label_gap"]==1 and a["actual_enforcement"] is None
    assert len({(r["year"],r["month"],r["day"],tuple(r["roles"])) for r in m["agreement_references"]})==b["documentary_key_count"]==1 and not b["underlying_original_contract_verified"] and b["distinct_actual_agreements"] is None and b["actual_execution"] is None
    assert c["claimantA"]==c["accusedB"] and c["claimantB"]==c["accusedA"] and c["penaltyA_copper_talents"]==c["penaltyB_copper_talents"]==30 and c["penaltyA_royal_drachmas"]==c["penaltyB_royal_silver_drachmas"]==300 and c["penaltyA_supplied"] and not c["penaltyA_silver_explicit"]
    assert all(c[k] is None for k in ("actual_violator","actual_breach","actual_penalty_paid","actual_same_claim_event","combined_currency_total")) and d["agreement_year"]-d["residence_reference_year"]==d["conditional_year_label_gap"]==11 and d["actual_regnal_conversion"] is None and len(p["lane_status"])==8
    print("R210: customary directions, common agreement key and reciprocal claims not paid penalties")


def verify_r211():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R211.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
        if s["id"]=="order": assert txt.count('<num value="250">σν</num>')==3
        if s["id"]=="offset": assert txt.count('<num value="90">ϙ</num>')==3
    a,b,c,d,e=(m[k] for k in ("attestation","annual","offset","order","cross_document"))
    assert a["attested_no_sale_in_scope"] and a["officials"]==2 and a["actual_universal_no_sale"] is None and a["actual_title"] is None
    assert b["later_day"]-b["first_day"]==b["conditional_days_elapsed"]==24
    assert b["center_remainder"]==b["side_remainder"] and b["second_hand_remainder"]==b["fourth_hand_remainder"]
    assert b["center_remainder"]-b["second_hand_remainder"]==b["conditional_center_second_gap"]==20 and b["fifth_hand_subscribed_remainder"]-b["fifth_hand_printed_total_remainder"]==b["conditional_fifth_gap"]==180 and b["actual_correct_number"] is None and b["actual_disbursement"] is None
    assert c["ship_talents"]+c["anchors_talents"]==c["printed_total_talents"]==c["expense_talents"]==90 and c["expense_mentions"]==3 and c["actual_offset"] is None and c["actual_return_receipt"] is None and c["actual_denomination"] is None
    assert d["request_copper_talents"]==d["order_copper_talents"]==d["printed_total_copper_talents"]==d["one_nominal_order_amount"]==250 and d["mentions"]==3 and d["actual_payment"] is None and d["actual_execution"] is None
    assert e["shared_nominal_250"] and e["actual_same_transaction"] is None and e["aggregate_currency"] is None and e["actual_residual"] is None and len(p["lane_status"])==8
    print("R211: scoped sale attestation, divergent appropriation endorsements, proposed offset and repeated order scope")


def verify_r212():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R212.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d=(m[k] for k in ("shortfall","anchor_order","ship_expense","cross_document"))
    assert a["earlier_registered_copper_talents"]-a["reported_remaining_copper_talents"]==a["conditional_difference"]==90 and a["bank_report_day"]-a["priest_report_day"]==a["conditional_gap_days"]==1 and a["mesore_response_day"]-a["mesore_request_day"]==a["conditional_mesore_gap"]==1
    assert a["temple_report_and_bank_record_repeat"] and a["actual_paid_amount"] is None and a["actual_same_settlement_R211"] is None
    assert b["anchor_count_in_document"]==2 and b["source_repeated_two_anchor_weight_refs"] and b["total_iron_weight_talents"]*b["stipulated_mina_per_weight_talent"]*b["market_price_drachmas_per_mina"]==b["conditional_price_drachmas"]==240000
    assert b["conditional_price_drachmas"]//b["stipulated_drachmas_per_money_talent"]==b["conditional_price_money_talents"]==b["reported_copper_order_talents"]==40 and all(b[k] is None for k in ("actual_purchased_weight","actual_payment","actual_same_settlement_R211"))
    assert c["missing_year_character"] and c["actual_year"] is None and c["reported_money_talents"]*c["conditional_drachmas_per_talent"]+c["reported_remainder"]==c["conditional_drachmas"]==220600 and c["vinegar_choes"]==30 and all(c[k] is None for k in ("actual_total_cost","actual_delivery","actual_same_settlement_R211"))
    assert d["actual_linkage"] is None and d["actual_total_disbursement"] is None and len(p["lane_status"])==8
    print("R212: reported balance, weight/money unit boundaries, duplicate and damaged chronology controls")


def verify_r213():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R213.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c=(m[k] for k in ("hill","shrine","land_pair"))
    assert sum(a["claimed_cubit_labels"])==a["reported_combined_cubits"]==8 and a["reported_combined_cubits"]*a["initial_unit_drachmas"]==a["initial_order_drachmas"]==1600
    assert a["later_bank_direction_drachmas"]-a["initial_order_drachmas"]==a["conditional_difference"]==400 and F(a["later_bank_direction_drachmas"],a["initial_order_drachmas"])==F(a["conditional_ratio"])==F(5,4)
    assert all(a[k] is None for k in ("actual_receipt","actual_title","actual_unit_area"))
    assert b["fragment_repeated_1000"] and F(b["verso_docket_drachmas"],b["claimed_value_copper_drachmas"])==F(b["nominal_ratio"])==F(1,4) and all(b[k] is None for k in ("actual_aggregate_price","actual_receipt","actual_title"))
    assert sum(map(F,c["subparcel_221"]))==F(c["reported_others_area"])==F(71,8) and c["main_area"]+F(c["reported_others_area"])==F(c["overall_area"])==F(231,8)
    assert F(c["subparcel_220_divergent_first"])+F(c["subparcel_221"][1])==F(c["conditional_divergent_sum"])==F(73,8) and F(c["conditional_divergent_sum"])-F(c["reported_others_area"])==F(c["conditional_discrepancy"])==F(1,4)
    assert [c["claimed_copper_drachmas"],c["reported_appraisal_drachmas"],c["stipulated_talent_drachmas"]*c["second_appraisal_talents"]+c["second_appraisal_remainder"],c["stipulated_talent_drachmas"]*c["bank_order_talents"]+c["bank_order_remainder"]]==c["conditional_stage_values"]==[4000,5000,7000,8000]
    assert F(c["conditional_stage_values"][-1],c["conditional_stage_values"][0])==c["conditional_order_claim_ratio"]==2 and [c["order_day"]-c["report_day"],c["endorsement_day_221"]-c["order_day"]]==c["conditional_day_gaps"]==[3,2]
    assert c["same_claimant_and_nominal_area"] and all(c[k] is None for k in ("actual_aggregate_price","actual_same_transaction","actual_title","actual_receipt","actual_rent","actual_fee")) and len(p["lane_status"])==8
    print("R213: land valuation stages, shrine docket, parallel property fraction discrepancy and title scope")


def verify_r214():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R214.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("plot","house","fish","freight","receipt"))
    assert a["damaged"] and a["reported_copper_number"]==1500 and a["amount_unit_uncertain"] and a["actual_payment"] is None and a["actual_title"] is None
    assert b["reported_width_cubits"]==3 and b["shared_well_referenced"] and all(b[k] is None for k in ("actual_length","actual_area","actual_well_share","actual_payment","actual_title"))
    assert c["revised_offer_talents"]-c["earlier_concession_talents"]==c["conditional_difference_talents"]==c["reported_deduction_talents"]==3
    u=c["stipulated_talent_drachmas"]; base=c["revised_offer_talents"]*u; extra=c["additional_minimum_talents"]*u+c["additional_remainder"]
    assert F(extra,base)==F(c["conditional_additional_ratio"])==F(1,10) and base+extra==c["reported_minimum_total_talents"]*u+c["reported_total_remainder"]==c["conditional_minimum_total_drachmas"]==165000
    assert c["conditional_difference_talents"]*u==c["conditional_previous_gap_drachmas"]==18000 and c["minimum_condition_depends_on_recovery"] and all(c[k] is None for k in ("actual_cash","actual_fishery_recovery","actual_guarantee_executed"))
    v=d["negotiated_talents"]*d["stipulated_talent_drachmas"]; assert v-d["initial_offer_copper_drachmas"]==d["conditional_difference"]==2000 and F(v,d["initial_offer_copper_drachmas"])==F(d["conditional_ratio"])==F(3,2) and d["same_nominal_talent_repeated"] and all(d[k] is None for k in ("actual_paid","actual_freight_paid","actual_delivery"))
    assert e["receipt_documentary_acknowledgment"] and e["reported_acknowledged_copper_talents"]==2 and e["repeated_total_same_amount"] and e["different_writer_at_request"] and e["reported_illiteracy_claim"] and e["actual_use_of_funds"] is None and e["actual_independent_settlement"] is None and m["actual_aggregate_money"] is None and len(p["lane_status"])==8
    print("R214: conditional concession and freight, damaged property scope and receipt acknowledgment without duplication")


def verify_r215():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R215.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e,f=(m[k] for k in ("oil_freight","joint_receipt","house_account","grain_account","tax","cross_document"))
    assert a["oil_quantity_metretes"]*a["unit_freight_drachmas"]==a["reported_copper_drachmas"]==800 and a["documentary_acknowledgment"] and a["repeat_total_mentions"]==3 and all(a[k] is None for k in ("actual_oil_delivery","actual_oil_purchase_price","actual_independent_settlement"))
    assert (b["period_last_day"]-b["period_first_day"]+1)*b["reported_daily_drachmas"]==b["reported_talents"]*b["conditional_talent_drachmas"]+b["reported_remainder"]==b["conditional_total"]==14800 and b["year_damaged"] and b["reported_person_count"]==4 and all(b[k] is None for k in ("actual_year","actual_person_shares","actual_independent_settlement"))
    assert sum(c["day8_components_drachma"])==c["day8_printed"]==11
    ob=c["conditional_obols_per_drachma"]; net=sum(c["conditional_Dionysius_gross_components"])-c["conditional_remainder_drachma"]-F(c["conditional_remainder_obols"])/ob; printed=c["printed_total_drachmas"]+F(c["printed_total_obols"])/ob
    assert net==F(c["conditional_net_drachmas"]) and printed==F(c["conditional_printed_drachmas"]) and (net-printed)*ob==c["conditional_difference_obols"]==1 and c["actual_account_reconciliation"] is None
    assert sum(map(F,d["visible_joint_allocations_artabas"]))==F(d["conditional_lower_sum"])==F(15,2) and d["reported_initial_artabas"]-d["printed_used"]==d["printed_remaining"]==2 and d["printed_used"]-F(d["conditional_lower_sum"])==F(d["conditional_visible_gap"])==F(1,2)
    assert sum(map(F,d["later_allocations"]))==F(d["printed_later_total"]) and F(d["printed_later_total"])-d["printed_remaining"]==F(d["printed_excess"])==F(1,2) and all(d[k] is None for k in ("actual_delivered_grain","actual_person_shares","actual_missing_reading"))
    assert e["reported_copper_talents"]*e["stipulated_talent_drachmas"]==e["conditional_base"]==18000 and F(e["reported_tax_drachmas"],e["conditional_base"])==F(e["conditional_ratio"])==F(1,20) and e["documentary_bank_deposit"] and all(e[k] is None for k in ("actual_full_purchase_payment","actual_title","actual_independent_settlement"))
    assert f["cash_and_grain_units_distinct"] and f["actual_aggregate_money"] is None and f["actual_related_payment"] is None and len(p["lane_status"])==8
    print("R215: freight and joint receipt, conditional household variance, grain and tax scope")


def verify_r216():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R216.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("tax175b","tax179b","tax166b","petition170b","cross_scope"))
    for x in (a,b):
        assert x["consideration_copper_talents"]*x["conditional_dr_per_talent"]==x["conditional_base"] and F(x["tax_drachmas"],x["conditional_base"])==F(x["conditional_ratio"]) and x["documentary_bank_tax_deposit"] and x["actual_title"] is None and x["actual_full_purchase_settlement"] is None
    assert a["payer"]!=a["earlier_R215_payer"] and a["same_date_bank_nominal_amount"] and a["distinct_named_payer"] and 30-a["day"]+a["registration_day"]==a["conditional_30day_gap"]==26 and a["actual_independent_transactions"] is None and a["actual_aggregate_tax"] is None
    assert F(a["conditional_ratio"])==F(1,20) and F(b["conditional_ratio"])==F(1,10) and b["actual_land_area"] is None
    assert c["consideration_talents"]*c["conditional_dr_per_talent"]+c["consideration_remainder"]==c["conditional_base"]==10000 and F(c["tax_drachmas"],c["conditional_base"])==F(c["conditional_ratio"])==F(1,20) and c["duplicate_marked"] and c["area_unit_uncertain"] and all(c[k] is None for k in ("actual_distinct_transactions","actual_paid_consideration","actual_title"))
    assert F(d["claimed_share_cubit_labels"],d["claimed_ancestral_house_cubit_labels"])==F(d["conditional_fraction"])==F(7,16) and 1-F(d["conditional_fraction"])==F(d["conditional_complement"])==F(9,16) and d["requested_compensation_copper_talents"]==5 and d["petition_allegation_only"] and all(d[k] is None for k in ("actual_title","actual_claim_granted","actual_paid_compensation"))
    assert e["different_tax_rates_not_interchangeable"] and e["actual_total_tax"] is None and len(p["lane_status"])==8
    print("R216: distinct payer, tenth/twentieth duty, duplicate and petition scope")


def verify_r217():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R217.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("house223b","templerevenue","jurisdiction","revenue_register","cross_scope"))
    assert a["reported_two_parts"] and a["reported_three_cubit_label"] and a["same_neighbor_names_as223a"]==2 and all(a[k] is None for k in ("actual_same_property","actual_area","actual_payment","actual_title"))
    assert b["royal_instruction"] and b["day_damaged"] and b["order_to_preserve_and_restore"] and len(b["revenue_classes"])==4 and all(b[k] is None for k in ("actual_amount","actual_collection","actual_execution","actual_causal_religious_effect"))
    assert c["complaints_against_finance_subordinates_referred_to_dioiketes"] and c["editorial_variant_retained"] and all(c[k] is None for k in ("actual_case_count","actual_adjudication","actual_financial_settlement"))
    t=d["stipulated_drachmas_talent"]; o=d["stipulated_obols_drachma"]
    v=d["lycia_revenue_increase_talents"]*t+d["lycia_remainder"]+F(d["lycia_obols"],o)
    assert v==F(d["conditional_increase_drachmas"])==F(111938,3) and v*o==d["conditional_increase_obols"]==223876
    assert d["customs_shortfall_talents"]*t+d["customs_shortfall_remainder"]==d["conditional_customs_shortfall_drachmas"]==13366
    assert d["purple_annual_silver_talent"]*t+d["purple_annual_remainder"]==d["conditional_purple_annual_drachmas"]==7800 and d["purple_lease_years"]*d["conditional_purple_annual_drachmas"]==d["conditional_five_year_nominal"]==39000
    assert all(d[k] is None for k in ("actual_first_relationship","actual_collection","actual_cross_category_total","actual_realized_lease_receipts")) and e["royal_orders_distinct_from_actual_enforcement"] and e["actual_aggregate_money"] is None and len(p["lane_status"])==8
    print("R217: property fragment and revenue instructions, jurisdiction and non-combinable fiscal categories")

def verify_r218():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R218.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("pledges","royal_direction","measured_ack","cross_scope","missing_text_control"))
    assert sum(a["menches_pulse_parts"])==a["menches_pulse_total"]==50 and sum(a["dorion_pulse_parts"])==a["dorion_pulse_total"]==10
    assert a["menches_wheat"]+a["menches_pulse_total"]==a["menches_total"]==100 and a["dorion_wheat"]+a["dorion_pulse_total"]==a["dorion_total"]==60
    assert a["menches_wheat"]+a["dorion_wheat"]==a["conditional_pledge_wheat_sum"]==100 and 50+10==a["conditional_pledge_pulse_sum"]==60 and a["dorion_omitted_numeral_restored"] and a["actual_delivery"] is None
    assert b["annual_wheat_artabas"]/b["arouras"]==b["conditional_artabas_per_aroura"]==5 and b["private_shortfall_obligation"] and b["actual_yield"] is None and b["actual_royal_delivery"] is None
    assert sum(c["documentary_pulse_parts"])==c["documentary_pulse_total"]==61 and c["documentary_wheat"]+61==c["documentary_grain_sum"]==161 and c["restored_pulse_entries"]
    assert 2*c["future_annual_wheat"]==c["conditional_default_double"]==100 and c["future_annual_wheat"]*c["conditional_copper_per_artaba"]==c["conditional_full50_price_copper"]==100000
    assert c["actual_future_delivery"] is None and c["actual_collection"] is None
    prior=[x+y for x,y in zip(a["menches_pulse_parts"],[0,3,3,3,1,0])]
    assert [x-y for x,y in zip(c["documentary_pulse_parts"],prior)]==d["conditional_part_differences"]==[0,0,0,1,0,0]
    assert c["documentary_wheat"]-a["conditional_pledge_wheat_sum"]==d["conditional_wheat_difference"]==0 and 61-60==d["conditional_pulse_difference"]==1
    assert d["different_roles_and_restoration"] and all(d[k] is None for k in ("actual_same_transaction","actual_explanation_of_difference","actual_aggregate_grain"))
    assert e["exact_metadata_records"]==2 and e["edition_text_available"]==0 and e["actual_absence_of_historical_documents"] is None and len(p["lane_status"])==8
    print("R218: distinct pledges, measured acknowledgment, nominal future obligation and text-absent metadata")

def verify_r219():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R219.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e,f=(m[k] for k in ("property_inventory","administrative_context","silver_report","dues_17","dues_18","cross_scope"))
    assert F(a["copper_talent_value_label"])/F(a["source_fraction"])==a["conditional_if_share_valued_whole_talents"]==6 and F(a["copper_talent_value_label"])*F(a["source_fraction"])==F(a["conditional_if_whole_valued_share_talents"])==F(1,6)
    assert a["reported_property_boundary"] and all(a[k] is None for k in ("actual_valuation_scope","actual_title","actual_transfer","actual_payment","actual_case_outcome"))
    assert b["source_reviewed"] and b["financial_values_extracted"]==0 and b["actual_financial_claim"] is None
    assert c["silver_drachmas_label"]==8 and c["recto_reprinted_elsewhere"] and c["damaged_role"] and c["editorial_variant"] and all(c[k] is None for k in ("actual_payer","actual_payment","actual_settlement"))
    assert d["reported_visit_days"][1]-d["reported_visit_days"][0]==d["conditional_visit_interval_days"]==1 and d["reported_visit_days"][0]-d["letter_day_unclear"]==d["conditional_notice_interval_days"]==4
    assert d["expenses_warning"] and all(d[k] is None for k in ("actual_due_amount","actual_cost","actual_collection"))
    assert e["letter_month_day_damaged"] and e["dues_to_official_and_cultivators"] and e["actual_due_amount"] is None and e["actual_collection"] is None
    assert f["same_named_administration_not_same_obligation"] and f["mixed_copper_silver_units_not_combined"] and f["actual_aggregate"] is None and f["actual_same_due_or_case"] is None and len(p["lane_status"])==8
    print("R219: property share and value alternatives, damaged silver label, dues instruction vs actual collection")

def verify_r220():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R220.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("additional_grain","accounts_direction","seed_dispute","complaint","cross_scope"))
    assert a["grain_additional_artabas"]==1000 and a["reported_day_clerks"]-a["letter_day"]==a["conditional_day_gap"]==6 and all(a[k] is None for k in ("prior_grain_quantity","separate_silver_amount","actual_total_grain","actual_delivery","actual_silver_payment"))
    assert b["conditional_accounts_requested"] and b["reported_instruction"] and b["actual_accounts_amount"] is None and b["actual_submission"] is None
    assert c["current_day"]-c["prior_day"]==c["conditional_gap_days"]==1 and c["prior_refusal_reported"] and c["oath_reported"] and all(c[k] is None for k in ("actual_quantity","actual_return","actual_religious_effect"))
    assert d["reported_claim"] and d["remedial_direction"] and all(d[k] is None for k in ("actual_wrongdoing","actual_value","actual_remedy"))
    assert e["unavailable_tm"]==3657 and e["unavailable_is_not_absence"] and e["actual_grain_aggregate"] is None and e["actual_same_transaction"] is None and len(p["lane_status"])==8
    print("R220: additional grain and separate money, accounts direction and seed complaint scope")

def verify_r221():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R221.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
        if s["id"]=="land24": assert txt.split("<text>",1)[1].count('<num value="24"')==10
        if s["id"]=="land_fraction": assert txt.split("<text>",1)[1].count('<num value="34"')==3
    a,b,c,d,e,f=(m[k] for k in ("fiscal_staff","land24","land_fraction","oil_claim15","oil_claim10","cross_scope"))
    assert sum(map(F,a["erased_number_components"]))==F(a["conditional_erased_number"])==F(1937,12) and a["erased_not_active"] and a["staff_conflict_reported"] and a["actual_erased_quantity_scope"] is None and a["actual_revenue"] is None and a["actual_execution"] is None
    assert b["reported_area"]==24 and b["area_tokens"]+b["date_token24"]==10 and max(b["year2_tybis"])-min(b["year2_tybis"])==b["conditional_copy_chain_span_days"]==5 and b["reported_registry_lag"] and all(b[k] is None for k in ("actual_distinct_transfers","actual_title","actual_price"))
    assert sum(map(F,c["reported_components"]))==F(c["conditional_area"])==F(1091,32) and c["repeated_printed_amount"]==3 and c["reported_registry_lag"] and all(c[k] is None for k in ("actual_distinct_transfers","actual_title","actual_price"))
    assert d["forwarding_day"]-d["complaint_event_day"]==d["conditional_lag_days"]==3 and d["copper_talents_claimed"]-e["copper_talents_claimed"]==f["conditional_claim_label_difference"]==5 and all(x[k] is None for x in (d,e) for k in ("actual_damage","actual_payment"))
    assert f["separate_claims_same_lessee"] and f["actual_aggregate_paid"] is None and f["actual_linked_claims"] is None and len(f["unavailable_pinned_tm"])==11 and f["absence_not_established"] and len(p["lane_status"])==8
    print("R221: copy chain repeated area, erased numeral, separate oil claims")

def verify_r222():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R222.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("concession_custom","lease_complaint","property_claim700","property_claim_fraction","cross_scope"))
    assert a["receipt_endorsement_Tybi_day"]-a["order_Tybi_day"]==a["conditional_day_gap"]==2 and a["beer_and_natron_concession"] and a["actual_tax_amount"] is None and a["actual_execution"] is None
    x=b["alleged_agreed_wheat_artabas"]; y=b["alleged_recorded_artabas"]; n=b["land_arouras"]
    assert x-y==b["conditional_rent_gap"]==6 and F(x,n)==b["conditional_agreed_per_aroura"]==6 and F(y,n)==b["conditional_recorded_per_aroura"]==5 and F(x-y,x)==F(b["conditional_gap_pct"])==F(1,6)
    assert b["alleged_false_advance_artabas"]==6 and all(b[k] is None for k in ("actual_advance","actual_paid_rent","actual_wrongdoing"))
    assert c["copper_drachmas_label"]==700 and c["listed_doors"]==2 and c["other_objects_unpriced"]
    assert d["garment_talent"]*d["stipulated_drachmas_per_talent"]+d["garment_drachmas_remainder"]==d["conditional_first_garment_value"]==10000 and d["conditional_first_garment_value"]+d["second_garment_value"]+d["vessel_content_cash"]==d["conditional_claim_value_total"]==15600 and d["edited_currency_labels"]
    assert all(x[k] is None for x in (c,d) for k in ("actual_cash_loss","actual_recovery")) and e["same_date_different_claimants"] and e["conditional_no_join"] and e["actual_shared_incident_scope"] is None and e["actual_aggregate_claims"] is None and e["not_absence"] and len(p["lane_status"])==8
    print("R222: concession order, disputed lease and distinct property claim valuations")

def verify_r223():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R223.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e,f=(m[k] for k in ("property200","grain_pledge","flood_claim","irrigation_claim","sacred_flock","cross_scope"))
    assert a["year"]==4 and a["day"]==8 and a["copper_drachmas_label"]==200 and a["fragment_damaged"] and a["actual_cash_loss"] is None and a["actual_recovery"] is None
    assert F(b["additional_purchase_label_artabas"],b["pledged_royal_wheat_artabas"])==F(b["conditional_purchase_to_pledge_frac"])==F(4,75) and b["reported_delivery_obstruction"] and all(b[k] is None for k in ("actual_delivery","actual_purchase","actual_aggregate_delivered"))
    assert F(c["claimed_loss_artabas"])/F(c["reported_area"])==F(c["conditional_claim_artabas_per_aroura"])==F(80,9) and c["actual_loss"] is None and c["actual_recovery"] is None
    n=d["end_regnal_year"]-d["start_regnal_year"]+1
    assert n==d["conditional_year_count"]==5 and n*d["annual_claim_grain_artabas"]==d["printed_total_grain_artabas"]==150 and n*d["annual_claim_copper_talents"]==d["printed_total_copper_talents"]==15 and d["repeated_remedy_request"] and all(d[k] is None for k in ("actual_loss","actual_paid","actual_restored_irrigation"))
    assert e["reported_sacred_sheep"]==e["repeated_flock_count"]==40 and F(e["uncertain_subgroup_label"],e["reported_sacred_sheep"])==F(e["conditional_subgroup_fraction"])==F(3,10) and all(e[k] is None for k in ("actual_flock_recovered","actual_subgroup_identity","actual_seizure"))
    assert f["same_date_property_claim_context_R222"] and f["actual_same_incident"] is None and f["actual_aggregate"] is None and len(p["lane_status"])==8
    print("R223: distinct grain obligations, irrigation claims and uncertain flock subgroup")

def verify_r224():
    from urllib.request import urlopen
    from urllib.error import HTTPError,URLError
    from time import sleep
    from fractions import Fraction as F
    import hashlib
    p=json.loads((DATA / "LM-HIST-REL-R224.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e,f=(m[k] for k in ("received_and_requested","pledge_release","land_register","allocation_fragments","sacred_register_crosswalk","cross_scope"))
    assert a["documentary_received_artaba_label"]==1 and a["requested_lentil_artabas"]+a["requested_fenugreek_artabas"]==a["conditional_requested_quantity_sum"]==4 and all(a[k] is None for k in ("received_item_identity","actual_requested_delivery","actual_combined_quantity"))
    assert b["claimed_wheat_per_person_artabas"]==2 and b["release_and_return_instruction"] and b["sacred_animal_provision_role"] and all(b[k] is None for k in ("actual_number_persons","actual_total_wheat","actual_release"))
    assert sum(map(F,c["village_area_components"]))-sum(map(F,c["garden_area_components"]))==F(c["village_remaining"])==F(139,2)
    assert F(283,2)+130==F(c["primary_sacred_total"])==F(543,2) and F(c["primary_sacred_total"])+sum(map(F,c["secondary_sacred_components"]))==F(c["sacred_total"])==F(2335,8)
    assert F(c["sacred_sown_restored"])==F(1203,8) and F(c["land_category_label"])==F(1091,32) and c["prior_R221_matching_area_not_identity"] and c["actual_title"] is None and c["actual_payment"] is None
    assert sum(d["portion_labels"])==d["reported_total"]==50 and sum(d["other_portion_labels"])==sum(d["other_seed_status"])==d["other_total"]==40 and d["actual_distinct_allocations"] is None and d["actual_executed"] is None
    assert sum(e["components_year41_42"])==e["conditional_total130"]==130 and F(e["primary_total"])==F(c["primary_sacred_total"]) and F(e["sacred_total"])==F(c["sacred_total"]) and e["wet_dry_source_difference"] and e["actual_same_plot"] is None and e["actual_independent_confirmation"] is None
    assert f["same_label_34_3_32_not_title"] and f["actual_aggregate"] is None and len(p["lane_status"])==8
    print("R224: received versus requested goods and overlapping restored land-register categories")


def verify_r225():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError, URLError
    from time import sleep
    import hashlib, json
    from pathlib import Path
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R225.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e=(m[k] for k in ("sacred_crop","sacred_split","rent_return","estimated_rent","cross_scope"))
    assert sum(map(F,a["holder_components"]))==F(a["primary_sacred_arouras"])==F(283,2)
    assert sum(a["dedicated_year_components"])==a["reported_dedicated_arouras"]==130
    assert sum(a["seed_crop_labels"])==a["seed_sum"]==125 and a["printed_seed_sum"]-a["seed_sum"]==a["conditional_missing_difference"]==5
    assert sum(a["other_seed_labels"])-a["other_printed_seed_sum"]==a["other_literal_difference"]==1
    assert F(b["restored_total"])-b["restored_abandoned_vineyard"]-F(b["restored_rainfed_grain_area"])==F(b["literal_residual"])==F(1,4)
    assert sum(map(F,c["added_area_components"]))==c["added_area"]==78 and sum(map(F,c["added_rent_components"]))==F(c["added_rent"])==F(813,4)
    assert F(c["year49_area"])+c["added_area"]==F(c["printed_total_area"]) and F(c["year49_rent"])+F(c["added_rent"])==F(c["printed_total_rent"])
    assert c["year50_deduction_repeats_added"] and c["reallocation_people"]*F(c["area_per_person"])==F(c["printed_allocated_area"])==F(91,2)
    assert F(c["printed_allocated_area"])*F(c["rate_artabas_per_aroura"])==F(c["literal_rate_product"]) and F(c["literal_rate_product"])-F(c["printed_allocated_rent"])==F(c["literal_difference"])==F(1,24)
    assert F(c["year49_area"])-F(c["printed_allocated_area"])==F(c["printed_remaining_area"]) and F(c["year49_rent"])-F(c["printed_allocated_rent"])==F(c["printed_remaining_rent"])
    assert sum(d["seed_components"])==d["printed_seed"]==45 and d["estimated_surplus"]-d["printed_seed"]==d["remaining_rent_label"]==sum(map(F,d["offset_components"]))
    fixed=sum(F(d[k]) for k in ("barley_wheat_equivalent","olyra_wheat_equivalent","copper_label"))
    assert fixed+F(d["first_wheat_label"])==F(d["first_literal_sum"]) and fixed+F(d["second_wheat_label"])==F(d["second_literal_sum"])
    assert F(d["first_literal_sum"])-F(d["repeated_total_label"])==d["first_difference"]==9 and F(d["second_literal_sum"])-F(d["repeated_total_label"])==d["second_difference"]==11
    assert all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_")) and e["repeated_dedicated_130_prior_R224"] and len(p["lane_status"])==8
    print("R225: sacred crop mismatches, repeated rent deductions and conditional unit controls")


def verify_r226():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError, URLError
    from time import sleep
    import hashlib, json
    from pathlib import Path
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R226.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,e=(m[k] for k in ("assessment68","assessment69","adjustment70","cross_scope"))
    assert F(a["year53_restored_area"])+a["area_added_restored"]==F(a["subtotal_area"])
    assert F(a["year53_estimated_rent"])+F(a["rent_added"])==F(a["subtotal_rent"]) and F(a["prior_R225_rent"])-F(a["year53_estimated_rent"])==F(799,4)
    assert sum(a["second_area_components"])==a["second_area"]==43 and sum(a["second_rent_components"])==a["second_rent"]==67
    assert F(a["subtotal_area"])+a["second_area"]==F(a["final_area"]) and F(a["subtotal_rent"])+a["second_rent"]==F(a["final_rent"])
    assert sum(map(F,b["wheat_area_components"]))==F(b["wheat_component_area"]) and sum(map(F,b["wheat_rent_components"]))==F(b["wheat_component_rent"])
    assert F(b["wheat_component_area"])-b["wheat_printed_area"]==F(b["area_discrepancy"])==F(47,4) and F(b["wheat_component_rent"])-b["wheat_printed_rent"]==F(b["rent_discrepancy"])==F(225,4)
    assert sum(map(F,b["barley_area_components"]))==b["barley_area"]==91 and sum(map(F,b["barley_rent_components"]))==F(b["barley_rent"])
    assert sum(map(F,b["lentils_area_components"]))==F(b["lentils_area"]) and sum(map(F,b["lentils_rent_components"]))==F(b["lentils_component_rent"])
    assert F(b["lentils_component_rent"])-F(b["lentils_printed_rent"])==F(b["lentils_discrepancy"])==F(1,4)
    assert 34*F(9,2)-b["printed_34_rent"]==10 and F(b["printed_37half_rent"])-F(75,2)*3==10
    assert sum(map(F,c["wheat_rent_components"]))==F(c["wheat_rent_sum"]) and sum(map(F,c["seed_components"]))==F(c["seed_total"])
    assert c["surplus_base"]-F(c["seed_total"])==F(c["erased_remaining_rent"])==F(c["conditional_790_minus_seed"])==F(c["printed_prior_total"])
    assert sum(map(F,c["prior_offset_components"]))==F(c["printed_prior_total"]) and F(c["erased_remaining_rent"])-F(c["above_replacement_rent"])==c["difference"]==25
    assert all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_")) and e["source_restorations_retained"] and len(p["lane_status"])==8
    print("R226: restored rent, nonreconciling rows and prior versus supra-line correction")


def verify_r227():
    from fractions import Fraction as F
    from urllib.request import urlopen
    from urllib.error import HTTPError, URLError
    from time import sleep
    import hashlib, json
    from pathlib import Path
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R227.json").read_text(encoding="utf-8")); m=p["model"]
    for s in p["sources"]:
        for i in range(4):
            try:
                with urlopen(s["raw_url"],timeout=20) as response: raw=response.read()
                break
            except (HTTPError,URLError,TimeoutError):
                if i==3: raise
                sleep(2**i)
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()==s["blob"]
        txt=raw.decode("utf-8"); a=next(x for x in p["source_anchors"] if x["source"]==s["id"])
        assert "Creative Commons Attribution 3.0 License" in " ".join(txt.split()) and all(t in txt for t in a["tokens"])
    a,b,c,d,e,f=(m[k] for k in ("rent_transfer73","residual74","undertaking75","revenue77","oath78","cross_scope"))
    assert a["area_components"][0]*F(a["rates_first_two"][0])==a["regularized_first_label"]==100 and a["area_components"][1]*F(a["rates_first_two"][1])==a["second_label"]==25
    assert a["regularized_first_label"]+a["second_label"]==a["printed_subtotal"]==125 and a["printed_subtotal"]+sum(a["other_rent_labels"])==a["printed_total_rent"]==215
    assert a["original_first_label"]+a["second_label"]+sum(a["other_rent_labels"])==a["conditional_original_sum"]==240 and sum(a["area_components"])==a["printed_area"]==50
    assert sum(map(F,b["area_components"]))==F(b["area_component_sum"]) and sum(map(F,b["rent_components"]))==F(b["rent_component_sum"])
    assert F(b["area_component_sum"])-F(b["printed_area"])==F(b["area_discrepancy"])==F(1,8) and F(b["rent_component_sum"])-F(b["printed_rent"])==F(b["rent_discrepancy"])==F(35,48)
    assert sum(map(F,b["deduct_area_components"]))==b["deduct_area"]==15 and F(b["printed_area"])-b["deduct_area"]==F(b["remaining_area"]) and F(b["printed_rent"])-b["deduct_prior_rent"]==F(b["remaining_rent"])
    assert sum(c["resident_area_labels"])==c["resident_subtotal"]==69 and c["resident_subtotal"]+c["other_area"]==c["undertaking_total_area"]==c["undertaking_total_artabas"]==93 and c["separate_loan_wheat_artabas"]==120
    assert F(d["grain_label_unclear"])/F(d["area"])==F(d["conditional_artabas_per_aroura"])==F(40,33) and e["reported_area"]-F(e["reported_sown_area"])-F(e["reported_remainder"])==e["conditional_unclassified_area"]==11
    assert e["sworn_report"] and f["same_label16half_not_identity"] and all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_")) and len(p["lane_status"])==8
    print("R227: regularized rent, residual mismatch, undertaking and oath boundaries")


def verify_r228():
    from fractions import Fraction as F
    from pathlib import Path
    import json
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R228.json").read_text(encoding="utf-8")); m=p["model"]
    assert p["task"].startswith("CORE:Love-Money-AI-GPTs") and len(p["sources"])==4
    assert all(s["url"].startswith("https://") and s["locator"] and s["rights"] and not s["source_bytes_verified"] for s in p["sources"])
    a,b,c,d=(m[k] for k in ("us1833","us1856","gb1855","synthetic_comparison"))
    assert a["sale_rate_tical_per_fathom"]==1700 and a["specie_purchase_rate_tical_per_fathom"]==1500 and a["residual_discharge_and_personal_punishment_bar"]
    assert d["breadth_fathom"]*a["sale_rate_tical_per_fathom"]==d["old_selling_duty_tical"]==8500 and d["breadth_fathom"]*a["specie_purchase_rate_tical_per_fathom"]==d["old_purchase_only_duty_tical"]==7500
    assert d["old_selling_duty_tical"]-d["old_purchase_only_duty_tical"]==d["old_gap_tical"]==1000 and F(a["sale_rate_tical_per_fathom"],a["specie_purchase_rate_tical_per_fathom"])==F(d["old_rate_ratio"])==F(17,15)
    rate=F(b["import_value_rate"]); assert rate==F(c["import_value_rate"])==F(3,100) and d["assumed_import_value_tical"]*rate==d["new_import_duty_tical"]==3000
    assert F(d["old_selling_duty_tical"])/rate==F(d["conditional_equal_old_sell_import_value_tical"]) and F(d["old_purchase_only_duty_tical"])/rate==d["conditional_equal_old_purchase_import_value_tical"]
    assert b["joint_valuation_assessment_max_each"]==c["joint_valuation_assessment_max_each"]==2 and 2*b["joint_valuation_assessment_max_each"]==b["joint_panel_limit_total"]==4
    assert b["one_export_impost"] and c["one_export_impost"] and b["master_service_consent_restriction"] and c["master_service_consent_restriction"] and b["worship_site_consent"] and c["worship_site_consent"]
    assert b["scarcity_export_notice_days"]==30 and c["scarcity_notice_days_in_transcribed_article"] is None
    assert all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_")) and len(p["lane_status"])==8
    print("R228: historic trade, debt and religious scope, independent arithmetic only; no source-byte or peace efficacy claim")


def verify_r229():
    from pathlib import Path
    from fractions import Fraction as F
    import json
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R229.json").read_text(encoding="utf-8")); m=p["model"]
    assert p["task"].startswith("CORE:Love-Money-AI-GPTs") and len(p["sources"])==3 and all(s["url"].startswith("https://") and s["locator"] and s["rights"] and not s["source_bytes_verified"] for s in p["sources"])
    a,b,c,d=(m[k] for k in ("jp1857","jp1858","museum","arithmetic"))
    assert a["same_metal_weight_exchange"] and a["recoinage_allowance_pct"]==6 and b["government_no_discount_period_years_per_harbor"]==1 and b["government_no_discount_pct"]==0
    assert F(d["hypothetical_value_units"]*a["recoinage_allowance_pct"],100)==d["old_recoinage_allowance_units"]==6 and F(d["hypothetical_value_units"]*b["government_no_discount_pct"],100)==d["new_transition_allowance_units"]==0
    assert a["recoinage_allowance_pct"]-b["government_no_discount_pct"]==d["nominal_fee_difference_pp"]==6
    assert F(c["later_exchange_mexican_dollar_ichibu"],c["treaty_1854_mexican_dollar_ichibu"])==d["exchange_label_ratio"]==3
    assert F(c["overseas_silver_for_gram_gold_approx"],c["domestic_silver_for_gram_gold_approx"])==d["approx_parity_ratio"]==3 and F(c["manen_gold_fineness_relative_1860"])==F(1,3)
    assert c["museum_illustration_initial_mexican"]*c["later_exchange_mexican_dollar_ichibu"]==c["museum_illustration_intermediate_ichibu"] and F(c["museum_illustration_final_mexican"],c["museum_illustration_initial_mexican"])==d["museum_example_gross_ratio"]==3 and c["museum_illustration_final_mexican"]-c["museum_illustration_initial_mexican"]==d["museum_example_gross_difference"]==8
    assert b["reciprocal_creditor_court_access"] and b["governments_not_guarantors_private_debt"] and b["religious_worship_and_no_insult_clause"] and all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_"))
    assert len(p["lane_status"])==8
    print("R229: Japanese treaty weight, historical parity and source-local religious/court scope; no actual peace or finance claim")


def verify_r230():
    from pathlib import Path
    from fractions import Fraction as F
    import json
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R230.json").read_text(encoding="utf-8")); m=p["model"]
    assert p["task"].startswith("CORE:Love-Money-AI-GPTs") and len(p["sources"])==2 and all(s["url"].startswith("https://") and s["locator"] and s["rights"] and not s["source_bytes_verified"] for s in p["sources"])
    a,b,c,d=(m[k] for k in ("original","schedule","illustrative","final_act"))
    assert a["subscription_equals_quota"] and a["minimum_rule"]=="smaller" and a["minimum_gold_quota_pct"]==25 and a["minimum_gold_net_reserves_pct"]==10 and a["balance_own_currency"]
    assert a["base_votes"]==250 and a["quota_per_additional_vote_USD"]==100000 and all(a["base_votes"]+r["quota_million"]*1000000//a["quota_per_additional_vote_USD"]==r["formula_votes"] for r in b["subset"])
    assert sum(r["quota_million"] for r in b["subset"])==b["quota_total_selected_million"]==5007 and sum(r["formula_votes"] for r in b["subset"])==b["votes_total_selected"]==51570
    assert F(b["subset"][0]["quota_million"],b["subset"][-1]["quota_million"])==b["largest_smallest_quota_ratio"] and F(b["subset"][0]["formula_votes"],b["subset"][-1]["formula_votes"])==F(b["largest_smallest_formula_votes_ratio"])
    assert F(b["subset"][0]["quota_million"],b["quota_total_selected_million"])==F(b["largest_quota_share_selected"]) and F(b["subset"][0]["formula_votes"],b["votes_total_selected"])==F(b["largest_votes_share_selected"])
    assert [min(F(c["quota_units"]*25,100),F(r*10,100)) for r in c["net_reserve_cases"]]==c["minimum_gold_cases"] and [c["quota_units"]-x for x in c["minimum_gold_cases"]]==c["balance_at_minimum"]
    assert [F(c["parity_quote"]*(100-a["spot_parity_band_pct"]),100),F(c["parity_quote"]*(100+a["spot_parity_band_pct"]),100)]==c["spot_band_illustration"]
    assert F(c["hypothetical_purchase"])*F(a["service_charge_pct"])/100==F(c["uniform_charge_at_default"])
    assert [F(c["hypothetical_purchase"])*F(a["service_min_pct"])/100,F(c["hypothetical_purchase"])*a["service_max_pct"]/100]==c["range_charge_at_min_max"]
    assert a["not_relief_or_reconstruction"] and d["fund_alone_insufficient"] and b["denmark_initial_quota_not_specified"] and all(v is None for block in m.values() for k,v in block.items() if k.startswith("actual_"))
    assert len(p["lane_status"])==8
    print("R230: original Bretton Woods quota, voting and cash boundaries, no current law/actual peace claim")

def verify_r231():
    from fractions import Fraction
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R231.json").read_text()); m=p["model"]; a=m["allocation"]; b=m["adopted"]; t=m["transfers"]
    assert b["base_rates_tenths_pct"]==[175,150,150] and a["actual_rates_tenths_pct"]==[168,107,106] and a["recipients"]==[104,109,112]
    assert a["depositors_1969"]-a["recipients"][0]==1 and a["china_opt_out_1970"]
    assert round(Fraction(175*20000,20872))==168
    assert a["actual_annual_sdr"][0]+a["actual_annual_sdr"][1]==a["holdings_1971"] and sum(a["actual_annual_sdr"])==a["holdings_1972"]==a["total_annual_sdr"]==a["participants_1972"]+a["general_account_1972"]
    assert b["approx_plan_sdr"]-a["total_annual_sdr"]==a["approx_plan_minus_actual"]
    assert Fraction(a["depositing_quota_million"]*1000000*168,1000)==a["all_depositor_quota_times_rounded_rate_sdr"] and a["all_depositor_quota_times_rounded_rate_sdr"]-a["actual_annual_sdr"][0]==a["conditional_difference"]
    assert Fraction(t["us_million"]+t["uk_million"],t["fy1971_72_million"])==Fraction(t["conditional_combined_share"]) and round(100*Fraction(t["conditional_combined_share"]))==t["reported_share_pct_approx"]
    assert all(v is None for v in m["scope"].values()) and t["actual_world_peace"] is None and a["recipient_quota_actual_unrounded"] is None and len(p["lane_status"])==8
    print("R231: historic SDR quota eligibility, exact allocation-stock bridge and transfer scope; no current/peace claim")

def verify_r232():
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R232.json").read_text()); m=p["model"]; x=m["compensation"]; a=x["dec1952"]; b=x["mar1954"]; s=m["settlement"]; c=s["creditors"]; d=s["debtors"]; q=m["quota"]
    assert a["gross"]-a["total_offset"]==a["net"] and b["total_offset"]-b["monthly_offset"]-b["cumulative_offset"]==x["component_residual"] and b["net"]-(b["gross"]-b["total_offset"])==x["net_residual"]
    assert [b[k]-a[k] for k in ("gross","total_offset","net")]==[x["extra_gross"],x["extra_total_offset"],x["extra_net"]]
    assert b["net"]+x["interest_uplift_reported"]==x["including_interest_debtors"] and x["including_interest_debtors"]-x["including_interest_creditors"]==1
    assert c["net"]+c["ante_quota_adjustment"]+c["june1952_adjustment"]==c["accounting"] and d["net"]+d["ante_quota_adjustment"]==d["accounting"]
    for row in (c,d): assert row["accounting"]-sum(row[k] for k in ("within_credit","within_gold","outside_credit","outside_gold"))==row["component_residual"]
    assert c["accounting"]-d["accounting"]==s["accounting_gap"] and q["belgium_peak_used"]*100==q["belgium_previous_limit"]*4 and q["execution_of_full_limits"] is None and q["germany_limit_after_300_provisional_unspecified"]
    assert all(v is None for v in m["limits"].values()) and len(p["lane_status"])==8
    print("R232: historical EPU gross/offset/settlement residuals and extensions, no present authority or peace claim")

def verify_r233():
    from fractions import Fraction
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R233.json").read_text()); m=p["model"]; t=m["gross_reported_transactions"]; v=t["values"]; q=m["fixture"]
    assert v[1]-v[0]==t["difference_1976_77"] and v[2]-v[1]==t["difference_1977_78"] and v[4]-v[2]==t["difference_1978_80"] and v[3] is t["actual_1979"] is None
    assert Fraction(v[1],v[0])==Fraction(t["comparison_1977_1976_ratio"]) and Fraction(v[4],v[0])==Fraction(t["comparison_1980_1976_ratio"])
    assert m["historical_institution"]["early_members"]==6 and m["historical_institution"]["reported_1978_members"]==7 and m["historical_institution"]["historical_AMU_per_SDR"]==1 and m["historical_institution"]["actual_current_unit"] is None
    x,y,z=q["gross"]; assert [z-x,x-y,y-z]==q["net_positions"] and sum(q["net_positions"])==0 and sum(q["gross"])==q["gross_total"] and sum(n for n in q["net_positions"] if n>0)==q["positive_net_total"] and q["gross_total"]-q["positive_net_total"]==q["conditional_difference"]
    assert all(v is None for v in m["limits"].values()) and all(t[k] is None for k in ("observed_net_settlement","observed_fx_saved","observed_payment_cost")) and len(p["lane_status"])==8
    print("R233 historical ACU scope and reported volume, no net saving or causal peace")

def verify_r234():
    from fractions import Fraction
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R234.json").read_text()); m=p["model"]; e=m["exact_2002_USD_cents"]; t=m["reported_million_USD"]; x=t["year_2002"]; y=t["total_1966_2002"]; z=t["year_1986"]
    assert e["primary_closing"]+e["advance"]==e["adjusted_gross"] and round(100*Fraction(e["advance"],e["adjusted_gross"]),1)==57.0
    assert round(x["gross"]-x["transferred"],1)==x["conditional_difference"] and round(100*(x["gross"]-x["transferred"])/x["gross"],1)==x["reported_compensation_pct"]
    assert round(x["illustrative_potential_saved_million"]-x["conditional_difference"],1)==x["conditional_potential_additional_million"] and round(100*x["gross"]/x["estimated_imports"],1)==x["reported_trade_coverage_pct"]
    assert round(y["gross"]-y["transferred"],1)==y["conditional_difference"] and round(100*(y["gross"]-y["transferred"])/y["gross"],1)==y["reported_saving_pct"] and round(100*(z["gross"]-z["transferred"])/z["gross"])==z["reported_compensation_pct"]
    assert m["institution"]["period_months"]==4 and m["institution"]["liquidity_support_separate"] and e["actual_receiver_availability"] is None and all(v is None for v in m["limits"].values()) and len(p["lane_status"])==8
    print("R234 historical ALADI adjusted gross and transfer scope; no current financial or peace claim")

def verify_r235():
    from datetime import date
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R235.json").read_text()); m=p["model"]; c=m["chronology"]; t=c["decision_programme"]; g=m["governance"]; s=m["secondary_series"]
    assert (date.fromisoformat(c["protocol_signature"])-date.fromisoformat(c["decision"])).days==c["signature_gap_days"]==360
    assert sum(t["protocol_months"])==9 and sum(t["implementation_months"])==5 and sum(t["protocol_months"]+t["implementation_months"])==t["conditional_serial_months"] and t["takeoff_period"] is t["actual_completion_date"] is None
    assert c["definitive_ratifications_required"]==7 and c["definitive_entry_date"] is None and g["member_vote_count"]==1 and g["consensus_or_alternate_rule"] and not g["executive_secretary_vote"] and g["actual_vote"] is None
    assert g["director_first_years"]+g["director_renewal_years"]==g["director_max_conditional_years"] and g["annual_budget_formula_determined_separately"] and g["extra_budget_equal_share"] and g["actual_budget_formula"] is None
    assert s["peak_volume"]-s["later_volume"]==s["conditional_decrease"] and not s["primary_annual_report_retrieved"] and s["cause_verified"] is None and all(v is None for v in m["limits"].values()) and len(p["lane_status"])==8
    print("R235 historical WACH/WAMA decision, protocol, governance and secondary series; no current authority or peace claim")

def verify_r236():
    from decimal import Decimal as D
    p=json.loads((Path(__file__).parent/"datasets/LM-HIST-REL-R236.json").read_text()); m=p["model"]; a=m["registration"]; f=m["financing_lakh_INR"]
    assert a["counts"][1]-a["counts"][0]==a["difference_2017_to_feb2022"] and a["counts"][3]-a["counts"][1]==a["difference_feb_to_dec2022"] and a["annex_sum_feb2022"]==a["counts"][1] and a["annex_row_count_feb2022"]==32
    assert a["gis"][0] is None and all(0<g<n for g,n in zip(a["gis"][1:],a["counts"][1:])) and a["actual_new_assets"] is None
    assert sum(f["government_grants_2016_21"])==f["grant_total"] and D(str(f["loan_report_feb2022"]))-D(str(f["loan_report_dec2021"]))==D(str(f["unresolved_report_difference"])) and D(str(f["cumulative_july2022_crore"]))*100==f["cumulative_july2022_lakh"]
    assert f["actual_individual_loan"] is f["actual_repayment"] is None and m["institution"]["actual_property_revenue"] is None and all(v is None for v in m["limits"].values()) and len(p["lane_status"])==8
    print("R236 historic waqf registry and finance report scope; no title, current law or peace claim")

def verify_r237():
    p=json.loads((DATA/"LM-HIST-REL-R237.json").read_text(encoding="utf-8"))
    m=p["model"]; h=m["historical"]; s=m["synthetic"]
    assert h["section36_submission_days"]==30 and h["section36_close_month_days"]==["06-30","12-31"] and h["section38_audit_discretionary"]
    assert h["th_fiscal_window"]==["2024-10-01","2025-09-30"] and h["th_report_frequency_per_fy"]==1
    total=s["opening"]; rev=exp=transfer=personal=0
    for row in s["halves"]:
        rev+=sum(row["income"]); exp+=sum(row["expenses"]); transfer+=row["internal_transfer"]; personal+=row["personal_gift_excluded"]
        total+=sum(row["income"])-sum(row["expenses"]); assert total==row["closing"]
    assert (rev,exp,rev-exp,total)==(s["annual_income"],s["annual_expense"],s["annual_net"],1150)
    assert total-transfer==s["wrong_transfer_as_expense_closing"] and total+personal==s["wrong_personal_gift_as_income_closing"]
    for c in s["controls"]:
        assert c["submitted_within_window"]==(None if c["days"] is None else c["days"]<=h["section36_submission_days"])
        assert c["signature_recorded"]==c["countersigned"] and c["actual_audit"] is None and c["audit_document"] is None
    assert all(v is None for v in m["limits"].values()) and len(p["lane_status"])==8
    print("R237 historic temple reporting plus fictional stock-flow/receipt controls; no audit or actual funds established")

def verify_r238():
    d=json.loads((DATA/"LM-HIST-REL-R238.json").read_text(encoding="utf-8"))["model"]
    a,b=d["years"]; c=d["conditional"]
    for y in (a,b):
        assert y["income"]-y["expenses"]==y["net_before_investment"]
        assert y["net_before_investment"]-y["investment_loss"]==y["net_fund_change"]
        assert y["opening_funds"]+y["net_fund_change"]==y["closing_funds"]
        assert y["net_operating"]+y["net_investing"]+y["net_financing"]==y["cash_delta"]==y["cash_close"]-y["cash_open"]
        assert y["restricted_close"]+y["designated_close"]+y["general_unrestricted_close"]==y["closing_funds"]
    assert a["closing_funds"]==b["opening_funds"] and a["cash_close"]==b["cash_open"]
    assert b["net_fund_change"]-b["cash_delta"]==c["fund_change_vs_cash_2025"]
    assert b["current_assets"]-b["current_liabilities"]==c["net_current_assets_2025"]
    assert a["current_assets"]-a["current_liabilities"]==c["net_current_assets_2024"]
    assert c["net_current_assets_2025"]-c["net_current_assets_2024"]==c["net_current_assets_difference"]
    assert b["general_unrestricted_close"]-a["general_unrestricted_close"]==c["general_unrestricted_change"]
    assert b["restricted_close"]-a["restricted_close"]==c["restricted_change"]
    assert all(v is None for v in d["limits"].values())
    print("R238 historical reported audited funds versus cash, no current or beneficiary claim")

def verify_r239():
    from decimal import Decimal as D
    m=json.loads((DATA/"LM-HIST-REL-R239.json").read_text(encoding="utf-8"),parse_float=D)["model"]
    a,b=m["years"]; d=m["derived"]
    for y in (a,b):
        assert y["opening_funds"]+y["fund_change"]==y["closing_funds"]
        assert y["endowment_balance_sheet"]+y["pension_reserve"]==y["endowment_after_pension"]==y["base_endowment"]+y["unapplied_return"]
        assert y["endowment_after_pension"]+y["restricted"]==y["closing_funds"]
        assert y["investment_return"]+y["other_movements"]==y["fund_change"]
        assert y["operating_before_pensions"]-y["pension_cash_paid"]==y["net_operating"]
        assert y["net_operating"]+y["net_investing"]==y["cash_flow_change"]
        assert y["opening_cash"]+y["cash_flow_change"]+y["exchange"]==y["closing_cash"]==y["cash_at_bank"]+y["money_market_funds"]
        assert y["non_pension_charitable_spend"]+y["pension_accounting_charge"]==y["including_pension_charitable_spend"]
        assert y["others_deposits"]+y["others_trust_funds"]==y["held_for_others_excluded"]
    assert a["closing_funds"]==b["opening_funds"] and a["closing_cash"]==b["opening_cash"]
    assert b["closing_cash"]-b["opening_cash"]==d["cash_balance_change_2024"]
    assert b["non_pension_charitable_spend"]-a["non_pension_charitable_spend"]==d["non_pension_charitable_increase"]
    assert b["pension_accounting_charge"]-a["pension_accounting_charge"]==d["accounting_pension_charge_change"]
    assert b["pension_cash_paid"]-a["pension_cash_paid"]==d["actual_cash_pension_payment_change"]
    assert b["closing_funds"]+b["held_for_others_excluded"]==d["conditional_2024_others_if_incorrectly_added"]
    assert all(v is None for v in m["limits"].values())
    print("R239 dated audited endowment, cash, pension and outside-balance monies; no actual recipient claim")

def verify_r240():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R240.json").read_text(encoding="utf-8"))["model"]
    d=m["dates"]; e=date.fromisoformat(d["exchange"])
    assert (e-date.fromisoformat(d["signed"])).days==d["signature_exchange_days"] and d["effective"]==d["exchange"]
    assert (date.fromisoformat(d["proclaimed"])-e).days==d["exchange_proclamation_days"]
    p=m["predicates"]; assert p["article_i_ordinary_internal_tax_nondiscrimination"] and p["article_i_forced_loan_exemption_distinct"] and p["article_xiv_beneficial_ownership_consul"] is False and p["actual_code_effective_dates"] is None
    def route(c):
        if c["transfer_claim"]:return "II_transfer_unverified"
        if c["pending_us_official_on_exchange"] is True:return "IV-b_continuation"
        if c["first_action"] is not None and date.fromisoformat(c["first_action"])>e and c["pending_us_official_on_exchange"] is False:return "IV-a_siamese_default"
        return "unknown_filing_scope"
    assert len({c["claim"] for c in m["synthetic_cases"]})==1
    assert all(route(c)==c["expected"] and c["actual_final_forum"] is None for c in m["synthetic_cases"])
    assert all(v is None for v in m["limits"].values())
    print("R240 historical treaty dates, conditional scopes and fictional case routes; no actual result or current law")

def verify_r241():
    m=json.loads((DATA/"LM-HIST-REL-R241.json").read_text(encoding="utf-8"))["model"]
    a,b=m["years"]; c=m["cross_refs"]; d=m["scope_residuals"]
    for y in (a,b):
        assert y["income"]-y["expense"]==y["pre_investment"]
        assert y["pre_investment"]+y["investment_gain"]==y["net_movement"]
        assert y["open_funds"]+y["net_movement"]==y["sofa_close"]
        assert y["restricted_balance"]+y["endowment"]+y["unrestricted_balance"]==y["balance_group"]
        assert y["restricted_sofa_incl_endowment"]+y["unrestricted_balance"]==y["sofa_close"]
        assert y["operating_cash"]+y["investing_cash"]==y["cash_change"]
        assert y["opening_cash"]+y["cash_change"]==y["cashflow_close"]
    assert a["sofa_close"]==a["balance_group"]==b["open_funds"] and a["cashflow_close"]==a["balance_group_cash"]==b["opening_cash"]
    assert b["sofa_close"]-b["balance_group"]==d["sofa_minus_balance_2024"]==5
    assert b["cashflow_close"]-b["balance_group_cash"]==d["cashflow_minus_balance_2024"]==5
    assert b["restricted_sofa_incl_endowment"]-b["restricted_balance"]-b["endowment"]==d["restricted_sofa_minus_balance_incl_endowment_2024"]==5
    assert c["note23_deposits"]+c["note23_bank"]==b["balance_group_cash"]
    assert c["noteB_close_bank"]+c["noteB_close_deposit"]==c["noteB_total_close"]==b["cashflow_close"]
    assert c["noteB_total_close"]-(c["noteB_open_bank"]+c["noteB_open_deposit"]+c["noteB_total_motion"])==d["noteB_reported_close_minus_motion_implied_2024"]==5
    assert b["balance_group"]-b["balance_charity"]==d["group_vs_charity_net_assets_2024"] and b["balance_group_cash"]-b["balance_charity_cash"]==d["group_vs_charity_cash_2024"]
    assert all(v is None for v in m["limits"].values())
    print("R241 extracted historic audited statement residuals preserved; no correction asserted or allegation")

def verify_r242():
    from decimal import Decimal as D
    m=json.loads((DATA/"LM-HIST-REL-R242.json").read_text(encoding="utf-8"),parse_float=D)["model"]
    a,b=m["years"]; c=m["allocation"]; d=m["derived"]
    for y in (a,b):
        assert y["income"]-y["expenses"]==y["net"]==y["closing"]-y["opening"]
        assert y["unrestricted_close"]+y["restricted_close"]==y["closing"]
        assert y["debtors"]+y["deposits"]+y["cash"]-y["creditors"]==y["net_current"]
        assert y["net_current"]+y["tangible"]==y["closing"]
    assert b["cash"]-a["cash"]==d["cash_change"] and b["deposits"]-a["deposits"]==d["deposit_change"]
    assert d["cash_change"]+d["deposit_change"]==d["cash_plus_deposit_change"]
    assert b["net_current"]-a["net_current"]==d["net_current_change"] and b["tangible"]-a["tangible"]==d["tangible_change"]
    assert d["net_current_change"]+d["tangible_change"]==b["net"]
    assert sum(c["community_components"])==c["community_support"] and sum(c["gurdwara_components"])==c["gurdwara_support"]
    assert c["community_support"]+c["gurdwara_support"]==c["total_support"]
    assert c["total_support"]+c["direct_cost"]+c["grants_reported"]==b["expenses"]
    assert c["restricted_income"]-c["restricted_expense"]==c["reported_restricted_change"]==b["restricted_close"]-a["restricted_close"]
    assert c["total_support"]*c["community_declared_share"]==d["conditional_community_30_percent"]
    assert c["community_support"]-d["conditional_community_30_percent"]==d["conditional_community_residual"]
    assert m["institution"]["independent_examination_reported"] and not m["institution"]["audit_opinion_present"] and all(v is None for v in m["limits"].values())
    print("R242 independent examination, reported funds and deposits, conditional allocation; no actual cash flow reconstructed")

def verify_r243():
    m=json.loads((DATA/"LM-HIST-REL-R243.json").read_text(encoding="utf-8"))["model"]
    c=m["cumulative"]; y=m["fy2023"]; d=m["derived"]
    assert c["commitments"]-c["deposits"]==d["commitment_minus_deposit"]
    assert c["deposits"]+c["agent_interest"]+c["recipient_interest_returned"]+c["other_income"]==c["sources"]
    assert c["transfers"]-c["refunds"]==c["net_funded"]
    assert c["net_funded"]-c["recipient_reported_spend"]==c["recipient_balance"]==d["cumulative_net_funded_less_reported_exp"]
    assert c["net_funded"]+c["agent_fee"]+c["bank_charge"]+c["other_expenditure"]==d["cumulative_component_uses"]
    assert c["uses_reported"]-d["cumulative_component_uses"]==d["cumulative_reported_minus_component_uses"]==1
    assert c["sources"]-c["uses_reported"]==c["agent_closing_balance"]
    assert y["deposits"]+y["agent_interest"]+y["recipient_interest_returned"]+y["other_income"]==y["sources"]
    assert y["transfers"]-y["refunds"]==y["net_funded"]
    assert y["net_funded"]+y["agent_fee"]+y["bank_charge"]+y["other_expenditure"]==y["uses"]
    assert y["sources"]-y["uses"]==d["annual_agent_change"] and y["agent_opening"]+d["annual_agent_change"]==y["agent_closing"]
    assert y["net_funded"]-y["recipient_spend_reported"]==d["annual_net_less_reported_exp"]
    assert y["recipient_balance_change_reported"]-d["annual_net_less_reported_exp"]==1
    assert all(v is None for v in m["limits"].values())
    print("R243 historical PBF commitment deposit transfer and reported spend scopes, one-dollar residuals held")


def verify_r244():
    m=json.loads((DATA/"LM-HIST-REL-R244.json").read_text(encoding="utf-8"))["model"]
    r=m["statement_cents"]; a=m["annual_report_dollars"]; d=m["derived"]
    assert len(r)==17 and all(v[0]+v[1]==v[2] for v in r.values())
    def whole(x):
        return (x+50)//100 if x>=0 else -((-x+50)//100)
    for i in range(3):
        assert sum(r[k][i] for k in ("deposits","agent_interest","org_interest","other_income"))==r["source"][i]
        assert sum(r[k][i] for k in ("org_transfer","mptf_transfer","direct_transfer"))==r["transfer"][i]
        assert r["org_refund"][i]+r["direct_refund"][i]==r["refund"][i]
        net=r["transfer"][i]-r["refund"][i]
        assert net==d["net_funded_cents"][i] and whole(net)==a["net_funded"][i]
        assert net+sum(r[k][i] for k in ("fee","bank","other_exp"))==r["uses"][i]
        assert r["source"][i]-r["uses"][i]==r["available"][i]
        rounded=whole(r["transfer"][i])-whole(r["refund"][i])+sum(whole(r[k][i]) for k in ("fee","bank","other_exp"))
        assert rounded-a["reported_uses"][i]==d["rounded_component_minus_reported_uses_dollars"][i]
        assert a["net_funded"][i]-a["reported_org_spend"][i]==d["org_balance_calculated_dollars"][i]
        assert a["reported_org_balance"][i]-d["org_balance_calculated_dollars"][i]==d["org_reported_minus_calculated_dollars"][i]
    assert d["rounded_component_minus_reported_uses_dollars"]==[-1,1,0]
    assert a["commitments"]-a["deposits"]==d["commitment_gap_dollars"]==210937
    assert sum(a["reported_org_spend"][:2])-a["reported_org_spend"][2]==d["reported_annual_spend_sum_minus_cumulative_dollars"]==-1
    assert abs(a["reported_org_spend"][2]/a["net_funded"][2]-d["delivery_ratio"])<1e-14
    assert all(v is None for v in m["limits"].values())
    print("R244 certified cents reconcile; R243 whole-dollar residual reproduced, organization expenditure cents held")


def verify_r245():
    m=json.loads((DATA/"LM-HIST-REL-R245.json").read_text(encoding="utf-8"))["model"]
    prior=json.loads((DATA/"LM-HIST-REL-R244.json").read_text(encoding="utf-8"))["model"]["statement_cents"]
    r=m["statement_cents"]; a=m["annual_report_dollars"]; d=m["derived"]
    assert len(r)==17 and all(v[0]+v[1]==v[2] and v[0]==prior[k][2] for k,v in r.items())
    for i in range(3):
        assert sum(r[k][i] for k in ("deposits","agent_interest","org_interest","other_income"))==r["source"][i]
        assert sum(r[k][i] for k in ("org_transfer","mptf_transfer","direct_transfer"))==r["transfer"][i]
        assert r["org_refund"][i]+r["direct_refund"][i]==r["refund"][i]
        net=r["transfer"][i]-r["refund"][i]
        assert net==d["net_funded_cents"][i] and (net+50)//100==a["net_funded"][i]
        assert net+sum(r[k][i] for k in ("fee","bank","other_exp"))==r["uses"][i]
        assert r["source"][i]-r["uses"][i]==r["available"][i]
        assert a["net_funded"][i]-a["reported_org_spend"][i]==d["org_balance_calc"][i]
        assert a["reported_org_balance"][i]-d["org_balance_calc"][i]==d["org_balance_reported_minus_calc"][i]
    assert a["commitments"]-a["deposits"]==d["commitment_gap_dollars"]
    assert a["un_commitment"]-a["un_deposit"]==d["un_gap_dollars"]
    assert d["commitment_gap_dollars"]-d["un_gap_dollars"]==d["non_un_gap_conditional_dollars"]==210936
    assert sum(a["reported_org_spend"][:2])-a["reported_org_spend"][2]==d["org_expenditure_sum_minus_cumulative"]==1
    assert abs(a["reported_org_spend"][2]/a["net_funded"][2]-d["delivery_ratio"])<1e-14
    assert all(v is None for v in m["limits"].values())
    print("R245 exact certified 2024 carry and 2025 cents, commitment/deposit and approval scope separate")


def verify_r246():
    m=json.loads((DATA/"LM-HIST-REL-R246.json").read_text(encoding="utf-8"))["model"]
    p=m["project"]; d=m["derived"]; rows=m["historical_annex_rows"]
    assert sum(p["allocation_cents"])==d["total_alloc_cents"]==150000000
    assert sum(p["proposed_first_cents"])==d["first_cents"]==105000000
    assert sum(p["proposed_second_cents"])==d["second_cents"]==45000000
    assert [a-b-c for a,b,c in zip(p["allocation_cents"],p["proposed_first_cents"],p["proposed_second_cents"])]==d["recipient_residual_cents"]==[0,0,0]
    assert p["allocation_cents"][0]-p["terminal_fao_display_dollars"]*100==d["terminal_fao_display_delta_cents"]==60
    a,b,c,e,f=rows
    assert a["project"]==b["project"] and a["agency"]==b["agency"] and a["status"]!=b["status"]
    assert [b[k]-a[k] for k in ("approved","net","spent")]==d["same_lbr_project_year_delta"]==[0,0,0]
    assert b["net"]-b["spent"]==d["net_minus_spend"]==79966
    assert abs(b["spent"]/b["net"]-d["delivery_ratio"])<1e-14
    assert b["approved"]*p["terminal_implementation_approx_pct"]//100==d["conditional_98pct_times_budget"]
    assert d["conditional_98pct_times_budget"]-b["spent"]==d["conditional_difference_vs_annex"]==49966
    assert p["terminal_report_gender_spend_dollars"]/p["gender_budget_dollars"]==d["gender_budget_ratio"]
    assert p["terminal_initial_enrolled"]*p["terminal_approx_access_pct"]//100==d["conditional_enrolled_times_approx_pct"]
    assert c["net"]==c["spent"] and c["status"]=="Operationally Closed"
    assert e["project"]==f["project"] and e["agency"]!=f["agency"]
    assert e["approved"]+f["approved"]==d["gambia_two_org_approved"] and e["net"]+f["net"]==d["gambia_two_org_net"]
    assert d["gambia_two_org_approved"]-d["gambia_two_org_net"]==d["gambia_approved_minus_net"]==5324
    assert all(v is None for v in m["limits"].values())
    print("R246 Liberia project date state and planned suballocations, approximate outcomes held")


def verify_r247():
    m=json.loads((DATA/"LM-HIST-REL-R247.json").read_text(encoding="utf-8"))["model"]
    p=m["project"]; e=m["evaluation"]; d=m["derived"]
    assert sum(p["approved_by_recipient"])==d["approved"]==1300000
    assert sum(p["net_and_reported_spend_by_recipient"])==d["net_reported"]==1294676
    assert d["approved"]-d["net_reported"]==d["approved_minus_net"]==5324
    assert abs(d["net_reported"]/d["approved"]*100-d["net_vs_approved_pct"])<1e-12
    assert p["statuses_2023"]==p["statuses_2024"] and d["accounting_delivery_pct"]==100
    assert [x["reported"]/x["target"] for x in e["outputs"]]==d["output_target_ratios"]
    assert [x["reported"]-x["target"] for x in e["outputs"]]==d["output_target_deltas"]
    assert e["outputs"][-1]["reported"]/e["outputs"][-1]["target"]*100==d["national_leaders_pct"]==68.75
    assert d["national_leaders_report_text_pct"]==68
    assert [x-y for x,y in zip(e["self_reported_perception_percent"],e["target_perception_percent"])]==d["perception_end_minus_target_pp"]
    assert abs(e["midproject_male_youth_pct"]+e["midproject_female_youth_pct"]-d["midproject_youth_sum_pct"])<1e-12
    assert e["baseline_once_midproject"] and e["quota"]["committee_meeting_30pct_target"] is None
    assert e["quota"]["legislation_target"]=="yes" and e["quota"]["legislation_result"]=="no"
    assert all(v is None for v in m["limits"].values())
    print("R247 Gambia accounting closure, output targets and dated outcome limits")


def verify_r248():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R248.json").read_text(encoding="utf-8"))["model"]
    t=m["dates"]; c=m["clauses"]; d=m["derived"]
    dt=lambda x:date.fromisoformat(t[x])
    assert (dt("signed_1937")-dt("signed_1920")).days==d["signed_gap_days"]==6176
    assert (dt("signed_1937")-dt("proposal_1937")).days==d["proposal_to_signed_days"]==9
    assert (dt("treaty_1937_effective")-dt("signed_1937")).days==d["signed_to_treaty_effective_days"]==322
    assert [len(c["signed_1920"]),len(c["signed_1937"])]==d["clause_counts"]==[5,4]
    assert len(set(c["signed_1920"])&set(c["signed_1937"]))==d["shared_unchanged_roles"]==3
    assert "ratburi_return_on_request" not in c["signed_1937"] and c["proposal_1937"]=="continuation_formula_not_final"
    def assess(x,y):
        if x.get("religious_claim"):return "no_intervention_assurance"
        if x.get("ratburi_house") and x.get("return_requested"):
            return "return_clause" if y==1920 else "not_repeated_no_disposition_inference"
        if x["government_lease"]:return "conditional_possession_only" if x["mission_use"] else "lease_assurance_unestablished"
        if y==1920:return "application_route" if x["mission"] and (x["papers"] is True or x["legal_occupation"] is True) else "application_basis_unverified"
        return "application_route" if x["american_entity"] and x["rightful_owner"] is True else "ownership_unverified"
    assert len(m["cases"])==7 and all(assess(x,y)==x["expected_"+str(y)] for x in m["cases"] for y in (1920,1937))
    assert all(v is None for v in m["limits"].values())
    print("R248 signed mission-land notes vs proposal, source-bound possession/title scope")


def verify_r249():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R249.json").read_text(encoding="utf-8"))["model"]
    d=m["derived"]; r=m["reported_events"]; by={x["id"]:date.fromisoformat(x["date"]) for x in m["documents"]}
    assert len(by)==d["selected_documents"]==7
    assert (by["797"]-by["796"]).days==d["oct28_to_oct29_days"]==1
    assert (by["800"]-by["796"]).days==d["oct28_to_jan11_days"]==75
    assert (by["802"]-by["800"]).days==d["jan11_to_feb27_days"]==47
    assert (date.fromisoformat(r["devawongse_reply"])-date.fromisoformat(r["brodie_note"])).days==d["feb27_to_mar6_days"]==7
    assert (by["804"]-by["803"]).days==d["mar10_to_jun23_days"]==105
    assert (by["804"]-by["796"]).days==d["oct28_to_jun23_days"]==238
    assert r["individual_foreign_office_referral"] and r["proposed_exchange_not_authorized"] and not r["closed_dossier_mortgage_answer"]
    assert r["secret_protocol_belief_reported_not_authenticated"]
    expected={"firm_request":"request_not_mortgage","informal_statement":"case_review_not_title","diplomatic_record":"record_not_perfected_lien","vested_prior_claim":"historical_preservation_position_not_parcel_proof","future_purchase":"domestic_law_scope_not_treaty_grant","mortgage_predicate_question":"unresolved_in_dossier","reported_injury":"report_and_await_instructions_not_remedy"}
    assert len(m["cases"])==7 and all(expected[x["evidence"]]==x["expected"] for x in m["cases"])
    assert all(v is None for v in m["limits"].values())
    print("R249 1922 mortgage inquiry vs actual title/registry and MFN historical scope")

def verify_r250():
    from datetime import date
    from pathlib import Path
    m=json.loads((Path(__file__).resolve().parent / "datasets/LM-HIST-REL-R250.json").read_text())["model"]
    d=m["derived"]
    a,b,c=map(date.fromisoformat,["1937-09-14","1937-11-06","1937-11-13"])
    assert (b-a).days==d["sep14_to_nov6_days"]==53 and (c-b).days==d["nov6_to_nov13_days"]==7 and (c-a).days==d["sep14_to_nov13_days"]==60
    def classify(row):
        kind=row["kind"]
        if kind!="immovable": return {"movable":"movable_local_law_national_treatment_scope","corporate":"status_not_title_or_branch_consent","payment":"payment_control_mfn_scope_not_property"}[kind]
        if False in (row["us_link"],row["reciprocity"]): return "situs_rule_only_no_reciprocal_clause"
        if None in (row["us_link"],row["reciprocity"]): return "hold_unknown_predicate"
        return "conditional_nondiscrimination_scope_only"
    assert len(m["cases"])==9 and all(classify(x)==x["expected"] for x in m["cases"])
    assert sum(classify(x)=="conditional_nondiscrimination_scope_only" for x in m["cases"])==d["conditional_cases"]==2
    assert all(m["signed"].values()) and all(m["draft"].values()) and all(v is None for v in m["limits"].values())
    print("R250 treaty scope: 9 fictional predicate controls; no actual title or authority")

def verify_r251():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R251.json").read_text(encoding="utf-8"))
    dates=[date.fromisoformat(x["date"]) for x in m["sources"]]; q=m["model"]; d=q["derived"]
    assert [(b-a).days for a,b in zip(dates,dates[1:])]==d["adjacent_days"]==[32,7,3,7,1,10]
    assert (dates[-1]-dates[0]).days==d["total_days"]==60
    assert sum(q["draft_two"].values())==d["draft_categories"]==4 and not q["signed"]["explicit_draft_transfer_no_delay_clause_retained"]
    assert all(q["signed"][k] for k in ("payment_control_mfn","protocol_5_unconditional","protocol_5_competitive_relationships","protocol_5_treaty_preservation","protocol_1_national_treatment_floor","protocol_3_mfn_exceptions","monopoly_note_separate"))
    def classify(x):
        if x["control"] is False:return "trigger_not_established"
        if x["control"] is None:return "hold_unknown_trigger"
        if x["like"] is not True or any(x[k] is None for k in ("mfn","competition","treaty")):return "hold_unknown_comparison"
        if not all(x[k] for k in ("mfn","competition","treaty")):return "toy_adverse_scope"
        return "toy_review_only"
    assert len(q["cases"])==9 and all(classify(x)==x["expected"] for x in q["cases"])
    assert sum(classify(x)=="toy_review_only" for x in q["cases"])==1 and all(v is None for v in q["limits"].values())
    print("R251 payment-control final protocol and draft placement: nine fictional controls, no actual transfer")

def verify_r252():
    from datetime import date
    p=json.loads((DATA/"LM-HIST-REL-R252.json").read_text(encoding="utf-8"));m=p["model"];d=m["derived"]
    ts=[date.fromisoformat(s["date"]) for s in p["sources"]]
    assert [(b-a).days for a,b in zip(ts[:4],ts[1:5])]==d["correspondence_adjacent_days"]==[3,16,15,8]
    assert (ts[4]-ts[0]).days==d["correspondence_span_days"]==42 and (ts[5]-ts[4]).days==d["june25_to_signed"]==141
    x,y=map(date.fromisoformat,(m["reported_draft"]["prior_denial"],m["reported_draft"]["firm_submission"]));z=date.fromisoformat(m["reported_events"]["june22_inquiry"])
    assert (y-x).days==d["march23_to_april15"]==23 and (ts[0]-y).days==d["april15_to_may14"]==29 and (z-ts[3]).days==d["june17_to_inquiry"]==5 and (ts[4]-z).days==d["inquiry_to_report"]==3
    assert d["toy_annual_permitted_units"]*m["reported_draft"]["reported_reserve_fraction"]==d["toy_reported_minimum_units"]==50
    assert not m["reported_draft"]["original_draft_obtained"] and m["reported_events"]["us_instruction_not_to_suggest_exit"]
    expected={"reported_draft":"draft_claim_only","unprinted_enclosure":"hold_original_unknown","opinion":"assessment_not_enactment","official_denial":"reported_denial_not_absence_proof","limited_knowledge":"hold_marketing_unknown","oral_representation":"diplomatic_action_not_legal_remedy","later_signed_scope":"conditional_treaty_scope_not_purchase","hypothetical_reserve":"conditional_arithmetic_not_actual_stock"}
    assert len(m["cases"])==8 and all(expected[x["kind"]]==x["expected"] for x in m["cases"]) and all(v is None for v in m["limits"].values())
    print("R252 oil-control dossier: diplomatic claims vs signed procurement, no actual law or transaction")

def verify_r253():
    from datetime import date
    p=json.loads((DATA/"LM-HIST-REL-R253.json").read_text(encoding="utf-8"))["model"];d=p["derived"]
    t=[date.fromisoformat(x["date"]) for x in p["stages"]]
    assert [(b-a).days for a,b in zip(t,t[1:])]==d["adjacent_days"]==[6,2,1,111,101,22,88,4,10839]
    assert (t[7]-t[3]).days==d["signature_to_entry_days"]==322 and (t[6]-t[5]).days==22 and (t[8]-t[7]).days==4
    expected={"proposal":"draft_not_effect","negotiation":"request_not_instrument","accepted_form":"form_agreement_not_execution","signature":"signature_not_entry","senate_consent":"consent_not_president_act","ratification":"ratification_before_exchange","exchange_entry":"historical_entry_compilation_only","proclamation":"later_not_entry","replacement":"historical_scope_closed","claimed_purchase":"hold_no_transaction"}
    assert len(p["cases"])==10 and all(expected[x["type"]]==x["expected"] for x in p["cases"])
    assert not p["scope"]["actual_note_instrument_bytes_obtained"] and all(v is None for v in p["limits"].values())
    print("R253 ratification chronology and note form: historical documentary scope only")

def verify_r254():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R254.json").read_text(encoding="utf-8"))["model"];d=m["derived"]
    t=[date.fromisoformat(m["dates"][k]) for k in ("signed","exchange","entry","registered")]
    assert [(b-a).days for a,b in zip(t,t[1:])]==d["adjacent_days"]==[710,31,191] and (t[2]-t[0]).days==d["signed_to_entry_days"]==741
    expected={"government_trade":"historical_commercial_scope","competition_opportunity":"opportunity_not_award","government_contract":"fair_comparator_not_contract","multiple_rate_imf_approved":"historical_rate_rule_only","multiple_rate_no_imf":"transfer_day_rate_scope_only","consultation":"consultation_not_determined_rate","health_welfare_necessity":"exception_scope_not_actual_restriction","stability_necessity":"note_scope_not_actual_restriction","claimed_transaction":"held_actual_unknown"}
    assert len(m["cases"])==10 and all(expected[x["scope"]]==x["expected"] for x in m["cases"]) and all(m["scope"].values()) and all(v is None for v in m["limits"].values())
    print("R254 historical treaty procurement and transfer scope, no actual rate or contract")

def verify_r255():
    m=json.loads((DATA/"LM-HIST-REL-R255.json").read_text(encoding="utf-8"))["model"];d=m["derived"]
    assert len(set(m["reserved_sectors"]))==d["sector_categories"]==6 and d["tax_comparator_scopes"]==2
    expected={"enterprise_nonreserved":"historical_nt_scope_only","enterprise_reserved":"reserved_comparator_scope","reserved_profession":"separate_professional_scope","needed_property_lease":"lease_not_title","movable_shares":"article_iv_limit_crosscheck","tax_resident":"historical_nt_tax_scope_subject_exceptions","tax_nonresident":"historical_third_country_floor","company_income":"attribution_scope_not_actual_tax","industrial_investment":"separate_mfn_exception","claimed_title":"held_actual_title"}
    assert len(m["cases"])==d["case_count"]==12 and sum(x["kind"]=="enterprise_reserved" for x in m["cases"])==d["enterprise_reserved_cases"]==3
    assert all(expected[x["kind"]]==x["expected"] for x in m["cases"]) and all(m["scope"].values()) and all(v is None for v in m["limits"].values())
    print("R255 enterprise/property/tax historical scope, no license or real tax advice")

def verify_r256():
    m=json.loads((DATA/"LM-HIST-REL-R256.json").read_text(encoding="utf-8"))["model"];d=m["derived"]
    assert d["party_selected_members"]+d["third_member"]==d["panel_members"]==m["scope"]["new_panel_members"]==3 and d["default_selection_calendar_months"]==1
    expected={"status":"recognition_not_license","inactive_access":"court_access_not_registration","private_contract":"not_sole_denial_scope","award_qualified":"historical_enforcement_scope_not_collection","award_unknown":"held_final_enforceability_unknown","property":"due_process_compensation_scope_not_award","third_country_control":"status_courts_exception_not_all_benefits","interstate_pending":"consultation_stage","interstate_requested":"panel_scope_not_award","third_member":"one_month_designation_rule_not_appointment","claimed_collection":"held_actual_collection"}
    assert len(m["cases"])==d["case_count"]==11 and all(expected[x["type"]]==x["expected"] for x in m["cases"]) and all(v is None for v in m["limits"].values())
    print("R256 historical company, private arbitration and interstate panel scopes, no actual remedy")

def verify_r257():
    m=json.loads((DATA/"LM-HIST-REL-R257.json").read_text(encoding="utf-8"))["model"];t=m["toy"]
    assert t["representative_partner"]/t["representative_total"]==t["conditional_share"]==0.25 and t["total_permitted"]*t["conditional_share"]==t["conditional_allotment"]==250
    def classify(x):
        if x["regime"]=="1937": return "old_mutual_waiver_scope" if x["waiver"] else "old_proportionate_scope"
        if x["interest"] is None:return "hold_interest_unknown"
        if x["interest"] is False:return "interest_trigger_absent"
        if x["third_allotment"] is None:return "hold_third_allotment_unknown"
        if x["third_allotment"] is False:return "third_allotment_trigger_absent"
        if x["special"] is None:return "hold_special_scope"
        return "new_conditional_allotment_scope"
    assert len(m["cases"])==8 and all(classify(x)==x["expected"] for x in m["cases"]) and all(m["scope"].values()) and all(v is None for v in m["limits"].values())
    print("R257 historical quota/customs/transport triggers, no actual allotment")

def verify_r258():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R258.json").read_text(encoding="utf-8"))["model"];d=m["derived"];t={k:date.fromisoformat(v) for k,v in m["dates"].items()}
    assert (t["contracting_party"]-t["decision_signature"]).days==d["signature_to_contracting_party_days"]==30 and (t["secretariat_notice"]-t["decision_signature"]).days==12 and (t["contracting_party"]-t["secretariat_notice"]).days==18 and t["bilateral_entry"]<t["contracting_party"]
    q=m["toy"];assert q["total"]*q["supplier"]/q["representative_total"]==q["conditional_fallback"]==250
    def classify(x):
        if x["interest"] is None:return "hold_interest"
        if not x["interest"]:return "substantial_interest_trigger_absent"
        if x["practicable"] is None:return "hold_practicability"
        if x["practicable"]:return "agreement_path_not_fallback"
        if x["representative"] is None:return "hold_denominator"
        if x["special"] is None:return "hold_special_factor"
        return "conditional_fallback_scope"
    assert len(m["cases"])==d["case_count"]==7 and all(classify(x)==x["expected"] for x in m["cases"]) and all(v is None for v in m["limits"].values())
    print("R258 GATT quota allocation and Thailand accession chronology, historical scope only")

def verify_r259():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R259.json").read_text(encoding="utf-8"))["model"];t={k:date.fromisoformat(v) for k,v in m["dates"].items()}; d=m["derived"]
    assert (t["first_end"]-t["review"]).days==d["first_extension"]==1096
    assert (t["final_end"]-t["first_end"]).days==d["final_extension"]==549
    assert (t["requested_end"]-t["first_end"]).days==d["requested_extension"]==731 and (t["requested_end"]-t["final_end"]).days==d["shorter_than_requested"]==182
    assert (t["document_date"]-t["decision"]).days==d["decision_to_document"]==7 and (t["chair_recollection"]-t["first_council"]).days==d["date_discrepancy"]==7
    assert [e["kind"] for e in m["events"]]==["protocol_review","council_first_extension","government_request","contracting_party_decision"] and all(e["actual_tax_change"] is None for e in m["events"]) and all(v is None for v in m["limits"].values()) and all(m["scope"].values())
    print("R259 historical Thai tax transitions, request versus decision, implementation unknown")

def verify_r260():
    from datetime import date
    m=json.loads((DATA/"LM-HIST-REL-R260.json").read_text(encoding="utf-8"))["model"]; t={k:date.fromisoformat(v) for k,v in m["dates"].items()}; d=m["derived"]
    assert (t["gazette"]-t["assent"]).days==d["assent_to_gazette"]==1 and (t["general_effect"]-t["gazette"]).days==d["gazette_to_general"]==1
    assert (t["vat_main"]-t["general_effect"]).days==d["general_to_vat"]==40 and (t["vat_main"]-t["gatt_end"]).days==d["gatt_end_to_vat"]==1
    c=m["reported_case"]; assert c["vat_satang"]+c["interest_satang"]==c["total_satang"]==505469726 and c["actual_payment"] is None and c["actual_withholding"] is None
    def classify(x):
        if x["registered"] is None:return "hold_registration"
        if x["completed"] is None:return "hold_completion"
        return "section24_old_scope" if x["registered"] and date.fromisoformat(x["completed"])<t["vat_main"] else "section24_not_established"
    assert all(classify(x)==x["expected"] for x in m["cases"]) and all(v is None for v in m["limits"].values())
    print("R260 visually checked enactment, transitional scope and reported award; no actual settlement or current legal claim")

def verify_r261():
    from datetime import date
    from decimal import Decimal, ROUND_HALF_UP
    m=json.loads((DATA/"LM-HIST-REL-R261.json").read_text(encoding="utf-8"))["model"]; t={k:date.fromisoformat(v) for k,v in m["dates"].items()}; d=m["derived"]
    assert (t["decree_signed"]-t["cutover"]).days==d["effective_to_signature"]==48 and (t["gazette"]-t["cutover"]).days==d["effective_to_gazette"]==57
    assert (t["contract"]-t["cutover"]).days==d["cutover_to_contract"]==15 and (t["notice_received"]-t["election"]).days==d["election_to_received"]==5
    c=m["court"]; assert sum(c["reported_wage_receipts_thb"])==c["wage_total"]==761533824 and sum(c["reported_price_adjustment_receipts_thb"])==c["adjustment_total"]==10499790 and c["wage_total"]+c["adjustment_total"]==c["combined"]==772033614
    a=(Decimal(c["wage_total"])*Decimal("0.037")+Decimal(c["adjustment_total"])*Decimal("0.07")).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    assert int(a*100)==c["award_principal_satang"]==2891173679 and c["award_principal_satang"]+c["interest_cap_satang"]==c["total_satang"]==3184493472
    def classify(x):
        if x["registered"] is None:return "hold_registration"
        if x["party"]!="government":return "party_outside_scope"
        if min(date.fromisoformat(x["bid"]),date.fromisoformat(x["contract"]))>=t["cutover"]:return "not_pre_cutover"
        if x["old_compliance"] is None:return "hold_old_tax"
        return "historical_conditional_exemption_scope" if x["registered"] and x["old_compliance"] else "not_established"
    assert all(classify(x)==x["expected"] for x in m["cases"]) and c["award_satisfied"] is None and all(v is None for v in m["limits"].values())
    print("R261 decree scope and reported judgment arithmetic, no actual settlement or present law")

def verify_r262():
    m=json.loads((DATA/"LM-HIST-REL-R262.json").read_text(encoding="utf-8"))["model"]; r=m["rd"]["rows"]; b=m["bot"]; d=m["derived"]
    s=[sum(v[i] for k,v in r.items() if k!="total") for i in range(10)]; assert s==d["line_sums"] and [v-r["total"][i] for i,v in enumerate(s)]==d["line_sum_minus_printed"]==[1,-1,1,1,0,-1,1,-1,-1,0]
    x=[r["vat"][i]+r["bt"][i]+r["sbt"][i] for i in range(10)]; assert x==d["descriptive_vat_bt_sbt"] and [r["vat"][1]-r["vat"][0],r["bt"][1]-r["bt"][0],x[1]-x[0]]==d["transition_delta"]==[45969,-35044,18060]
    assert [r["total"][6]-r["total"][5],r["vat"][6]-r["vat"][5],r["cit"][6]-r["cit"][5]]==d["crisis_delta"]==[-19750,36658,-63231]
    assert [r["vat"][5]-round(b["vat"][1]*1000),r["vat"][6]-round(b["vat"][2]*1000)]==d["rd_vat_minus_bot_million"]==[56730,69688]
    assert abs((r["vat"][6]/r["vat"][5]-1)*100-d["rd_vat_growth_1998_pct"])<1e-9 and abs((b["vat"][2]/b["vat"][1]-1)*100-d["bot_vat_growth_from_rounded"])<1e-9 and all(v is None for v in m["limits"].values())
    print("R262 historical fiscal series residuals and separate collection scopes; no causal or current law claim")

def verify_r263():
    m=json.loads((DATA/"LM-HIST-REL-R263.json").read_text(encoding="utf-8"))["model"]; b=m["bot"]; f=m["imf"]; d=m["derive"]
    assert [x-y for x,y in zip(f["consolidated_revenue"],b["treasury_revenue"])]==d["revenue_imf_minus_bot"]==[259,292,422]
    assert [x-y for x,y in zip(f["tax"],b["tax"])]==d["tax_imf_minus_bot"]==[163,209,294] and [x-y for x,y in zip(f["business_tax_vat"],b["vat"])]==d["business_vat_imf_minus_bot"]==[0,0,1]
    c=[sum(x) for x in zip(b["vat"],b["sbt"],b["excise"])]; assert c==d["bot_consumption_components"]==[3491,3165,3176]
    assert [x-y for x,y in zip(c,b["consumption_printed"])]==d["bot_consumption_residual"]==[0,1,167]
    assert [b["income"][i]+b["consumption_printed"][i]+b["trade"][i]+b["other_taxes"][i]-b["tax"][i] for i in range(3)]==d["bot_tax_group_sum_minus_print"]==[0,-2,-166]
    assert b["tax"][0]-b["prior_1998_report_tax"]==d["bot_1998_tax_revision"]==-74 and all(v is None for v in m["limits"].values())
    print("R263 separate fiscal coverage, actual source subtotal discrepancy, no causal/current law claim")

def verify_r264():
    m=json.loads((DATA/"LM-HIST-REL-R264.json").read_text(encoding="utf-8"))["model"]; f=m["fpo"]; b=m["bot"]; p=m["rd_old"]; d=m["derived"]
    assert [a-b for a,b in zip(f["rd_total"],p["total"])]==d["rd_total_revision"]==[3,1,-1] and f["vat_gross"]==p["vat"]
    assert [sum(x) for x in zip(f["vat_refunds"],f["other_rd_refunds"])]==d["rd_refund_sum"]==f["rd_refunds_total"]
    assert [a-b for a,b in zip(f["gross_government_revenue"],f["deductions_total"])]==d["gross_minus_deduction"]==f["net_government_revenue"]
    assert [f["rd_refunds_total"][i]+(f["local_vat"][i] or 0)+f["export_compensation"][i] for i in range(3)]==d["known_deduction_components"]==f["deductions_total"] and f["local_vat"][0] is None and all(v is None for v in f["customs_refund"])
    v=[a-b for a,b in zip(f["vat_gross"],f["vat_refunds"])]; assert v==d["conditional_vat_after_refund"]==[168530,137321,145152] and [a-n if n is not None else None for a,n in zip(v,f["local_vat"])]==d["conditional_vat_after_refund_local"]==[None,134327,141954]
    assert [a-n for a,n in zip(v,b["vat"])]==d["vat_after_refund_minus_bot"]==[5830,5221,7252] and [a-n if a is not None else None for a,n in zip(d["conditional_vat_after_refund_local"],b["vat"])]==d["vat_after_both_minus_bot"]==[None,2227,4054]
    assert [a-n for a,n in zip(f["net_government_revenue"],b["treasury_revenue"])]==d["net_fpo_minus_bot"]==[6063,-787,1984] and m["limits"]["actual_gross_net_full_bridge"] is None
    print("R264 official historical refund and net arithmetic, residual remains; blank not actual zero")

def verify_r265():
    m=json.loads((DATA/"LM-HIST-REL-R265.json").read_text(encoding="utf-8"))["model"]; a=m["edition_2017"]; b=m["edition_2022"]; d=m["derived"]
    assert {k:[n-o for n,o in zip(b[k],a[k])] for k in a}==d["revisions"] and d["revisions"]["net"]==[-2,-2,-2]
    assert [n-(g-h) for n,g,h in zip(b["net"],b["gross"],b["deduct"])]==d["net_print_minus_recomputed"]==[0,1,-1] and [n-v-o for n,v,o in zip(b["refund_total"],b["refund_vat"],b["refund_other"])]==d["refund_print_minus_components"]==[0,0,-1]
    assert [x-y for x,y in zip(b["gdp_fy"],b["gdp_cy"])]==d["fy_minus_cy_gdp"]==[9031,-50267,-80597]
    assert [round(100*x/y,3) for x,y in zip(b["vat"],b["gdp_fy"])]==b["published_vat_fy_pct"] and [round(100*x/y,3) for x,y in zip(b["vat"],b["gdp_cy"])]==b["published_vat_cy_pct"]
    assert [round(100*x/y,3) for x,y in zip(b["net"],b["gdp_fy"])]==b["published_net_fy_pct"] and d["net_fy_pct"][2]>d["net_fy_pct"][1] and d["net_cy_pct"][2]<d["net_cy_pct"][1] and all(v is None for v in m["limits"].values())
    print("R265 historical edition residuals and fiscal/calendar denominators; no causal or current law claim")

if __name__=="__main__":
    main()
    verify_r02()
    verify_r03()
    verify_r04()
    verify_r05()
    verify_r06()
    verify_r07()
    verify_r08()
    verify_r09()
    verify_r10()
    verify_r11()
    verify_r12()
    verify_r13()
    verify_r14()
    verify_r15()
    verify_r16()
    verify_r17()
    verify_r18()
    verify_r19()
    verify_r20()
    verify_r21()
    verify_r22()
    verify_r23()
    verify_r24()
    verify_r25()
    verify_r26()
    verify_r27()
    verify_r28()
    verify_r29()
    verify_r30()
    verify_r31()
    verify_r32()
    verify_r33()
    verify_r34()
    verify_r35()
    verify_r36()
    verify_r37()
    verify_r38()
    verify_common_corpus_29()
    verify_plan_r39()
    verify_r40()
    verify_visual_r41()
    verify_r42()
    verify_r45()
    verify_r46()
    verify_r47()
    verify_r48()
    verify_r49()
    verify_cross_r50()
    verify_r51()
    verify_r52()
    verify_r53()
    verify_r54()
    verify_r55()
    verify_r56()
    verify_r57()
    verify_r58()
    verify_r59()
    verify_r60()
    verify_r61()
    verify_r62()
    verify_r63()
    verify_r64()
    verify_r65()
    verify_r66()
    verify_r67()
    verify_r68()
    verify_r69()
    verify_r70()
    verify_r71()
    verify_r72()
    verify_r73()
    verify_r74()
    verify_r75()
    verify_r76()
    verify_r77()
    verify_r78()
    verify_r79()
    verify_r80()
    verify_r81()
    verify_r82()
    verify_r83()
    verify_r84()
    verify_r85()
    verify_r86()
    verify_r87()
    verify_r88()
    verify_r89()
    verify_r90()
    verify_r91()
    verify_r92()
    verify_r93()
    verify_r94()
    verify_r95()
    verify_r96()
    verify_r97()
    verify_r98()
    verify_r99()
    verify_r100()
    verify_r101()
    verify_r102()
    verify_r103()
    verify_r104()
    verify_r105()
    verify_r106()
    verify_r107()
    verify_r108()
    verify_r109()
    verify_r110()
    verify_r111()
    verify_r112()
    verify_r113()
    verify_r114()
    verify_r115()
    verify_r116()
    verify_r117()
    verify_r119()
    verify_r120()
    verify_r121()
    verify_r122()
    verify_r123()
    verify_r124()
    verify_r125()
    verify_r126()
    verify_r127()
    verify_r128()
    verify_r129()
    verify_r130()
    verify_r131()
    verify_r132()
    verify_r133()
    verify_r134()
    verify_r135()
    verify_r136()
    verify_r137()
    verify_r138()
    verify_r139()
    verify_r140()
    verify_r141()
    verify_r142()
    verify_r143()
    verify_r144()
    verify_r145()
    verify_r146()
    verify_r147()
    verify_r148()
    verify_r149()
    verify_r150()
    verify_r151()
    verify_r152()
    verify_r153()
    verify_r154()
    verify_r155()
    verify_r156()
    verify_r157()
    verify_r158()
    verify_r159()
    verify_r160()
    verify_r161()
    verify_r162()
    verify_r163()
    verify_r164()
    verify_r165()
    verify_r166()
    verify_r167()
    verify_r168()
    verify_r169()
    verify_r170()
    verify_r171()
    verify_r172()
    verify_r173()
    verify_r174()
    verify_r175()
    verify_r176()
    verify_r177()
    verify_r178()
    verify_r179()
    verify_r180()
    verify_r181()
    verify_r182()
    verify_r183()
    verify_r184()
    verify_r185()
    verify_r186()
    verify_r187()
    verify_r188()
    verify_r189()
    verify_r190()
    verify_r191()
    verify_r192()
    verify_r193()
    verify_r194()
    verify_r195()
    verify_r196()
    verify_r197()
    verify_r198()
    verify_r199()
    verify_r200()
    verify_r201()
    verify_r202()
    verify_r203()
    verify_r204()
    verify_r205()
    verify_r206()
    verify_r207()
    verify_r208()
    verify_r209()
    verify_r210()
    verify_r211()
    verify_r212()
    verify_r213()
    verify_r214()
    verify_r215()
    verify_r216()
    verify_r217()
    verify_r218()
    verify_r219()
    verify_r220()
    verify_r221()
    verify_r222()
    verify_r223()
    verify_r224()
    verify_r225()
    verify_r226()
    verify_r227()
    verify_r228()
    verify_r229()
    verify_r230()
    verify_r231()
    verify_r232()
    verify_r233()
    verify_r234()
    verify_r235()
    verify_r236()
    verify_r237()
    verify_r238()
    verify_r239()
    verify_r240()
    verify_r241()
    verify_r242()
    verify_r243()
    verify_r244()
    verify_r245()
    verify_r246()
    verify_r247()
    verify_r248()
    verify_r249()
    verify_r250()
    verify_r251()
    verify_r252()
    verify_r253()
    verify_r254()
    verify_r255()
    verify_r256()
    verify_r257()
    verify_r258()
    verify_r259()
    verify_r260()
    verify_r261()
    verify_r262()
    verify_r263()
    verify_r264()
    verify_r265()
