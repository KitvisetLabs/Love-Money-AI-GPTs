# R253 CI correction

Research-owner: Kanutsanan Pongpanna. Initial root 43f55124339dd4cc0ff49225084eeb20f0465a14 run53160633322/job164620168022 failed in R330 verifier with TypeError Fraction object not callable: function H was shadowed by the upper root bracket variable H. Rename only function hhi and calls; no numerical evidence, tests, guards or assertions changed. Original immutable failed run preserved. R253 integration and handoff snapshots remain exact; corrected verification runs on this child commit.
