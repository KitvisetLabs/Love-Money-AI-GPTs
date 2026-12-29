# LM-HIST-POL-R06 — Tax consent as a contested documentary claim
2026-12-29 • input `33682c907fe290b78cfdbe7fc6f405d1a75f5a46` • England 1295–1297, distinct sequel to 1297–1306 R05.

This packet studies three **new** primary document excerpts: [1295 parliamentary tax appointment](https://www.nationalarchives.gov.uk/image/2a055c68-560a-42e5-8cff-ae8d10110de2/), [August 1297 baronial statement](https://www.nationalarchives.gov.uk/image/ab6546ac-a9eb-434e-aa2e-a9525e5983bf/), [1297 royal address](https://www.nationalarchives.gov.uk/image/2ab8f375-02cf-4e22-8da4-306c41bd8986/). [Collection](https://www.nationalarchives.gov.uk/education/teaching-resources/magna-carta-1259-1306/). Credits to original issuers and TNA translated editions, exact catalogue IDs in register; [rights](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/use-of-the-national-archives-materials/), no scans or long translations reprinted. The TNA source title calls the Earl of Hereford Henry de Bohun while translation calls him Humphrey; do not resolve without the original and authoritative catalogue. This text-specific uncertainty is retained.

Creator's LM-016 ¶251 and 260 directs seven-book Abhidhamma use, learning to know, equanimity and non-domination; LM-028 p1 event-specific variables. [R04 owner locators](LM-ABHIDHAMMA-R04.md). Doctrine: [Vibhaṅga13](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/vb/vb13_root-pli-ms.json) and [Paṭṭhāna1.1](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/patthana/patthana1/patthana1.1_root-pli-ms.json), Mahāsaṅgīti edition, SuttaCentral Bilara contributors; [license](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/LICENSE.md) applies CC0 to supported translations, other rights retained. The doctrinal ethical lens (A06–A07, equanimity/non-hostility) means maintain rival accounts rather than score ruler/protester motives. Conditionality (A08–A11) motivates questions about evidence dependencies; it is not a model coefficient nor historical causation.

| Claim | Source / event | Code | Observation |
| --- | --- | --- | --- |
| C1 | TNA-C66-115 / 1295-RUTLAND | approval_reported | Appointment record states parliamentary agreement to tax; not independently verified participation in vote. |
| C2 | TNA-C66-115 / 1295-RUTLAND | administrative_delegation | Two named persons appointed for Rutland assessment and collection; one is Weston parish cleric. |
| C3 | TNA-E159-70 / 1297-PROPERTY-WOOL | approval_reported_indirect | Baronial protest reports collection orders asserted assent; original orders not directly read in this packet. |
| C4 | TNA-E159-70 / 1297-PROPERTY-WOOL | explicit_dispute | Baronial statement disputes previously asserted consent for property and wool taxation. |
| C5 | TNA-E159-70 / 1297-PROPERTY-WOOL | claimed_burdens | Protest links taxation without consultation to rights and inheritance concerns; not measured distributional impact or a verified voice of all. |
| C6 | TNA-C66-117 / 1297-PROPERTY-WOOL | royal_justification | Royal address invokes religious honor and general welfare, and presents the ruler's account of dispute; public rhetoric is not verified motive or assent. |
| C7 | TNA-C66-117 / 1297-PROPERTY-WOOL | institutional_correspondence | Public address includes correspondence on voluntary versus required service and office roles; this is distinct from tax receipt or proof of assent. |


The 1295 instrument describes agreement and names two assessment/collection officials, one clerical; it does not report a tax rate or money received. In 1297 the baronial statement reports a claimed assent in orders and disputes it; both claims are in the same source, not two independent witnesses. The public royal address adds rhetorical and institutional context, not direct proof of consent. 1295 Rutland and the 1297 levy are distinct, so do not treat these as repeated measurements of one intervention.

## Documentary event model
For a single dated tax event, define A=presence of a report of assent; D=presence of explicit dispute. Both are Boolean **text evidence codes**, not measures of real public agreement. The four combinations can be tested without pretending to estimate a probability:
| A | D | Classification |
| --- | --- | --- |
| false | false | UNKNOWN |
| true | false | APPROVAL_REPORTED_ONLY |
| false | true | DISPUTED_ONLY |
| true | true | CONTESTED_IN_RECORDS |

| Event | Classification | Actual consent |
| --- | --- | --- |
| 1295-RUTLAND | APPROVAL_REPORTED_ONLY | unknown; needs independent evidence |
| 1297-PROPERTY-WOOL | CONTESTED_IN_RECORDS | unknown; needs independent evidence |

Independent documentation of historical agreement requires original writ, parliamentary roll and provenance; document implementation needs assessment and receipt rolls. Unknown amounts and actual consent remain null. No coercive targeting, moral scoring, or claims of supernatural effects.

## Eight lane handoffs
| Lane | Status | Next |
| --- | --- | --- |
| LM-HIST | ADVANCED_DOCUMENTARY_CASE | Find independent clerical and county records, verify date/version. |
| LM-POL | ADVANCED_DOCUMENTARY_CASE | Separate Crown command, church authority, and implementation. |
| LM-SOC | ADVANCED_DOCUMENTARY_CASE | Check reported vulnerability against assessment and receipt data; no mind inference. |
| LM-REL | ADVANCED_DOCUMENTARY_CASE | Compare independent religious doctrines and local ecclesiastical records; no historical Buddhist influence claim. |
| LM-MODEL | ADVANCED_DOCUMENTARY_CASE | Model dated institutional pathway only after defining observed amounts and variables; no doctrinal coefficient. |
| LM-AI | REPRODUCIBLE_SOURCE_LINKAGE | Build retrieval tests distinguishing claim classes and source IDs, no benchmark claim. |
| LM-ATH | PRIMARY_TEXT_COMPARISON | Study ethical/intentional doctrinal questions and non-domination; external supernatural claim unverified. |
| LM-FUT | INTERPRETIVE_QUESTION_ONLY | Future payment governance must use separate policy/data/rights; historical comparison not a policy causal claim. |

[Structured register](datasets/LM-HIST-POL-R06.json); `python research/verify_research_register.py` checks seven source-linked claims and the two-event, four-state coding without invented receipts. Next acquire original orders (especially 1297 assent claim), parliamentary and county rolls. Do not erase contradictory evidence.
