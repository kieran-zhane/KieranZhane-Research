# UK-2 v2 run log (ANALYST)

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md`, protocol `ADVERSARIAL-PROTOCOL-V2.md`.
Scripts under `code/v2/`. Results object `results/v2_results.json`.
Shared venv `_shared-credit-data/.venv/bin/python`, SEED = 0, public data only, no pip installs.

Controls were built and run BEFORE any real-data adjudication in every script. No control was
adjusted after it failed. No falsification condition was altered.

---

## 0. Pre-flight

**Fitter validated.** `code/v2/00_validate_fitter.py` cross-checks the fast Poisson IRLS/HC0
fitter in `code/v2/common.py` against the paper's own
`smf.glm(..., family=Poisson(), offset=log N).fit(cov_type="HC0")`. Maximum absolute
difference over four headline specifications: **5.295e-11**. It reproduces M2a SOQ 2.7299,
M2a EOQ 3.0333, M2a-plus-composition AIC 91.294, momentum-6m AIC 100.465, and the
interaction 1.651 at p = 1.215e-4. Everything below is computed with the paper's estimator.

**Manuscript against RESULTS.md.** Checked before attacking, per the UK-16 lesson. Eight
headline figures agree, the `.docx` abstract is character-identical to
`manuscript/MANUSCRIPT.md`, and the title is "Backward-Priced Revenue Rigidity and
Energy-Supplier Failure in Great Britain". **The abstract has not drifted back to a
cap-specific reading**: it states the momentum result and the regulatory-residual null
explicitly. This abstract is not wrong on its face.

**Inheritance.** Confirmed the register's finding. UK-2 imports nothing from
`_shared-credit-data` or `_shared-infrastructure`; it runs on its own pinned `.venv`. The
batch A propagation channel does not reach this paper. The exposure runs outward instead:
UK-33 reads `data/raw/supplier_failures.csv`.

---

## 1. Adjudication summary

| Attack | Control OVERTURNED | Control SURVIVES | Admissible | Verdict |
|---|---|---|---|---|
| A1 price-level arm of the AIC race | 97.8 % | 96.5 % | **YES** | **SURVIVES** |
| A2 composition covariate is a function of the offset | 7.0 % | 4.3 % | no | UNTESTED |
| A3 leave-out-crisis over 414 windows | PENDING | PENDING | PENDING | PENDING |
| A4 power of the regulatory-residual null | PENDING | PENDING | PENDING | PENDING |
| A5 derived placebo battery | 100.0 % | 0.9 % | no | UNTESTED |
| A6 scan correction over 7,260 windows | 100.0 % | 61.4 % | no | UNTESTED |

Threshold for admissibility, as registered: both controls at or above 95 per cent of 2,000
draws. UNTESTED is not the same as true.

---

## 2. A1. CERTIFIED

Claim: "the failure hazard tracks the margin between the regulated cap allowance and
contemporaneous wholesale cost, **not the price level**", HR 2.73 per 500 GBP/yr.

Controls passed: a cost-only Poisson DGP returns OVERTURNED in 1,956 of 2,000 draws
(97.8 per cent); a margin-only DGP returns SURVIVES in 1,930 of 2,000 (96.5 per cent).

Real data, all four cells, both matched-parameter panels. Delta AIC is the best pure
price-level covariate minus the margin; positive favours the margin.

| Cell | AIC margin | Best pure level | Delta AIC | Overall argmin |
|---|---|---|---|---|
| SOQ full, dummy in all | 106.04 | elec 127.63 | +21.59 | momentum-12m 98.40 |
| SOQ cap era, dummy in all | 76.08 | elec 99.29 | +23.22 | momentum-12m 69.77 |
| EOQ full, dummy in all | 113.95 | elec 140.05 | +26.11 | momentum-12m 101.77 |
| EOQ cap era, dummy in all | 82.86 | elec 110.75 | +27.89 | momentum-12m 72.26 |
| SOQ full, dummy in none | 110.67 | elec 128.83 | +18.16 | momentum-12m 99.64 |
| EOQ full, dummy in none | 119.77 | elec 141.89 | +22.12 | momentum-12m 103.25 |

The margin beats every pure price-level covariate by 18.2 to 27.9 AIC in every cell of the
derived space, on the paper's own criterion, at matched parameter counts. **The abstract's
comparative clause is certified.** The register's suspicion that M1's withheld AIC would
embarrass the claim is not borne out: gas alone sits at 129.60 against the margin's 106.04.

**Second finding, printed beside the adjudication.** Momentum-12m is the argmin in all six
panels. At matched parameter counts momentum's advantage over the margin is **7.6 AIC**
(dummy in all models) or **11.0 AIC** (dummy in none), against the 6.4 the paper reports.
Table 4's caption calls the comparison "Single-covariate models"; Methods 5.1 and
`code/06_redteam_analysis.py` line 312 both put a cap-in-force dummy in the margin model and
none in the momentum model. Correcting the label moves the result **further against** the
cap framing, which is the direction the paper's own conclusion already points.

---

## 3. A2. INADMISSIBLE, claim UNTESTED

Claim attacked: the frailty clause, section 6.4 in full, Table 5, and the "fairest race".

The OVERTURNED control returns OVERTURNED in 7.0 per cent of 2,000 draws (WEAKENED 92.9),
the SURVIVES control in 4.3 per cent (WEAKENED 95.2). **Diagnosed cause, recorded not
repaired.** The registered OVERTURNED condition is a conjunction: (a) the free log(N) placebo
within 2.0 AIC AND (b) at least 50 per cent of the 37 derived baselines at interaction
p < 0.05. The registered OVERTURNED control world contains an exposure-elasticity
misspecification and **no interaction of any kind**, so condition (b) fires at roughly its
size and the conjunction cannot be reached. The control does not embody the falsity of the
claim in the coordinate the condition measures. Symmetrically the SURVIVES control lands on
WEAKENED because the permuted-frailty world still trips condition (a).

Not adjusted, per protocol. The claim is UNTESTED.

**But the structural fact the attack was built on is verified independently and stands on its
own, as data rather than as an attack verdict.** In `data/processed/census_quarterly.csv`,
over all 47 committed rows and both exposure conventions:

    entrant_pool     == max(0, active_suppliers     - 40)   max |deviation| 0.0
    entrant_pool_soq == max(0, active_suppliers_soq - 40)   max |deviation| 0.0

`code/02_clean.py` lines 211 to 219 explain why it is an identity and not a coincidence:
the covariate is `cumsum(entries + exits).clip(lower=0)` from 2016 Q1, and the portal's
net-entry series telescopes to the census level difference, so the cumulative sum is
N minus the December 2015 snapshot of 40. The "frail-cohort share" is therefore
max(0, 1 - 40/N), a clipped deterministic function of the model's own offset, carrying no
cohort information beyond N. "By 2022 Q1 the entrant pool was empty" is the statement
N <= 40, true in all sixteen quarters from 2022 Q1 on.

---

## 4. A3. PENDING

---

## 5. A4. PENDING

---

## 6. A5. INADMISSIBLE, claim UNTESTED

Claim attacked: that the regulated margin is the state variable, and Methods 5.1's
presentation of M4 as a falsification check.

Derived space as registered: 30 market placebos (9 numeric raw columns of the four named
Ofgem files x level, 6-month and 12-month momentum) plus 4 content-free time functions,
31 eligible for the count.

The OVERTURNED control returns OVERTURNED in 100.0 per cent of 2,000 draws (the decoy itself
is flagged within 2.0 AIC in 90.6 per cent). **The SURVIVES control returns SURVIVES in 0.9
per cent**: on a margin-only Poisson DGP with the observed offsets, the battery returns
OVERTURNED in 498 of 2,000 draws and WEAKENED in 1,483. An attack that fires on a world where
the claim is true 99 per cent of the time cannot license a verdict against the paper.

Not adjusted. The claim is UNTESTED.

**What the failed control means, which is not nothing.** In a world where only the regulated
margin drives the hazard, the design still cannot keep correlated market series more than
2.0 AIC away from it. Forty quarters, 51 events and 26 of them in three quarters do not
support discrimination among series that co-move at 0.84 to 0.95. That is a limitation to
state, not a result to report, and it is exactly the question P1's spark-spread check was
supposed to answer and could not.

---

## 7. A6. INADMISSIBLE, claim UNTESTED

Claim attacked: "scan-corrected p = 1.7e-17" and "the observed window is the argmin of the
scan".

The full enumeration is built as registered: 7,260 (start, length) month windows over the
120-month panel against the paper's 114. The vectorised exact binomial reproduces
`scipy.stats.binomtest` to six figures and the paper's own statistic (raw p 1.513e-19,
corrected 1.72e-17, rate ratio 17.6, exposure share 5.57 per cent) exactly.

The OVERTURNED control returns OVERTURNED in 100.0 per cent of 2,000 permutations. **The
SURVIVES control returns SURVIVES in 61.4 per cent**: when 26 of 51 failures are planted
inside a randomly chosen seven-month window, a shorter sub-window is the argmin of the full
space in 38.6 per cent of draws, so the registered WEAKENED clause fires on a world built to
be true. The register's own sub-criterion, corrected p below 1e-10, fires at 90.1 per cent,
also short of 95.

Not adjusted. The claim is UNTESTED.

**Recorded as a property of the statistic, not as an adjudication.** The argmin of a nested
window scan is not stable under the null it is meant to certify: a shorter window inside a
real cluster routinely beats the cluster. "The observed window is the argmin of the scan" is
therefore a weak sentence whichever space it is computed over, and the correct repair is to
drop the sentence rather than to widen the correction.

---

## 8. Findings outside the attack set

These are verified computations and document checks, not attack verdicts.

1. **Table 4 caption is inaccurate.** It calls the race "Single-covariate models"; the margin
   row (M2a) carries the cap-in-force dummy that Methods 5.1 requires. A1 supplies the
   matched-parameter version, and it favours momentum more strongly.
2. **Table 5 caption contradicts its column.** The caption defines the entrant pool as "the
   share of active suppliers that are post-2015 net entrants"; the column holds counts
   9, 4, 0, 0. As a share, 2021 Q3 is 9 of 49, or 18.4 per cent.
3. **"Three quarters within 50 GBP/yr" is 50.4 GBP/yr** on the paper's own committed values
   (-975.52, -975.17, -925.08).
4. **The withdrawal sweep is incomplete.** `README.md` lines 1 and 3 still carry the
   withdrawn causal title "When the Spark Spread Kills" and the withdrawn early-warning
   framing. `manuscript/cover-letter.md` still says backward-priced revenue rigidity "kills
   unhedged retailers", which audit correction C3 removed from the manuscript, and still
   calls the regulatory residual "a precise null".
5. **The census itself was not attacked** and no attack registered here bears on it. It
   remains the paper's most durable contribution.

---

## 9. Deviations from the register

Every deviation is the closest faithful version; none touches a falsification condition.

- **A1.** On the two cap-era cells `cap_in_force` is identically 1, so the registered
  "dummy in every model" panel is singular there. The constant column is dropped and
  parameter counts remain matched within the cell, which is what the condition requires.
- **A2.** Section 6.4's AIC 91.3 is computed on 39 quarters, because `entrant_share_soq` is
  undefined at 2016 Q1; every A2 model runs on that same frame, without which the placebo
  AICs would not be comparable to the 91.3 the condition is written against. In the control
  worlds the absolute 91.3 is replaced by that world's own composition-model AIC; the +2.0
  rule is unchanged and on the real data the two coincide.
- **A3.** See section 4.
- **A4.** See section 5.
- **A5.** The register's OVERTURNED control says the battery "must flag it and return
  OVERTURNED in at least 95 per cent". The verdict rate is 100.0 per cent and the decoy-flag
  rate is 90.6 per cent, so the two readings of that sentence disagree. Recorded and moot:
  the SURVIVES control fails on either reading.
- **A6.** "2.0 times the reported 17.6" is generalised inside the control worlds to that
  world's own reference rate ratio, since 17.6 is the reference window's rate ratio on the
  real data. On the real data the literal 17.6 is used.
