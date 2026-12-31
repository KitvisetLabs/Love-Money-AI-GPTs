# ChatGPT Available Context Research Dataset

## Scope

This directory contains a curated set of **12 Thai-language project and research summaries** derived from context available to the assistant. These are summaries, not verbatim transcripts, and are **not** a complete export of the user's ChatGPT account.

## Files

- `chatgpt_available_context_dataset.jsonl` — 12 JSON Lines records.
- `chatgpt_available_context_dataset_manifest.json` — provenance, limitations, and publication scope.

## Provenance and limitations

- Created: 2026-12-30.
- The assistant does not have direct access to every conversation in the user's ChatGPT account.
- Dates are included only where available; many records are undated summaries.
- Raw conversations, direct identifiers, credentials, and exact location details are excluded.
- This dataset is distinct from the existing `datasets/drive-import/` corpus and must not be silently merged with it.
- Treat the records as user-context summaries, not verified scientific findings or source documents.

## Privacy and permissions

The user explicitly authorized publication of this 12-record summarized dataset in this public repository on 2026-12-30. This authorization applies to this prepared summary dataset only; it does not authorize publication of a full account export or other private source material.

**No license is assigned.** Public visibility does not grant permission for further redistribution, commercial reuse, or model training. Obtain separate rights-holder permission before those uses. Do not infer rights to any third-party materials referenced by the summaries.

## Screened research directions v2 (30 Dec 2026)
The owner confirmed publication of screened research summaries only. [16 new records](research_directions_v2.jsonl) with research question/limits/next action, [manifest](research_directions_v2_manifest.json), [validator](verify_research_directions_v2.py). Prior 12 records unchanged; 28 combined records, incomplete account coverage; no raw chats or private links. Run `python datasets/chatgpt-context-summary/verify_research_directions_v2.py`. Rights as specified above.

## Screened research directions v3 supplement (30 Dec 2026)
[8 additional research summaries](research_directions_v3.jsonl), [manifest](research_directions_v3_manifest.json), [validator](verify_research_directions_v3.py). Combined 36 records across three separate releases; v1 and v2 unchanged. This pass searched 19 phrases, returned 38 distinct conversation matches and read 15 windows from 7 conversations, 7 truncated, with 11 unconsumed cursors. These counts overlap previous search work, not exhaustive account coverage. No private links, raw conversations or personal details; no training rights granted. Run `python datasets/chatgpt-context-summary/verify_research_directions_v3.py`.

## Screened v4 supplement (30 Dec 2026)
[6 more research summaries](research_directions_v4.jsonl), [manifest](research_directions_v4_manifest.json), [validator](verify_research_directions_v4.py). Total 42 records across 4 separate releases, all prior releases unchanged. This pass 14 search calls (7 continued cursor pages, 7 new queries), 43 distinct conversation matches, 6 selected context windows, 3 truncated; 10 unconsumed cursors. Counts overlap earlier passes. Direct owner statements screened, no raw transcript or full export and no automatic training rights.

## Screened v5 supplement (30 Dec 2026)
[5 more research summaries](research_directions_v5.jsonl), [manifest](research_directions_v5_manifest.json), [validator](verify_research_directions_v5.py). Total 47 records across five separate releases; prior four unchanged. This pass 10 search calls, 24 distinct conversation matches, 5 unconsumed cursors, 2 partial searches; 5 selected windows from 3 conversations all truncated. Counts overlap earlier passes. Screened direct visible owner statements only, omitted details not inferred. No private links, raw chats or automatic training rights.

## Screened v6 supplement (30 Dec 2026)
[3 additional screened research concepts](research_directions_v6.jsonl), [manifest](research_directions_v6_manifest.json), [validator](verify_research_directions_v6.py). Total 50 across six releases. Current pass 7 search calls, 8 unique returned conversations, 1 partial, 4 unconsumed cursors, 3 context windows in one conversation all truncated. Counts overlap prior passes. Research abstractions only; allegations and operational details held, no private links, raw chats or training rights.

## Screened v7 supplement (30 Dec 2026)
[2 additional screened research concepts](research_directions_v7.jsonl), [manifest](research_directions_v7_manifest.json), [validator](verify_research_directions_v7.py). Total 52 across seven separate releases. Current pass 13 searches, 18 unique conversation matches, one partial, ten unconsumed cursors, two truncated windows in one conversation. Screened abstract research ideas only, no private or violent/operational details, allegations or raw chats, no automatic training rights.

## Screened v8 supplement (30 Dec 2026)
[1 additional screened research direction](research_directions_v8.jsonl), [manifest](research_directions_v8_manifest.json), [validator](verify_research_directions_v8.py). 53 cumulative, eight separate releases; four continuation searches, seven distinct conversations, three remaining cursors this pass, one truncated context. No raw or private data, allegations, operational content or automatic training rights.

## Screened v9 supplement (30 Dec 2026)
[One new owner research concept](research_directions_v9.jsonl), [manifest](research_directions_v9_manifest.json), [validator](verify_research_directions_v9.py). 54 screened summaries in nine releases. One direct visible source window, truncated; no full account export or automatic training permission. Four-layer communication taxonomy is a philosophical question, not tested AI limitation.

## Screened v10 supplement (30 Dec 2026)
[One new owner research concept](research_directions_v10.jsonl), [manifest](research_directions_v10_manifest.json), [validator](verify_research_directions_v10.py). 55 screened summaries across ten releases. Fictional institutional feedback as a comparative research question; no allegations or full account export. No training rights.

## Screened v11 supplement (30 Dec 2026)
[One new owner research concept](research_directions_v11.jsonl), [manifest](research_directions_v11_manifest.json), [validator](verify_research_directions_v11.py). 56 screened summaries across eleven releases. Literary digital welfare inclusion, not real identity collection/payment or claim of technology readiness. No raw transcript, full export or automatic training rights.

## Screened v12 supplement (30 Dec 2026)
[One new owner research concept](research_directions_v12.jsonl), [manifest](research_directions_v12_manifest.json), [validator](verify_research_directions_v12.py). 57 across twelve releases; formal institutional role versus effective capacity, a literary research question. No raw transcript, full export or automatic training rights.

## R58 coverage check (30 Dec 2026)
[Coverage audit](research_coverage_r58.json): fifteen targeted searches, one direct truncated window, duplicate CTX7-001; no new distinct approved record. 57 summaries remain across twelve releases. No raw chats or automatic training rights.

## R59 coverage check (30 Dec 2026)
[Coverage audit](research_coverage_r59.json): 22 targeted searches including seven cursor continuations, 36 returned unique conversations, two partial queries, one truncated direct window; duplicate CTX5-002 held. 57 summaries remain across twelve releases. No raw chats or automatic training rights.

## R60 coverage check (30 Dec 2026)
[Coverage audit](research_coverage_r60.json): 12 targeted searches, seven cursor continuations, 17 distinct conversations, one direct nontruncated source; duplicate CTX3-004 held. 57 summaries across twelve releases. No raw chats or automatic training rights.

## Screened v13 supplement (30 Dec 2026)
[One new screened production economics concept](research_directions_v13.jsonl), [manifest](research_directions_v13_manifest.json), [validator](verify_research_directions_v13.py). 58 across thirteen separate releases, one direct nontruncated source; commercial details and financing excluded. Not full account export or training rights.

## Screened v14 supplement (30 Dec 2026)
[New screened energy/air quality research concept](research_directions_v14.jsonl), [manifest](research_directions_v14_manifest.json), [validator](verify_research_directions_v14.py). 59 across fourteen releases; no process instructions, commercial/private details, full export or training rights.

## R63 — screened coverage and charitable-reserve distinction
- [Coverage audit](coverage-audit-r63.json) — six searches, five distinct conversations, 26 remaining cursors; no new record, dataset still 59/14, no account-wide export.
- [Applied CTX5-003: restricted vs free reserves](../../research/datasets/LM-CHARITABLE-RESERVES-SCOPE-R63.json) — Charity Commission (England/Wales), [CC19 §3.1](https://www.gov.uk/government/publications/charity-reserves-building-resilience-cc19/charities-and-reserves), synthetic total100/free20; no actual funds or legal advice. [Reproduce](../../research/verify_charitable_reserves_scope_r63.py).

## R64 — screened coverage and cooperative governance scope
- [Coverage audit](coverage-audit-r64.json) — seven searches, 21 distinct conversations, 24 remaining cursors; 59/14 unchanged, not complete export.
- [Applied CTX4-002](../../research/datasets/LM-COOPERATIVE-VOTE-TRANSACTION-SCOPE-R64.json) — ILO [R193](https://www.ilo.org/resource/other/r193-promotion-cooperatives-recommendation-2002) and ICA [1995 principles](https://www.ica.coop/sites/default/files/2021-11/ICA%20Guidance%20Notes%20EN.pdf#page=2) distinguish member votes, capital and patronage; hypothetical allocations differ, no actual fund or legal/financial advice. [Reproduce](../../research/verify_cooperative_vote_transaction_r64.py).

## R65 — screened coverage and event-equation falsification
- [Coverage audit](coverage-audit-r65.json) — ten exact continuations, fourteen distinct conversations; fifteen outstanding cursors; no new distinct publishable record, 59/14 unchanged.
- [Applied CTX2-009](../../research/datasets/LM-EVENT-CONFOUNDING-STRATA-SCOPE-R65.json) — Hernán and Robins [Causal Inference: What If](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/04/hernanrobins_WhatIf_26apr24.pdf#page=94); original synthetic stratified reversal, not observed outcome or causal effect. [Reproduce](../../research/verify_event_confounding_strata_r65.py).

## R66 — screened coverage and reproducibility/replication distinction
- [Coverage audit](coverage-audit-r66.json) — six searches, 24 distinct conversations, one partial query, fifteen outstanding; 59/14 unchanged.
- [Applied CTX2-010](../../research/datasets/LM-REPRODUCIBILITY-REPLICATION-SCOPE-R66.json) — National Academies [2019 methods](https://www.nationalacademies.org/read/25303/chapter/2), original synthetic replay vs new sample; AW actual public data comparison separately scoped. [Reproduce](../../research/verify_reproducibility_replication_r66.py).

## R67 — screened coverage and FAIR metadata/access distinction
- [Coverage audit](coverage-audit-r67.json) — six searches, 37 distinct conversations, one partial, 17 outstanding; 59/14 unchanged.
- [Applied CTX2-013](../../research/datasets/LM-FAIR-METADATA-ACCESS-SCOPE-R67.json) — Wilkinson et al. [FAIR principles](https://doi.org/10.1038/sdata.2016.18); machine metadata discoverability is distinct from data access, exact rights and permission. [Reproduce](../../research/verify_fair_metadata_access_scope_r67.py).

## R68 — screened coverage and typed provenance handoff
- [Coverage audit](coverage-audit-r68.json) — six calls, three continuations,25 distinct conversations,15 cursor backlog; 59/14 unchanged.
- [Applied CTX2-013](../../research/datasets/LM-PROVENANCE-ENTITY-ACTIVITY-SCOPE-R68.json) — W3C [PROV-DM §2.1](https://www.w3.org/TR/prov-dm/); toy distinct source/output entity, activity and agent attribution; no actual authority. [Reproduce](../../research/verify_provenance_entity_activity_r68.py).

## R69 — screened coverage and measurement uncertainty scope
- [Coverage audit](coverage-audit-r69.json) — six calls,22 distinct conversations,17 outstanding; unchanged59/14.
- [Applied CTX2-010](../../research/datasets/LM-UNCERTAINTY-COVARIANCE-SCOPE-R69.json) — NIST [TN1297 covariance and coverage](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-c-nist-technical-communications-program), synthetic correlated components widen/narrow scope, no actual measurement. [Reproduce](../../research/verify_uncertainty_covariance_scope_r69.py).

## R70 — screened coverage and uncertainty degrees of freedom
- [Coverage audit](coverage-audit-r70.json) — six calls, three continuations,28 conversations,19 cursors; unchanged59/14.
- [Applied CTX2-010](../../research/datasets/LM-UNCERTAINTY-DOF-SCOPE-R70.json) — [NIST TN1297 Appendix B](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-b-coverage-factors), equal synthetic combined uncertainty, different effective degrees of freedom; no actual coverage. [Reproduce](../../research/verify_uncertainty_dof_scope_r70.py).

## R71 — screened coverage and serial dependence
- [Coverage audit](coverage-audit-r71.json) — six calls, five continuations,28 distinct conversations,18 cursors; unchanged59/14.
- [Applied CTX2-010](../../research/datasets/LM-UNCERTAINTY-SERIAL-DEPENDENCE-SCOPE-R71.json) — Zhang (2006) [primary](https://doi.org/10.1088/0026-1394/43/4/S15), same synthetic sample count/marginal variance but different mean variance; no actual uncertainty. [Reproduce](../../research/verify_uncertainty_serial_dependence_r71.py).

## R72 — screened coverage and peace-first participation scope
- [Coverage audit](coverage-audit-r72.json) — six calls, four continuations,32 distinct,18 cursors,2 partial; unchanged59/14.
- [Applied CTX2-007](../../research/datasets/LM-PEACE-PARTICIPATION-DENOMINATOR-SCOPE-R72.json) — [Sieverding, Addam & Al Farran](https://doi.org/10.1371/journal.pone.0336198), [KC exact companion](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/904e5b40aa9a02750acf05ce9b646060249ea8ad/02-Design-and-Architecture/pre_feasibility/kc_community_center_final_denominator_fixture.json); public source distinct denominators and synthetic venue comparison, no actual efficacy. [Reproduce](../../research/verify_peace_participation_denominator_r72.py).

## R73 — screened v15 staged site-network research
- [v15](research_directions_v15_manifest.json) — one additional screened owner concept; 60 unique/15 releases. Six searches, four continuations,29 conversations,17 cursors, one truncated read with confirmed owner concept; no raw export or private links.
- [Applied CTX15-001](../../research/datasets/LM-PEACE-PLACE-SCOPE-R73.json) — [LDD historical irrigation appendix](https://e-library.ldd.go.th/library/Ebook/bib10580.pdf#page=66) and [KC source](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/8f9084fab339891ad7bb8c94043a4fc9dc801608/02-Design-and-Architecture/pre_feasibility/kc_ban_du_irrigation_administrative_scope_fixture.json), synthetic site transfer gate, no permission or efficacy. [Reproduce](../../research/verify_peace_place_scope_r73.py).

## R74 — screened coverage and public-works event scope
- [Coverage audit](coverage-audit-r74.json) — six calls, three continuations,29 conversations,16 cursors,1 partial; unchanged60/15.
- [Applied CTX15-001](../../research/datasets/LM-PEACE-PROCUREMENT-STAGE-SCOPE-R74.json) — public-source [KC exact record](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/0f19f84d16a18354313ba834b00cf9264b8d7819/02-Design-and-Architecture/pre_feasibility/kc_ban_du_public_works_stage_scope_fixture.json) and synthetic lifecycle event-identity checks; no actual access or permission. [Reproduce](../../research/verify_peace_procurement_stage_r74.py).

- [R81 coverage audit](coverage-audit-r81.json): 6 searches, 2 continuation cursors exhausted, 21 distinct conversations, 1 current cursor; 60/15 unchanged, account coverage incomplete.

- [R82 coverage audit](coverage-audit-r82.json): 6 searches, 1 continued, 29 distinct, 2 current cursors; 60 screened/15 unchanged.

- [R83 coverage audit](coverage-audit-r83.json): 6 searches, 2 continued, 16 distinct,1 current cursor;60/15 unchanged.

- [R84 coverage audit](coverage-audit-r84.json): 6 searches,1 continued,12 distinct,1 current cursor;60/15 unchanged.

- [R85 coverage audit](coverage-audit-r85.json):6 searches,1 continued,19 distinct,0 current cursor;60/15 unchanged, account coverage incomplete.

- [R86 coverage audit](coverage-audit-r86.json):6 new searches,13 distinct,1 current cursor;60/15 unchanged, account coverage incomplete.

- [R87 coverage audit](coverage-audit-r87.json):6 searches,1 continued,17 distinct,1 current cursor;60/15 unchanged.

- [R88 coverage audit](coverage-audit-r88.json):6 searches,1 continued,13 distinct,0 current cursor;60/15 unchanged.

- [R100 screened coverage audit](coverage-audit-r100.json): 60 records / 15 immutable releases unchanged; 6 searches, 21 distinct conversations visible, one current cursor and one partial held. Not complete account export.

- [R101 screened coverage audit](coverage-audit-r101.json): 60 records / 15 releases unchanged; five searches, 14 distinct conversations, one current cursor and one partial. Not complete account export.

- [R102 screened coverage audit](coverage-audit-r102.json): 60 records / 15 releases unchanged; five searches, 17 distinct conversations, two current cursors and one partial. Not complete account export.

- [R103 screened coverage audit](coverage-audit-r103.json): 60 records / 15 releases unchanged; five searches, 14 distinct conversations, no current cursor and one partial. Not complete account export.

- [R104 screened coverage audit](coverage-audit-r104.json): 60 records / 15 releases unchanged; five searches, 13 distinct conversations, one current cursor and no current partial; prior exact partial held. Not complete account export.

- [R105 screened coverage audit](coverage-audit-r105.json): 60/15 unchanged; 5 searches, 12 distinct conversations, one cursor, no current partial; prior partial held. Not complete account export.

- [R106 screened coverage audit](coverage-audit-r106.json): 60/15 unchanged; 5 searches,18 distinct conversations,two current cursors,one partial, one targeted context confirms existing owner priority only. Not complete account export.

- [R107 screened coverage audit](coverage-audit-r107.json): 60/15 unchanged; 5 searches,26 distinct conversations,3 current cursors,1 partial. Not account-wide export.

## Screened v16 supplement (31 Dec 2026)
[Five owner-directed priority research questions](research_directions_v16.jsonl), [manifest](research_directions_v16_manifest.json), [validator](verify_research_directions_v16.py). Total 65 across 16 releases; prior 60 records and 15 release blobs preserved. SCM controls, crop-specific air-water, air-derived agricultural nutrient, specific biomass fuel-product evidence and fresh/dry Pangola candidate food ingredient. Direct visible directions only; no new account search, no raw chats, no full-account export, no training rights. Directions are not evidence of efficacy.

## Screened v17 supplement (31 Dec 2026)
[One screened research concept](research_directions_v17.jsonl) · [manifest](research_directions_v17_manifest.json) · [validator](verify_research_directions_v17.py): 66 across 17 releases, prior 16 blobs unchanged. Cellulose-to-starch product-class question, not process recipe or food safety claim. Account coverage incomplete; no raw/private data or training rights.

## Screened v18 supplement (31 Dec 2026)
[One screened energy-cost research concept](research_directions_v18.jsonl) · [manifest](research_directions_v18_manifest.json) · [validator](verify_research_directions_v18.py): 67 across 18 releases, prior 17 blobs unchanged. Air-nutrient cost sensitivity, not actual fusion, prices, or fertilizer production. No raw/private data or training rights.

## Screened v19 (31 Dec 2026)
[Screened nutrient/water delivery question](research_directions_v19.jsonl) · [manifest](research_directions_v19_manifest.json) · [validator](verify_research_directions_v19.py): 68 across 19 releases; prior 18 exact blobs preserved. Qualify nutrient and water endpoints separately, no procedures or actual use. Incomplete coverage; no raw data or training rights.

## R125 coverage audit (31 Dec 2026)
[Coverage audit](coverage-audit-r125.json): both R124 targeted search continuation cursors exhausted, duplicate concepts held. 68 screened directions/19 releases remain, no new record or full-account export.

## R126 coverage audit (31 Dec 2026)
[Coverage audit](coverage-audit-r126.json): three targeted searches, one new continuation cursor, existing topics overlapped. 68 screened summaries across 19 releases unchanged; no new direct source window or full-account export.

## v20 screened supplement (2026-12-31)

69 combined records across 20 releases, 19 prior releases byte-pinned. [Manifest](research_directions_v20_manifest.json), [abstract institutional capital-source matching direction](research_directions_v20.jsonl), [verification](verify_research_directions_v20.py). One complete owner message; truncated neighboring context and commercial details excluded. Not an account export, financial service or training authorization.

- R128 coverage-only pass: [audit](coverage-audit-r128.json), three new queries, one direct owner message overlapping existing saline-water concept. 69 records across 20 prior unchanged releases. No raw publication or complete account export.

## v21 screened supplement

70 combined records across 21 releases, 20 prior releases byte-pinned. [Manifest](research_directions_v21_manifest.json), [abstract benign agricultural open machinery research direction](research_directions_v21.jsonl), [verification](verify_research_directions_v21.py). No machine specifications, raw chat or full-account export.

## v22 screened supplement

71 combined records across 22 releases; 21 prior byte-pinned. [Manifest](research_directions_v22_manifest.json), [abstract institutional buyer-linked capacity research](research_directions_v22.jsonl), [verification](verify_research_directions_v22.py). No actual financial service, business details, raw chat or complete account export.

## v23 screened supplement

72 combined records across 23 releases, 22 prior byte-pinned. [Manifest](research_directions_v23_manifest.json), [abstract integrated rice storage and drying research](research_directions_v23.jsonl), [verification](verify_research_directions_v23.py). No design specifications, raw history or full-account export.

## v24 screened supplement

73 records across 24 releases, 23 prior unchanged. [Manifest](research_directions_v24_manifest.json), [BitNet compatibility research question](research_directions_v24.jsonl), [verification](verify_research_directions_v24.py). No code, weights, raw chat, redistribution or training authorization.

## v25 screened supplement

74 records/25 releases, 24 older releases unchanged. [Manifest](research_directions_v25_manifest.json), [indoor Pangola drying research](research_directions_v25.jsonl), [verification](verify_research_directions_v25.py). No machine specs, raw chats or full-account export.
