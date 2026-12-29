# Field dictionary — LM-R01

claim-register.v1.jsonl: one UTF-8 JSON object per claim. id (unique), source_type (external/project_corpus), source_url (pinned or canonical), locator (page or paragraph object / external section), domain, classification, claim_th (paraphrase), scope_limit_th, next_action_th, rights, checked_on. External entries include author/title; local include source_id/source_title. Classification: historical_source, institutional_explanation, institutional_historical_account, survey_data_source, doctrinal_or_textual, owner_concept, methodology, hypothesis, unsupported_supernatural_claim, unverified_claim, illustrative_calculation. Each expresses the exact source's scoped claim or type, not blanket acceptance.

source-map.v1.json: routes 29 manifest source IDs into one or more of eight lane IDs; all assignments need human review, including OCR, encoding and empty sources. illustrative-models.v1.json records synthetic examples only. Every reused external result must have point-of-use attribution and source URL, version/license/date when appropriate. No blanket relicensing of content.

## R02 bounded packet schema

`datasets/LM-HIST-POL-REL-R02-ENG.json` holds packet/version/date, source records (creator, title, exact source URL, version, rights, date), individually located historical/legal claims with period/region, classification, lane IDs, claim, limit and next action, synthetic event-specific expression and fixtures, and eight explicit lane statuses. `historic_legal_text` marks wording only; `version_comparison` marks comparison of document/edition features. These are not empirical causal claims. R01 inputs and validator remain in place.

## R03 administrative packet
`datasets/LM-HIST-POL-REL-R03-1225-ADMIN.json` contains primary-source catalogue identifiers and translations, claim-to-source links, `accounting` (nominal schedule, receipts and arrears deliberately null), `illustrative_event_model` (synthetic units and exclusions; receipts deliberately null), eight lane records. No historical receipt series or causal estimate.
