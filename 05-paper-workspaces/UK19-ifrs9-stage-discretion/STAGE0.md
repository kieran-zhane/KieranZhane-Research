# UK-19 (CR-4) Stage-0 identification gate, run 2026-07-20

Verdict: PASS, with one recorded design narrowing.

Script: code/00_stage0.py (deterministic, no randomness). Machine-readable
results: results/stage0.json. Data: six EBA transparency-exercise vintages
(2020 autumn through 2025) downloaded open from eba.europa.eu, ~782 MB, see
data/raw/DATA-MANIFEST.md.

## What was checked and what the data showed

A. Existence and coverage. Every vintage loads in pandas and carries the
IFRS 9 stage machinery. The core stage panel lives in tr_oth (Financial
assets template): gross carrying amount and accumulated impairment on loans
and advances at amortised cost, by stage 1/2/3, bank by quarter, in all six
vintages (123/110/115/113/113/108 banks per vintage). The tr_cre NPE template
carries performing/non-performing with an of-which-stage-3 split by exposure
class in all vintages, and the full stage split by exposure class in TE2025
only.

B. Panel continuity and joinability. Pooled reference dates 2020-03 through
2025-06: 22 contiguous quarters. 99 to 120 banks per quarter (median 105.5);
142 banks pooled; 114 banks with at least 8 quarters, 93 with at least 16,
79 with all 22. Cross-vintage LEI retention 84.6 to 96.8 percent per step,
and TR_Metadata's List of Institutions publishes an official cross-exercise
LEI concordance back to 2015, so the panel join is officially supported.

C. Cell structure (the narrowing). No counterparty-country x stage split
exists in any vintage (0 rows across all six files), and the full
by-exposure-class stage split exists only in TE2025 (3,862 bank x period x
exposure-class cells there; 10 exposure classes). NP-of-which-stage-3 by
exposure class exists in all vintages (22,890 rows). Consequence: RQ1's
conditioning cell is not country x sector x asset class as the proposal
worded it; dispersion conditional on portfolio composition must run on
bank-level stage shares with portfolio-mix controls (exposure-class, country
and NACE mixes from the non-stage tr_cre axes), with the TE2025 within-class
cross-section as a validation layer. The country axis remains available for
non-stage NPE outcomes.

D. Dispersion is real. Cross-bank stage-2 share of loans at amortised cost:
2020-12 n=103, p10 0.034, median 0.094, p90 0.172, IQR 0.087; 2023-06 n=110,
median 0.081, IQR 0.066; 2025-06 n=105, median 0.079, IQR 0.058. An
eight-to-nine-fold p90/p10 spread is present at every date tested.

E. Staging-style plausibility. Within-bank persistence of the stage-2 share
between 2020-12 and 2025-06 (84 banks in both): Spearman rho 0.563
(p 2.6e-08). Consistent with a stable bank fixed effect worth decomposing.

F. Predictive leads observable. 1,799 bank-quarter pairs with both the
stage-2 share at t and the stage-3 share at t+4 quarters. The pooled Spearman
correlation of stage-2 share with the 4-quarter-ahead stage-3 change is
-0.138 (p 4.2e-09); this is an existence proof that the RQ2 regressor and
regressand coexist at scale, not a result (the pooled sign is dominated by
the post-COVID NPL rundown and mean reversion; the paper's design conditions
on regime and bank).

G. Capital join. CET1 transitional ratio (item suffix 20140, tr_oth) joins
to the stage panel at 100 percent match in both vintages tested (2020-06:
136 capital banks vs 120 stage banks; 2025-06: 120 vs 105; every stage bank
has CET1). Median CET1 0.162 (2020-06) and 0.180 (2025-06), plausible levels.

H. UK exit vintage. GB banks: 6 in TE2020A, 0 from TE2021 onwards. The last
UK inclusion is the 2020 autumn exercise, as the proposal anticipated; the
UK arm proceeds as a BoE/Pillar 3 comparison layer, not core panel.

I. Event mass. At 2025-06 the panel holds EUR 348bn of stage-3 loans at
amortised cost; median bank stage-3 share 2.05 percent. 622 of 1,799
bank-quarter lead pairs show a stage-3 share rise over 4 quarters, so the
minority outcome has real mass in both directions.

## Verdict reasoning

PASS: the design's unit (bank x quarter stage panel), join (LEI, officially
concorded), window (22 contiguous quarters spanning COVID, the rate shock
and the 2023 stress), dispersion, persistence, outcome leads and the capital
interaction variable all exist in the downloaded data at the scale the
method sketch needs. The narrowing in C is a wording correction to RQ1's
cell definition, not a loss of the design; it is recorded here and in
SPEC.md and must be carried into the manuscript honestly.

## G1 obligations set by this gate

- Backfill TE2020 spring and TE2019 (stage data from 2018-09) and the
  pre-2018 NPE history; audit item redefinitions with the SDD concordance.
- Audit the 2020-2021 COVID moratoria templates (they carry stage splits and
  are directly relevant to RQ3).
- Confound work queued for G2: mechanical denominators, portfolio-mix
  shifts, and the TE2025 introduction of the by-class stage split (a
  reporting-regime change, not behaviour).
