# R32: Elephantine legal oaths, withdrawal and documentary inheritance

Input 460f690e4719cfaf8f5aea0906810329599ba4bd. Four primary legal documents and one secondary date witness. Sources/versions/rights and exact line anchors in [register](datasets/LM-HIST-REL-R32.json). Only original factual paraphrase and quantities; no translation or image re-use.

- [LAND](https://elephantine.smb.museum/objects/object.php?o=309596) — James D. Moore, Verena Lepper, ERC ELEPHANTINE; Cairo JdE37107, TAD B2.2, TM89442, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; factual paraphrase and quantities only, no translation/image reuse.
- [BEQUEST](https://elephantine.smb.museum/objects/object.php?o=309598) — James D. Moore (collated/re-edited), Verena Lepper, ERC ELEPHANTINE; Cairo JdE37114, TAD B2.3, TM89443, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; factual paraphrase and quantities only, no translation/image reuse.
- [GOODS](https://elephantine.smb.museum/objects/object.php?o=309597) — James D. Moore, Verena Lepper, ERC ELEPHANTINE; Cairo JdE37112, TAD B2.8, TM89448, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; factual paraphrase and quantities only, no translation/image reuse.
- [HYR](https://elephantine.smb.museum/objects/object.php?o=308118) — Verena Lepper, James D. Moore (collated/re-edited), ERC ELEPHANTINE; Brooklyn 47.218.152, TAD B3.2, TM89453, 2022-07-29 record; CC BY-NC-SA 4.0 catalogue; factual paraphrase and quantities only, no translation/image reuse.
- [DATE_WITNESS](https://www.attalus.org/egypt/mibtahiah.html) — André Dollinger page reproduced by Attalus; cites J. B. Pritchard Ancient Near Eastern Texts p.491; Section B, page update 2020-03-30; Online access only, no reuse license established; date/edition fact only.

- R32-1 (LAND, R4–7, R11–16, date): Family oath by YHW before judges, claimant reports satisfaction; 20 karsh conditional later suit; 464 BCE catalogue.
- R32-2 (LAND, R8–11): Four adjacent property references; orientation differs from later bequest wording and must not be silently reconciled.
- R32-3 (BEQUEST, R3–11, date): Transfer to daughter and children; property measurements 13 cubits + handbreadth by 11 cubits; catalogue offers two dates 460/459 BCE, no fixed conversion.
- R32-4 (BEQUEST, R12–22): 10 karsh for stated future claims including grantor; two clauses repeat this amount, not proven cumulative.
- R32-5 (BEQUEST, R23–27): Explicit earlier Dargamana withdrawal and oath; father states document given daughter for use in a later claim.
- R32-6 (GOODS, R1–11; date; religion comment): Oath to Sati and waiver of goods claim; 5 karsh future suit penalty, not remittance. Catalogue dating conflicts with other edition. Motive for deity selection unresolved.
- R32-7 (HYR, R2–9, fragments, date): 451 BCE catalogue; 5 shekels price reported paid; 5 karsh conditional litigation penalty, distinct units and roles; unknown commodity hyr. Fragment placements uncertain.
- R32-8 (DATE_WITNESS, Section B; Pritchard p491): 440 BCE heading contradicts catalogue's 440 CE and Artaxerxes II field; textual regnal year25 retained; proposed date 440 BCE not independently recalculated.

## Actual documentary link, alternative readings

B2.3 R23–27 names the earlier B2.2 withdrawal and passes it to the daughter as future litigation evidence. This is a direct record-link, not two independent proofs of divine truth. Names of adjacent houses recur, orientation wording differs (compare B2.2 R8–11 and B2.3 R5–8); retain discrepancy and investigate orientation/translation rather than forcing a map. B2.8's catalogue date field reads 440 CE and Artaxerxes II; its body year25 and Attalus section B (cites ANET p491) suggests 440 BCE. Preserve source string and provisional normalization distinctly, pending independent calendar check. B2.8 religious commentary offers competing case-specific vs opponent identity reasons for Sati oath. Do not infer motive or practice for all members of a community. Hyr unknown commodity, no reconstruction of missing fragments.

## Event-specific conditional amounts (LM-028/029)

Nominal karsh penalties 20 land B2.2, 10 bequest B2.3, 5 goods B2.8; numerical ratios 20/10=2 and 10/5=2 compare specified karsh counts only, not risks, actual rates or payments. B2.3 repeats 10 in two trigger clauses, actual cumulative applicability unknown. B3.2 reports 5 shekels price paid and 5 karsh future claim penalty; do not equate same numeral or add different roles. The amount paid is a party assertion, independently verified amount remains null. Alternative: clauses may protect different claimants/property without stacking; seek procedure records before settling.

## Abhidhamma discipline

[Vibhaṅga vb8:1.2,8.8,14.7,16.7](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/vb/vb8_root-pli-ms.json), pinned Mahāsaṅgīti canonical Pāli SuttaCentral Bilara, supported translations CC0; locators only. Conditionality and competing reading as working method, not causal proof from religious text. Study to know, neutrality, non-domination (LM-016 ¶251/260). 

## Handoff
- LM-HIST: ADVANCED_OATH_WITHDRAWAL_AND_DOCUMENT_CHAIN — Resolve date field conflict from original calendrical edition
- LM-POL: ADVANCED_OATH_WITHDRAWAL_AND_DOCUMENT_CHAIN — Compare court/withdrawal and later title transfer
- LM-SOC: ADVANCED_OATH_WITHDRAWAL_AND_DOCUMENT_CHAIN — Trace daughter document possession and changed boundary descriptors
- LM-REL: ADVANCED_OATH_WITHDRAWAL_AND_DOCUMENT_CHAIN — Compare oath deity selection alternatives; no efficacy inference
- LM-MODEL: ADVANCED_OATH_WITHDRAWAL_AND_DOCUMENT_CHAIN — Per-case units/triggers; no aggregate penalty
- LM-AI: METHOD_HANDOFF_ONLY — Store original vs proposed normalized dates and relationship edges
- LM-ATH: METHOD_HANDOFF_ONLY — No magical proof or causal claim from religious oath
- LM-FUT: METHOD_HANDOFF_ONLY — Independent modern judicial outcome evidence

Run `python research/verify_research_register.py`; structure, ratios and null checks only, not historical interpretation. Next compare B2.3 alternate calendrical date and boundary language against other editions, then search actual suit records.
