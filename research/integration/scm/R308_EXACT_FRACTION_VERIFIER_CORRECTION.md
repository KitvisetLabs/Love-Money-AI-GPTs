# R308 exact Fraction verifier correction

Research-owner: Kanutsanan Pongpanna

[Initial CI](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/actions/runs/53282023036/job/165006683171) failed step562 at exact witness comparison. Clipping constants previously could result in int/int division and floating-point coercion. Use exact Fraction constants/divisor; no model or witness data change, no numerical tolerance or weakened assertion. Retain initial negative CI. Re-run all 80 exact profiles in unchanged workflow. No physical claim.
