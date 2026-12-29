# R35: Persepolis religious commodity exchanges and contextual ratios

Input 823b1872c94c5b6d3971cf3eaea91dad4f9fc120. This packet opens a distinct regional evidence series in Achaemenid Persia, not another Elephantine family dossier. Richard T. Hallock, [Persepolis Fortification Tablets](https://isac.uchicago.edu/publications/persepolis-fortification-tablets), OIP92 (1969), DOI 10.83354/9b6c-t494, publisher CC BY-NC-ND 4.0. Primary tablet edition locators in [register](datasets/LM-HIST-REL-R35.json). Only factual observations, quantities and original analysis; no copying or adapting protected translations/transcriptions/images.

- [PF352](https://oi.uchicago.edu/sites/default/files/uploads/shared/docs/oip92.pdf#page=164) — Persepolis Fortification Tablets, OIP92 (1969), DOI 10.83354/9b6c-t494; PF352 pp153–154; CC BY-NC-ND 4.0 publisher; factual quantities and independently authored analysis only; no translation, transcription or image reproduction.
- [PF362](https://oi.uchicago.edu/sites/default/files/uploads/shared/docs/oip92.pdf#page=165) — Persepolis Fortification Tablets, OIP92 (1969), DOI 10.83354/9b6c-t494; PF362 p155; CC BY-NC-ND 4.0 publisher; factual quantities and independently authored analysis only; no translation, transcription or image reproduction.
- [PF363_367](https://oi.uchicago.edu/sites/default/files/uploads/shared/docs/oip92.pdf#page=166) — Persepolis Fortification Tablets, OIP92 (1969), DOI 10.83354/9b6c-t494; PF363,364,365,366,367 p156; CC BY-NC-ND 4.0 publisher; factual quantities and independently authored analysis only; no translation, transcription or image reproduction.
- [COMPARISON](https://oi.uchicago.edu/sites/default/files/uploads/shared/docs/oip92.pdf#page=27) — Persepolis Fortification Tablets, OIP92 (1969), DOI 10.83354/9b6c-t494; Editorial comparison p17; CC BY-NC-ND 4.0 publisher; factual quantities and independently authored analysis only; no translation, transcription or image reproduction.
- [SEMANTICS](https://oi.uchicago.edu/sites/default/files/uploads/shared/docs/oip92.pdf#page=28) — Persepolis Fortification Tablets, OIP92 (1969), DOI 10.83354/9b6c-t494; Editorial discussion p18; CC BY-NC-ND 4.0 publisher; factual quantities and independently authored analysis only; no translation, transcription or image reproduction.

- R35-1 (PF352, lines 1–16): Year22, 80 BAR grain exchanged for 8 sheep, priest Ururu; four allocations each 2, named recipient/site readings partly uncertain.
- R35-2 (PF362, lines 1–8): Year22, 40 BAR grain exchanged for sheep, count of sheep not given; seal and left edge damage.
- R35-3 (PF363_367, PF363 lines 1–10): Year23 30 BAR and 3 sheep, Manyakka and Aksimasra, Pumu; uncertain shrine reading, seal154.
- R35-4 (PF363_367, PF364 lines 1–9): Year24 same quantities and named counterparties, seal154; erasures, distinguish separate record by date; actual disbursement independently unverified.
- R35-5 (PF363_367, PF365–366): PF365 quantity lost, possible seed-related presentation uncertain; PF366 200 BAR grain for ritual specified, no sheep exchange quantity.
- R35-6 (PF363_367, PF367 lines 1–11): Year24 120 BAR grain and 6 sheep; priest Kitindu, ceremony; explicit 20 BAR per sheep.
- R35-7 (COMPARISON, p17): Editor identifies five 10:1 and two 20:1 barley/sheep cases, with ceremony context for 20:1; missing PF362 sheep number not given.
- R35-8 (SEMANTICS, p18): Editor flags alternative meanings of utilization verb, including possession-related vs ritual act; commodity entry is not evidence actual spiritual outcome.

## Event-specific model (LM-028/029)

PF352 80/8=10 BAR per sheep and four groups 2+2+2+2=8; PF363 30/3=10; PF364 30/3=10; PF367 120/6=20 (also explicit in text). PF364 and PF367 both year24 but 10 vs20; this is an observed textual counterexample to common-rate assumption. Hallock p17 notes ceremony context for 20, not proof causal premium from religion. PF362 40 BAR with missing sheep count: if 10:1 then 4, if 20:1 then 2, neither established. PF365 missing grain and PF366 grain-only ritual record cannot force a ratio. Do not equate BAR with Elephantine ardab or infer silver exchange or modern price. Separately preserve repeated parties/seal vs distinct dates. No ritual efficacy assertion.

## Conditions and research method

[Vibhaṅga vb8:1.2,8.8,14.7,16.7](https://github.com/suttacentral/bilara-data/blob/995417f177901d74fd036aca3903cb9f1deff02b/root/pli/ms/abhidhamma/vb/vb8_root-pli-ms.json) canonical Mahāsaṅgīti Pāli, pinned SuttaCentral Bilara, supported translations CC0; locators only. Context, competing alternatives and explicit null outcomes, study to know/non-domination (LM-016 ¶251/260). Compare Elephantine R31 religious offerings only at institutional-record genre level, no common currency or influence assumed.

## Handoff
- LM-HIST: ADVANCED_PERSEPOLIS_COMMODITY_AND_RELIGIOUS_RECORDS — Inspect tablet witnesses and broader PF chronological context
- LM-POL: ADVANCED_PERSEPOLIS_COMMODITY_AND_RELIGIOUS_RECORDS — Track seal and administrative actors without equating offices across regions
- LM-SOC: ADVANCED_PERSEPOLIS_COMMODITY_AND_RELIGIOUS_RECORDS — Examine religious personnel and independent labor/ration evidence
- LM-REL: ADVANCED_PERSEPOLIS_COMMODITY_AND_RELIGIOUS_RECORDS — Compare ritual types and editor lexical uncertainty
- LM-MODEL: ADVANCED_PERSEPOLIS_COMMODITY_AND_RELIGIOUS_RECORDS — Test contextual rates against more cases; no imputed actual missing number
- LM-AI: METHOD_HANDOFF_ONLY — Represent source editions, missing quantity and contextual rate
- LM-ATH: METHOD_HANDOFF_ONLY — No efficacy or divine causation
- LM-FUT: METHOD_HANDOFF_ONLY — Separate modern commodities/FX from ancient ratios

Run `python research/verify_research_register.py`. Checks arithmetic/uncertainty, not ritual or material verification. Next examine PF278/588/2030 along with treasury records and alternative editions.
