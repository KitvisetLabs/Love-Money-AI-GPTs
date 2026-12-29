# R33: Household property rights and dowry reconciliation

Input 21205f11c9322d0cd19c06dac0e1af090528f03b. Three primary documents plus two edition notes; source/creator/rights and exact line references in [register](datasets/LM-HIST-REL-R33.json). No translated passage or image copied.

- [USUFRUCT](https://elephantine.smb.museum/objects/object.php?o=309595) — James D. Moore, Verena Lepper, ERC ELEPHANTINE; Cairo JdE37106, TAD B2.4, TM89444, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; independently phrased factual observations only.
- [MARRIAGE](https://elephantine.smb.museum/objects/object.php?o=308130) — James D. Moore, Verena Lepper, ERC ELEPHANTINE; Cairo JdE37110, TAD B2.6, TM89446, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; independently phrased factual observations only.
- [TRANSFER](https://elephantine.smb.museum/objects/object.php?o=308128) — James D. Moore, ERC ELEPHANTINE; Cairo JdE37108, TAD B2.7, TM89447, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; independently phrased factual observations only.
- [WEIGHTS](https://www.posenlibrary.com/entry/donors-yhw-and-other-deities-elephantine) — Posen Library editors, translation credited Bezalel Porten; C3.15 editorial weights note, Porten/Yardeni 1999 pp228,234; Public access, translation permission specific to publisher; factual unit relation only.
- [ALT](https://www.attalus.org/egypt/mibtahiah.html) — André Dollinger; H. L. Ginsberg translation section A citing J. B. Pritchard ANET p222; Section A/C, site 2020-03-30; Open access page, reuse rights unverified; facts only.

- R33-1 (USUFRUCT, R1–7): Explicit prior grant to daughter, son-in-law build/live but no alienation; joint children future rights. Catalogue date 460 BCE, regnal year6; dimensions 13 cubits+handbreadth by 11.
- R33-2 (USUFRUCT, R8–V4): Two separation cases differ; reclaim case half/half subject to improvements and children, conditional grantor suit 10 karsh.
- R33-3 (MARRIAGE, R4–16 and summary): Body 5 shekels mohar vs summary 10; eight priced entries plus unpriced goods; added entries and disturbed fragments. Total 6 karsh 5 shekels 20 hallurs.
- R33-4 (MARRIAGE, R17–36, date metadata): Childless inheritance alternative; divorce terms differ 7 shekels+2 quarters vs loss of mohar; three 20 karsh conditions; body year16 restored vs date table year7 and alternate year20 noted, unresolved.
- R33-5 (TRANSFER, R1–12): Year19; father says consumed daughter's goods, could not repay and transfers house for goods valued 5 karsh; prior Meshullam document delivered; future claim 10 karsh.
- R33-6 (TRANSFER, R13–20): Temple and priest boundary descriptors; the deity spelling/name reading uncertain; author signs witness section; no uniform religious motive.
- R33-7 (WEIGHTS, C3.15 editorial note): 10 shekels per karsh, 40 hallurs per shekel; quarter 1/4 shekel model; apply nominal units only, no grams or purity conversion.
- R33-8 (ALT, Sections A and C): Section A alternate reading 8 cubits+handbreadth by 11 versus catalogue 13; section C gives 5 shekel mohar; no independent date calendar verification.

## Conditional rights and actual counterexample

B2.4 explicitly references grant to daughter (compare R32 B2.3), but occupancy/building rights limited to son-in-law and joint children eventual rights; separation counterexamples distinguish wife leaves vs reclaim and half shares. Do not treat all possession as title. B2.7 gives house as repayment in kind, with prior deed and 5 karsh goods valuation against 10 karsh potential suit penalty, not a cash exchange. Temple proximity and priest boundary descriptor have no religious-causal implication. Alternative measurement B2.4 13 cubits+handbreadth versus Ginsberg 8+handbreadth, same width 11; do not compute actual area before resolving. B2.6 remains date unresolved, body restored year16 vs metadata year7/alternate year20.

## Nominal account reconciliation (LM-028/029)

Conditional nominal 10 shekels/karsh, 40 hallurs/shekel, 4 quarters/shekel. B2.6 R6–13 valued entries in shekels: 12+28+8+7+1.5+1.5+2+0.5=60.5 (2420 hallurs). R14 stated total 6 karsh+5 shekels+20 hallurs=65.5 (2620). Body R5 5 shekel mohar yields 65.5 exactly; catalogue summary 10 gives 70.5 (2820), difference 5 shekels. This tests arithmetic fit and makes summary amount a counterexample, not proof of the amount physically received or a guarantee that omitted items were zero. Unpriced bed/other goods retained separate. B2.6 contingent divorce and expulsion penalties not included. Actual implementation unknown.

## Abhidhamma method

[Vibhaṅga vb8:1.2,8.8,14.7,16.7](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/vb/vb8_root-pli-ms.json) Mahāsaṅgīti canonical Pāli, SuttaCentral Bilara pinned; supported translations CC0; locators only. The practice is condition / alternative / revision, study to know and non-domination (LM-016 ¶251/260). No inference of ancient influence or religious efficacy.

## Handoff
- LM-HIST: ADVANCED_HOUSEHOLD_RIGHTS_AND_DOWRY_RECONCILIATION — Collate edition variants and date, temple boundary independently
- LM-POL: ADVANCED_HOUSEHOLD_RIGHTS_AND_DOWRY_RECONCILIATION — Court implementation of restrictions and branch
- LM-SOC: ADVANCED_HOUSEHOLD_RIGHTS_AND_DOWRY_RECONCILIATION — Gender and property rights in this household only
- LM-REL: ADVANCED_HOUSEHOLD_RIGHTS_AND_DOWRY_RECONCILIATION — Temple boundary not religious authority or causality
- LM-MODEL: ADVANCED_HOUSEHOLD_RIGHTS_AND_DOWRY_RECONCILIATION — Keep item, mohar and contingent penalty categories separate
- LM-AI: METHOD_HANDOFF_ONLY — Store quantities with alternative source layer, missing dates
- LM-ATH: METHOD_HANDOFF_ONLY — No spiritual efficacy or status inference
- LM-FUT: METHOD_HANDOFF_ONLY — Compare modern family law independently, with jurisdiction/time

Run `python research/verify_research_register.py`. Test arithmetic and distinction only. Next compare actual edition Cowley 15 with restored date and added cash/shekel readings; do not force consensus.
