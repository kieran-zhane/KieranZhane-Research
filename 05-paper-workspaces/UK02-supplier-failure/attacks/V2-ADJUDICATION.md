# UK-2 adjudication, adversarial protocol v2

ADJUDICATOR, 2026-08-07. Wrote neither the register nor the analysis. Sources read from disk:
`attacks/ATTACK-REGISTER-V2.md`, `results/v2_results.json`, `attacks/V2-RUN.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/UK02.docx` (abstract extracted), `RESULTS.md`,
`manuscript/cover-letter.md`, `README.md`, `code/v2/common.py`, `code/v2/a1_price_level_race.py`,
`code/06_redteam_analysis.py`. Every load-bearing figure below was rebuilt from
`data/processed/census_quarterly.csv` and `data/raw/` with statsmodels 0.14.6 and an
independently written Poisson IRLS, not accepted from the results object.
Shared venv, SEED = 0, no git commands.

Result: **1 certified, 5 untested, 6 withdrawn. Not submission ready.**
The certified claim is the abstract's central comparative clause and it is genuinely certified.

---

## 1. Control audit. Both controls, every attack.

Registered rule: an attack whose OVERTURNED control does not return OVERTURNED in at least
95 per cent of 2,000 draws, or whose SURVIVES control does not return SURVIVES in at least
95 per cent, is INADMISSIBLE and its claim is UNTESTED, which is not the same as true.

| Attack | Control OVERTURNED | Control SURVIVES | Admissible | Claim status |
|---|---|---|---|---|
| A1 price-level arm of the AIC race | 97.8 % | 96.5 % | YES | **SURVIVES, certified** |
| A2 composition covariate is a function of the offset | 7.0 % | 4.3 % | no | UNTESTED |
| A3 leave-out-crisis over 414 windows | 97.9 % | 12.8 % | no | UNTESTED |
| A4 power of the regulatory-residual null | 100.0 % | 0.0 % | no | UNTESTED |
| A5 derived placebo battery | 100.0 % | 0.9 % | no | UNTESTED |
| A6 scan correction over 7,260 windows | 100.0 % | 61.4 % | no | UNTESTED |

All six determinations confirmed. The ANALYST applied the register's rule correctly, altered
no falsification condition, and reported no verdict from an inadmissible attack. That is the
discipline the protocol asks for and it was kept.

**A1's controls independently replicated.** I rebuilt A1 end to end with my own fitter and a
candidate space derived by dtype from the file rather than listed, and drew 400 fresh panels
per control: cost-only DGP returns OVERTURNED in 98.5 per cent, margin-only DGP returns
SURVIVES in 96.0 per cent. Both clear 95. A1 is admissible on an independent run.

**The derived space is not truncated.** Enumerating every numeric price, allowance and margin
column of `census_quarterly.csv` by dtype returns exactly the eight covariates the A1 script
names. The script's list is hand-written, which the protocol discourages, but it is complete,
so no candidate was omitted. This is the one place the batch A truncation defect could have
entered and it did not.

**What the five inadmissible attacks would have returned, recorded for the file and counting
for nothing.** A3 would have returned WEAKENED, A4 OVERTURNED, A5 OVERTURNED. Suppressing
them is correct under the register's own rule. It also means the paper is not owed the relief
of an acquittal on any of the three.

---

## 2. A1, the one admissible attack. SURVIVES. CERTIFIED.

Claim: "the failure hazard tracks the margin between the regulated cap allowance and
contemporaneous wholesale cost, **not the price level**: the hazard ratio is 2.73 per 500
GBP/yr of margin decrease."

Registered condition: SURVIVES only if `cap_squeeze_gbp` beats every pure price-level
covariate by more than 2.0 AIC in all four cells.

All eight panels rebuilt independently. Delta AIC is best pure price level minus margin;
positive favours the margin.

| Cell | AIC margin | Best pure level | Delta AIC | Overall argmin |
|---|---|---|---|---|
| SOQ full, dummy in all | 106.041 | elec 127.628 | +21.587 | momentum-12m 98.397 |
| SOQ cap era, dummy in all | 76.077 | elec 99.293 | +23.217 | momentum-12m 69.767 |
| EOQ full, dummy in all | 113.948 | elec 140.054 | +26.105 | momentum-12m 101.771 |
| EOQ cap era, dummy in all | 82.856 | elec 110.751 | +27.895 | momentum-12m 72.260 |
| SOQ full, dummy in none | 110.668 | elec 128.827 | +18.159 | momentum-12m 99.643 |
| EOQ full, dummy in none | 119.770 | elec 141.891 | +22.121 | momentum-12m 103.254 |

Every figure reproduces the results object to three decimals on an independent fitter. The
register's suspicion that the withheld M1 AIC would embarrass the claim is not borne out: gas
alone is 129.597 against the margin's 106.041. The margin gradient itself, 2.7299
(1.9499 to 3.8219), p = 4.923e-9, reproduces exactly.

**CERTIFIED.** This is a real certification on a two-sided control, and it is the abstract's
central sentence.

Printed beside it, as the register requires. Momentum-12m is the argmin in all eight panels.
At matched parameter counts momentum's advantage over the margin is 7.6 AIC (dummy in every
model) or 11.0 AIC (dummy in none), against the 6.4 the paper reports from a comparison of a
three-parameter margin model with a two-parameter momentum model. Correcting the mismatch
moves the result further in the direction the paper's own section 6.3 conclusion already goes.

---

## 3. Recomputation findings. These are data, not attack verdicts.

### 3.1 The census and the concentration statistic reproduce exactly

Rebuilt from `data/raw/supplier_failures.csv` and the quarterly census: 56 events, 51 domestic
in 2016 to 2025, 26 of them in August 2021 to February 2022.

| Quantity | Paper | Recomputed |
|---|---|---|
| Failures in window | 26/51, 51.0 % | 26/51 |
| Supplier-months, SOQ | 282/5,067, 5.57 % | 282/5,067, 5.5654 % |
| Exact binomial p, SOQ | 1.5e-19 | 1.5131e-19 |
| Scan-corrected p, 114 windows | 1.7e-17 | 1.7250e-17 |
| Rate ratio, SOQ | 17.6 | 17.6469 |
| Rate ratio, EOQ | 23.2 | 23.2493 |

No error. The census is the paper's most durable output and nothing here touches it.

### 3.2 The composition covariate carries no cohort content. VERIFIED, and it falsifies an abstract sentence.

Over every row where the covariate is defined, on both conventions:

    entrant_pool     == max(0, active_suppliers     - 40)   max |deviation| 0.0, 40 rows
    entrant_pool_soq == max(0, active_suppliers_soq - 40)   max |deviation| 0.0, 39 rows

The baseline 40 is confirmed independently as the December 2015 `Total` in
`data/raw/ofgem_active_domestic_suppliers.csv`. `code/02_clean.py` builds the covariate as
`net_entry.cumsum().clip(lower=0)` from 2016 Q1, and the portal's net-entry series telescopes
to the census level difference, so the identity is structural rather than coincidental.

The covariate the paper enters "per 10 percentage points" is therefore max(0, 1 - 40/N), a
clipped monotone deterministic function of the exposure count N that already enters the model
as log N in the offset. Its numbers all reproduce, on my own fits: AIC 91.294 against 106.041,
margin strengthening from 2.7299 to 5.6931 (2.6881 to 12.0575), pool term 2.1546 at p = 0.017,
interaction 1.6510 (1.2785 to 2.1321) at p = 1.215e-4. The arithmetic is right. The economics
is not what the covariate can carry: the 14.7 AIC gain is a relaxation of the offset's unit
exposure elasticity, "by 2022 Q1 that pool was empty" is the statement N <= 40 (true in all
sixteen quarters from 2022 Q1 on), and the interaction is a margin-by-f(N) interaction.

The V2-RUN wording "over all 47 committed rows" is loose: the file has 47 rows, of which 40
carry the EOQ covariate and 39 the SOQ covariate. The identity is exact on all of them.

This needed no attack. A2 is inadmissible and the claim is UNTESTED as an attack matter; the
*interpretation* is withdrawn on the data.

### 3.3 The regulatory-residual null is not powered. VERIFIED by independent simulation.

The paper's design reproduces exactly: auxiliary regression R-squared 0.5128 on 28 cap-era
quarters and 43 events; joint model returns momentum 6.160 and residual 0.8952
(0.5121 to 1.5649), p = 0.6976.

My own power run, 600 fresh panels at each of the register's ten grid points:

| theta | residual HR per 500 GBP/yr | power |
|---|---|---|
| 0.1 | 1.199 | 0.187 |
| 0.3 | 1.725 | 0.373 |
| 0.5 | 2.482 | 0.705 |
| 0.6 | 2.977 | 0.857 |
| 0.8 | 4.282 | 0.995 |

**Minimum detectable hazard ratio at 80 per cent power: 2.98 per 500 GBP/yr.** The design
cannot detect anything short of a near-tripling. "A precise zero", "a precise null" and
"carries no hazard signal" are absence of evidence read as evidence of absence, on an interval
that admits a 49 per cent hazard reduction and a 57 per cent increase. The programme's own
standard, UK-36's deprivation gradient firing at 2.04, has no analogue here.

### 3.4 "Survives excluding the crisis window entirely" rests on one deletion of thirty-three.

I rebuilt the deletion space: all contiguous windows of length 1 to 12 over the 40-quarter
panel, and the derived subfamily of 33 windows of length 3 to 8 containing 2021 Q4. The
paper's own deletion is a member and reproduces exactly: 1.6646 (1.2325 to 2.2482),
p = 8.900e-4, 37 quarters, 25 events. Over the subfamily the minimum hazard ratio is 1.6103
and 21.2 per cent of intervals cover 1.0, both agreeing with the results object.

But **7 of the 33 admissible definitions of "the crisis" leave the gradient insignificant**:

| Deletion | HR | 95 % interval | p | events left |
|---|---|---|---|---|
| 2021 Q3 to 2022 Q3 | 2.411 | 0.924 to 6.289 | 0.072 | 24 |
| 2021 Q3 to 2022 Q4 | 2.213 | 0.797 to 6.146 | 0.128 | 24 |
| 2021 Q1 to 2022 Q3 | 3.902 | 0.977 to 15.589 | 0.054 | 22 |
| 2021 Q3 to 2023 Q1 | 2.111 | 0.653 to 6.825 | 0.212 | 24 |
| 2020 Q4 to 2022 Q3 | 3.547 | 0.753 to 16.715 | 0.109 | 20 |
| 2021 Q1 to 2022 Q4 | 3.605 | 0.779 to 16.676 | 0.101 | 22 |
| 2021 Q3 to 2023 Q2 | 1.863 | 0.405 to 8.568 | 0.424 | 24 |

The point estimate stays above 1.6 throughout, so the direction is stable; the significance is
not. The word "entirely" claims robustness across the family and the family does not deliver it.
Eight of the 414 windows are singular on my fitter and were dropped, against the register's 414;
none is in the subfamily and the subfamily statistics are unaffected.

### 3.5 The scan argmin sentence is true of the space the paper defines and false of the space it searched.

Full enumeration of all 7,260 (start, length) month windows, rebuilt independently. The paper's
window is the argmin of the 114 seven-month windows, so section 6.1 is true as Methods 5.5
defines "the scan". Over the full space five windows beat it, and the argmin is
**2021-09 to 2021-11, three months, 22 of 51 failures, rate ratio 27.3**. Corrected over all
7,260 the paper's window still gives p = 1.099e-15, so the concentration finding itself is
untouched by the truncation. Only the argmin sentence is.

### 3.6 The rest of the manuscript's arithmetic

Checked against the results object and against my own fits. Reproduces exactly unless noted:
M1 gas 4.667 (2.004 to 10.868); M2a EOQ 3.0333; clipped 3.3053; split arms 2.5289 and 0.2451;
M3 NB(alpha 0.49) 2.7941, p = 5.46e-7; M4 spark 1.4246 (1.1241 to 1.8053), p = 0.0034;
cap-era reparameterisation cost 3.0951 (2.1339 to 4.4893), allowance 0.0756, Wald chi-squared
8.6329 at p = 0.00330 SOQ and 9.8482 at p = 0.00170 EOQ; momentum race 100.465 and 99.643
against 106.041, cap era 70.412 against 76.077 SOQ and 73.884 against 82.856 EOQ; composition
race 91.294 against 90.698 SOQ and 95.161 against 93.188 EOQ; lagged L1a 1.992 p = 0.135,
L1b 1.858 p = 0.0116, L2b 1.434 p = 0.0320, and excluding the crisis 1.159 p = 0.421 and
1.183 p = 0.273; residual lag-1 autocorrelation 0.174; dispersion factors 7.64 SOQ, 12.39 EOQ,
14 raw. Table 5's four quarters reproduce cell for cell.

Four document-level faults, none of them an attack verdict:

1. **"Three quarters within 50 GBP/yr of one another" is 50.44** on the paper's own committed
   values (-975.52, -975.17, -925.08). Section 6.4.
2. **Table 5's column contradicts its caption.** The caption defines the entrant pool as "the
   share of active suppliers that are post-2015 net entrants"; the column holds counts
   9, 4, 0, 0. As a share 2021 Q3 is 9 of 49, or 18.4 per cent.
3. **Table 4's caption is inaccurate.** It calls the race "Single-covariate models"; the margin
   row is M2a, which Methods 5.1 requires to carry a cap-in-force dummy, so it has three
   parameters against the momentum rows' two. The section 6.3 phrase "one parameter apiece"
   attaches to the cap-era comparison and is correct there, since the dummy is identically 1
   and drops. The caption is the fault, and the reported 6.4 AIC gap is the mismatched one.
4. **The withdrawal sweep is incomplete.** `README.md` lines 1 and 3 carry the withdrawn causal
   title "When the Spark Spread Kills", the withdrawn early-warning framing, and Energy
   Economics as the target where the manuscript names Energy Policy; `code/01_download.py:2`
   and `audit/AUDIT.md:83` carry the same title; `manuscript/cover-letter.md:10` still says
   backward-priced revenue rigidity "kills unhedged retailers", which audit correction C3
   removed from the manuscript, and calls the residual null "precise".

The `.docx` abstract and highlights were extracted and are identical to `MANUSCRIPT.md`. Eight
abstract figures trace to `RESULTS.md`. **The abstract has not drifted from its own results:
the UK-16 failure mode is absent here.** What is wrong with the abstract is interpretation and
warrant, not arithmetic.

---

## 4. Verdict on the abstract, clause by clause

| Clause | Status |
|---|---|
| Census of 56 events, 51 domestic, reconciled to the NAO | recomputed exact, no attack bears on it |
| 51.0 % of failures in 5.57 % of supplier-months, 17.6 times, p = 1.7e-17 | recomputed exact |
| Hazard tracks the margin, not the price level, HR 2.73 | **CERTIFIED** (A1) |
| Survives excluding the crisis window entirely, 1.66 to 1.68 | UNTESTED; "entirely" WITHDRAWN |
| A cap-free momentum benchmark fits at least as well in every specification | recomputed exact, and stronger at matched parameters |
| The regulatory-specific component carries no hazard signal, p = 0.70 | UNTESTED; "no hazard signal" WITHDRAWN, MDE 2.98 |
| The gradient bites harder when the entrant pool is large, p = 1.2e-4 | UNTESTED as an attack; cohort interpretation WITHDRAWN on data |
| By 2022 Q1 that pool was empty, resolving the 2022 counterexample | WITHDRAWN: the statement is N <= 40 |

**The headline survives. Three of the seven other clauses do not.**

---

## 5. Required changes, by file and claim

1. `manuscript/MANUSCRIPT.md` abstract, Highlights 5, section 6.4, Table 5: withdraw the
   cohort and frailty interpretation of the entrant-pool covariate. It is max(0, 1 - 40/N),
   a deterministic function of the model's own offset. Retain the fit gain and the interaction
   as what they are, a relaxation of the offset's unit exposure elasticity and a
   margin-by-exposure interaction, or rebuild the control on a covariate with genuine cohort
   content, such as cumulative entries since 2016 Q1 over N.
2. `manuscript/MANUSCRIPT.md:261`, `RESULTS.md:175`, `manuscript/cover-letter.md:10`: delete
   "a precise zero" and "a precise null". Report instead that the design's minimum detectable
   regulatory-specific effect at 80 per cent power is a hazard ratio of 2.98 per 500 GBP/yr,
   so the interval 0.512 to 1.565 is uninformative about absence.
3. `manuscript/MANUSCRIPT.md` abstract and Highlight 4: replace "survives excluding the crisis
   window entirely" with the family. 7 of the 33 contiguous three-to-eight-quarter deletions
   containing 2021 Q4 return p >= 0.05; the point estimate stays above 1.6 in all 33.
4. `manuscript/MANUSCRIPT.md` section 6.1: restate the argmin sentence. The window is the
   argmin of the 114 seven-month windows and not of the 7,260 windows it was chosen from,
   where the argmin is 2021-09 to 2021-11 at a rate ratio of 27.3. Report the corrected
   p over 7,260, 1.1e-15, which loses the claim nothing.
5. `manuscript/MANUSCRIPT.md` Table 4 caption and section 6.3: the margin row carries a
   cap-in-force dummy. Print the matched-parameter race; momentum's advantage is 7.6 AIC, not
   6.4, which strengthens the paper's own conclusion.
6. `manuscript/MANUSCRIPT.md` section 6.4: "within 50 GBP/yr" is 50.44. Table 5's entrant-pool
   column is counts under a share caption.
7. `manuscript/MANUSCRIPT.md` section 8: add the limitation the A5 control established, that
   on a margin-only simulated world this design cannot keep correlated backward-looking market
   series more than 2.0 AIC from the margin. Forty quarters, 51 events and 26 of them in three
   quarters do not support discrimination among series that co-move this strongly.
8. `README.md` lines 1 and 3, `code/01_download.py:2`, `audit/AUDIT.md:83`,
   `manuscript/cover-letter.md:10`: complete the withdrawal sweep. Withdrawn causal title,
   withdrawn early-warning framing, wrong target journal, "kills unhedged retailers".

Nothing in this list requires new estimation. Every number needed already exists in
`results/v2_results.json` or is printed by `code/v2/`.

---

## 6. Inheritance

Confirmed: UK-2 imports nothing from `_shared-credit-data` or `_shared-infrastructure`, so the
batch A propagation channel does not reach it. The exposure runs outward. `data/raw/
supplier_failures.csv` is read by UK-33, and the Ofgem active-supplier census is used three
times inside this paper, as the offset, as the EOQ/SOQ convention that moves every headline
between 17.6 and 23.2, and as the composition covariate. One defect in that one series moves
all three in the same direction, which is exactly what section 3.2 above found.

## 7. Ladder

Energy Policy remains the right venue **after** the eight changes and not before. The verified
census, the certified margin-versus-level result and the finding that the cap attribution is
not earned are squarely Energy Policy material, and the repairs are restatements rather than
new analysis. Utilities Policy is the honest fallback if the frailty section cannot be rebuilt
on a covariate carrying real cohort content, since removing it costs the paper its resolution
of the 2022 puzzle.

**still_submission_ready: false.** The manuscript cannot go to a portal as written.
