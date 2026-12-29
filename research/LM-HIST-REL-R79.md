# LM HIST REL R79: numerals, local subtotal and occupational account roles

Original source study, late-antique/early-medieval Egypt. Prior R78 and integration R15 remain in place. DDbDP editions below are pinned, explicitly CC BY 3.0; analysis is new and narrowly scoped.

- [LOND1425 TM 39751](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/39/39751.xml) — DDbDP contributors; Daris revised by N. Gonis BASP 55 (2018), 297–298; DDbDP TEI CC BY 3.0 exact URI; original analysis.
- [LOND1557 TM 39831](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/39/39831.xml) — DDbDP contributors; Daris revised by N. Gonis BASP 55 (2018), 297–298; DDbDP TEI CC BY 3.0 exact URI; original analysis.
- [LOND1558 TM 39832](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/39/39832.xml) — DDbDP contributors; Daris revised by N. Gonis BASP 55 (2018), 297–298; DDbDP TEI CC BY 3.0 exact URI; original analysis.
- [DARIS41 TM 144166](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/144/144166.xml) — DDbDP contributors; Daris revised by N. Gonis BASP 55 (2018), 297–298; DDbDP TEI CC BY 3.0 exact URI; original analysis.

## Findings and countercases

1. LOND1425 line 4 records 4 + 1/3 and 5 + **2/3**, then 1, total 11. The exact XML numeric attribute supports 13/3 +17/3 +1 =11; reading the second fraction as 1/2 would instead yield 65/6. Other lines 2–3 also balance (5+4+1=10; 4+6+1=11). This is arithmetic in the account, not a reconstructed tax policy or payment confirmation; the first line is damaged.
2. LOND1557 recto column 1 lines 1–15: 13 amounts of 1/12 and two of 1/24 give 7/6 solidi for that column only. Verso column 2 has erased entries 29–30, including 1/64, not to be included in live subtotal. Two explicit priest titles in verso col1 do not establish that the institution collected every entry or that an unknown row is zero.
3. LOND1558 recto col1 line5 has 1/6 plus a separate exchange phrase with 1/3; do not automatically add both, as the role of each requires philological review. Lawyer (recto 1.13), leather-worker (recto 2.12), priest and bronze-worker (verso 1) coexist. Occupation labels do not imply rank, spiritual efficacy, or causal differences in amount.
4. DARIS41 line5 encodes numeric attribute **68** but displays ξθ (69); line4 is erased and contains divergent editorial readings. No fixed deduction or cash balance inferred. Gonis-revised line6 lemma omits 1/2 found in alternate reading, independent ambiguity. Bishop-associated recipients appear in line14; no inference of actual settlement.

## Method and continuation

Treat each source-specific equation and written role as a condition of a particular account, rather than generalized financial law. Abhidhamma's polarity/alternative examination is a research procedure, not a historical identification: change the candidate reading, inspect the counterexample, preserve both if unresolved. LM-028 event-specific model and LM-029 Sacred Ceiling remain author concepts, not actual payment formulas or supernatural power. Verify JSON and source anchors via `python3 research/verify_research_register.py`. All eight lane next actions are carried in the linked [structured record](datasets/LM-HIST-REL-R79.json). Next compare another edition for DARIS41 glyph/attribute and independent receipt endpoints, no automatic normalization.
