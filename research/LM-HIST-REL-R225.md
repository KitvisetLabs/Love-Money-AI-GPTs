# LM-HIST-REL-R225 — ทะเบียนที่ดินศาสนาและค่าเช่าคาดการณ์ / Sacred land and estimated rent

Research-owner: Kanutsanan Pongpanna · 2026-12-31

Read R224, owner source map and [machine packet](datasets/LM-HIST-REL-R225.json); Ptolemaic Kerkesoucha/Kerkeosiris registers, ancient scope only. The documents label arouras (area) and artabas (grain); these are not modern units or proven receipts.

- DDbDP contributors; P.Tebt. 1 63 Ro edition metadata: [pinned TEI](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/3/3699.xml) ([Papyri.info](https://papyri.info/current/3699)); blob `b2071a48fad275ad25727470c27b1e931430749d`; CC BY 3.0 as declared in TEI.
- DDbDP contributors; P.Tebt. 1 64 edition metadata: [pinned TEI](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/3/3700.xml) ([Papyri.info](https://papyri.info/current/3700)); blob `2d367348dbc7aaad628f73f74f77eb56dfc253d5`; CC BY 3.0 as declared in TEI.
- DDbDP contributors; P.Tebt. 1 66 edition metadata: [pinned TEI](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/3/3702.xml) ([Papyri.info](https://papyri.info/current/3702)); blob `33365e40fe966d3197d50eda8534ea3f70c61e59`; CC BY 3.0 as declared in TEI.
- DDbDP contributors; P.Tebt. 1 67 edition metadata: [pinned TEI](https://github.com/papyri/idp.data/blob/39a766f1c269cda5046e4e59bcce16f5a5774abe/DDbDP/3/3703.xml) ([Papyri.info](https://papyri.info/current/3703)); blob `40671dce419995f2e622e1aa5863f8e912190c74`; CC BY 3.0 as declared in TEI.

## Results

- TM3699 lines 5–31: eight holder-related amounts total 141½; the dedication years 41/42 report 100+30=130, but crop labels 85+9+6+25=125 vs printed 130 (difference 5). Lines 45–46 list 6+3+5=14 vs printed 13; retain both. Repeated 130 in R224 is not a new transfer.
- TM3700 lines 1–3: restored 141½ less restored abandoned vineyard 20 gives 121½, whereas restored grain area is 121¼. Difference ¼ is not an inferred omitted plot. Separate manuscript; no identical title claim.
- TM3702 lines 3–27: added area 14¼+14¾+10+39=78 and rent labels 61¼+42+40+60=203¼; year 49 area 1230¾ plus 78 =1308¾; rent 5071⅓+203¼=5274 7/12 (one correction in line18, not duplicate). Year 50 deduction repeats those amounts; 7×6½=45½; at 4+½+⅓+1/12, rate product 223 17/24 versus printed 223⅔, difference 1/24. Printed reallocation subtraction leaves area 1185¼ and rent 4847⅔. These are administrative valuations; actual collections null.
- TM3703 lines 15–27: 809 estimate less 38+7 seed=764; five offset labels sum 764, not additional receipts. Lines 6–7 and 65–66 repeat 4642 1/12 but wheat label differs by 2; literal same-unit trial sums 4651 1/12 and 4653 1/12 (differences 9 and 11), cannot validate conversion of copper label; missing/restored text respected. No adjudication of correct amount.

Reproduce: `python research/verify_research_register.py` validates exact source blobs, anchor tokens and rational controls. Next: independent receipts, alternate readings and corrections; do not treat repeated account totals as transactions. Abhidhamma ethical lens: distinguish designation, intention, and observed event; no spiritual causal assertion.
