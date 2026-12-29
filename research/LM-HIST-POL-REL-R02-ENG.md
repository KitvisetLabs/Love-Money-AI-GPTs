# LM-HIST-POL-REL-R02-ENG — Charter, money and institutional power in medieval England

**2026-12-29 | bounded primary-text comparison | no historical economic measurements or new causal finding.**  
Read [owner scope](OWNER_SCOPE_AND_READINESS.md) and [LM-R01](LM-R01_EVIDENCE_PACKET.md) first. This is one England case, not a general European or world history. [Machine-readable register and fixtures](datasets/LM-HIST-POL-REL-R02-ENG.json).

## Question and sources

How did a particular negotiated royal charter describe obligations, credit enforcement, distribution and the relationship of political and ecclesiastical institutions? Compare the **1215 charter** and the **1225 text confirmed by Edward I in 1297**, rather than treating all Magna Carta versions as identical.

1. [Magna Carta (1215), University of Minnesota Law Library](https://librarycollections.law.umn.edu/magnacarta/mc_english.php/bib.php), charter of King John and participants; translation from G. R. C. Davis, British Library revised edition (1989). Editorial note distinguishes clauses omitted in 1225. Host mentions Creative Commons without specifying variant and shows British Library Board copyright (1995); link and original paraphrase only.
2. [Magna Carta Translation, US National Archives](https://www.archives.gov/exhibits/featured-documents/magna-carta/translation.html), Edward I confirmation of Henry III charter, 1297 incorporating 1225 text. Translation Professor Nicholas Vincent, © Sotheby's Inc. 2007. Link and original paraphrase only; not an open-source translation claim.

Checked 2026-12-29. Document clauses represent formal legal language and negotiation, not proof of practical enforcement, distribution or motive. No source translation/scan is copied into the dataset.

## Result: versioned institutional evidence

The 1215 text's clauses 1, 9–12 and 14 address ecclesiastical autonomy, rules about debt and security, provisions for minors and widows, and consultation on specified levies. It names distinct institutional actors and affected parties. The provisions in 10/11 were framed partly through a historical creditor classification by religion; clause 11 also extends its rule to other creditors. That distinction is recorded as historical legal context, never as an inference about a religious community, inherent traits, coordinated motives or modern people.

The confirmed 1225 charter addresses ecclesiastical custodianship and land-transfer constraints (5 and 36). Clause 37 states a fractional grant of movable wealth in connection with the charter's liberties; its parties include ecclesiastical and secular actors. This gives a specific documentary instance of the interaction between royal authority, finance and the institutions of religion. It does not prove that all parties consented alike, whether tax was collected, who actually bore the burden or how institutions behaved.

The 1215 edition's editorial note marks clauses 10–12 and 14 as omitted from 1225. The register records this as a **version-comparison observation**, not a conclusion that all protections ceased or all later practices changed. Eight claim records preserve source/version, exact clause locator, claim class, scope limit and next task.

## Bounded event equation: clause 37 (not a universal formula)

Per [LM-028, pp. 1–2](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/methods/LM-028-event-equation.jsonl) and the interdisciplinary owner scope, formulate a specific event model. For a hypothetical nonnegative assessed movable-goods base A in arbitrary currency units, the stated fraction implies a hypothetical amount **T=A/15**. Both A and T have the same unit. The fraction is the source's text; all bases are made up. No historical assessment, exemption, payment or collection amount was verified.

| Assumed eligible base A | Hypothetical assessed amount T | Actual collection |
|---:|---:|---|
| 0 | 0 | unknown |
| 15 | 1 | unknown |
| 150 | 10 | unknown |
| 1,500 | 100 | unknown |

Four multiplication-reversal checks passed with synthetic values (JavaScript arithmetic check; Python validator to be checked by CI). Inputs that are controllable **in the illustration** (A) are not treated as controllable by historical actors. Unknowns: scope of assessed property, exemptions, compliance, valuation, records of actual collection, date and distribution. If those differ from the simplified base, this equation cannot determine real receipts.

Hypothesis for next research: negotiated rights and levies may reflect interactions of political dependence, credit, institutional property and social protection; test distinct alternatives with estate records, court cases, tax assessments and comparative charters. Do not assume hidden motives. This formula cannot quantify political or spiritual power, or predict history. No Sacred Ceiling equation is substituted as a general law. Neutral learning here means recording negative evidence, contradictory documents, absent data and jurisdiction/version boundaries.

## Eight-lane checkpoint and handoff

- LM-HIST / LM-POL: advanced bounded charter-version and institutional source comparison (text only); next historical assessments/court accounts.
- LM-SOC / LM-REL: advanced textual household protections and religious institutions, not measured outcomes; compare actual cases and institutional records.
- LM-MODEL: four synthetic event-specific arithmetic checks. No empirical model or causal test.
- LM-AI: advanced machine-readable evidence locators/version structure, no AI benchmark.
- LM-ATH: open; metaphysical assertions and behavioral effects were not examined in this packet. Maintain owner terminology, learning to know without imposed belief, non-domination and independent operational definitions.
- LM-FUT: open; no design or modern policy recommendation follows from medieval charter wording.

Run `python research/verify_research_register.py` from repo root. The existing R01 validations remain unchanged; R02 validation is additional. Then reproduce the eight claim locations directly in the two versions and check source editions/rights. New work should locate an independently dated tax assessment or debt/estate litigation in England and extract assessment, exemptions, payments and outcome with source-local definitions, before any historical numerical estimate. Cross-link Lokathibodi's Book III/IV thematic ranges as research support, not canon or a new chapter assignment.
