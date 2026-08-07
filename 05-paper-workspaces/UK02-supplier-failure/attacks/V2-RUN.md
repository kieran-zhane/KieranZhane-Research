# UK-2 v2 run log (ANALYST)

Run 2026-08-07 against `attacks/ATTACK-REGISTER-V2.md`, protocol `ADVERSARIAL-PROTOCOL-V2.md`.
Scripts under `code/v2/`. Results object `results/v2_results.json`.
Shared venv `_shared-credit-data/.venv/bin/python`, SEED = 0, public data only, no pip installs.

Controls were built and run BEFORE any real-data adjudication in every script. No control was
adjusted after it failed. No falsification condition was altered. Verdicts from inadmissible
attacks are not reported anywhere in this file or in `results/v2_results.json`.

---

## 0. Pre-flight

**Fitter validated.** `code/v2/00_validate_fitter.py` cross-checks the fast Poisson IRLS/HC0
fitter in `code/v2/common.py` against the paper's own
`smf.glm(..., family=Poisson(), offset=log N).fit(cov_type="HC0")`. Maximum absolute
difference over four headline specifications: **5.295e-11**. It reproduces M2a SOQ 2.7299,
M2a EOQ 3.0333, M2a-plus-composition AIC 91.294, momentum-6m AIC 100.465, and the
interaction 1.651 at p = 1.215e-4. `code/v2/00b_validate_batch.py` shows the batched fitter
used by A4 equal to it to 7.4e-14 over 4,000 fits, with zero disagreeing rejection decisions.

**Manuscript against RESULTS.md.** Checked before attacking, per the UK-16 lesson. Eight
headline figures agree, the `.docx` abstract is character-identical to
`manuscript/MANUSCRIPT.md`, and the title is "Backward-Priced Revenue Rigidity and
Energy-Supplier Failure in Great Britain". **The abstract has not drifted back to a
cap-specific reading**: it states the momentum result and the regulatory-residual null
explicitly. This abstract is not wrong on its face.

**Inheritance.** Confirmed the register's finding. UK-2 imports nothing from
`_shared-credit-data` or `_shared-infrastructure`, so the batch A propagation channel does
not reach it. The exposure runs outward: UK-33 reads `data/raw/supplier_failures.csv`.

---

## 1. Adjudication summary

| Attack | Control OVERTURNED | Control SURVIVES | Admissible | Status |
|---|---|---|---|---|
| A1 price-level arm of the AIC race | 97.8 % | 96.5 % | **YES** | **SURVIVES, certified** |
| A2 composition covariate is a function of the offset | 7.0 % | 4.3 % | no | UNTESTED |
| A3 leave-out-crisis over 414 windows | 97.9 % | 12.8 % | no | UNTESTED |
| A4 power of the regulatory-residual null | 100.0 % | 0.0 % | no | UNTESTED |
| A5 derived placebo battery | 100.0 % | 0.9 % | no | UNTESTED |
| A6 scan correction over 7,260 windows | 100.0 % | 61.4 % | no | UNTESTED |

Threshold for admissibility, as registered: both controls at or above 95 per cent of 2,000
draws. **One certified, five untested, none withdrawn.** UNTESTED is not the same as true.

The pattern is one-sided. Four of the six fire on a world built to make the claim false at
97.9 to 100 per cent and fail on the world built to make it true. These are attacks that can
convict and cannot acquit, the mirror image of the wave-3 defect the protocol was written
against, and the register's two-sided rule is what stops five verdicts being reported.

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
`code/06_redteam_analysis.py` line 112 both put a cap-in-force dummy in the margin model and
none in the momentum models (lines 314 and 316). Correcting the label moves the result
**further against** the cap framing, which is the direction the paper's own conclusion
already points.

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

`code/02_clean.py` explains why it is an identity and not a coincidence: the covariate is
`cq.loc[mask, "net_entry"].cumsum().clip(lower=0)` from 2016 Q1, and the portal's net-entry
series telescopes to the census level difference, so the cumulative sum is N minus the
December 2015 snapshot of 40. The "frail-cohort share" is therefore max(0, 1 - 40/N), a
clipped deterministic function of the model's own offset, carrying no cohort information
beyond N. "By 2022 Q1 the entrant pool was empty" is the statement N <= 40, true in all
sixteen quarters from 2022 Q1 on. This is the most consequential thing in the run and it
needed no attack to establish.

---

## 4. A3. INADMISSIBLE, claim UNTESTED

Claim attacked: "survives excluding the crisis window entirely (1.66 to 1.68, p < 0.001)".

The deletion space is built as registered: all 414 contiguous windows of length 1 to 12 over
the 40-quarter panel, and the derived subfamily of 33 windows of length 3 to 8 containing
2021 Q4. The paper's own deletion, 2021 Q3 to 2022 Q1, is a member.

The OVERTURNED control returns OVERTURNED in 97.9 per cent of 2,000 draws. **The SURVIVES
control returns SURVIVES in 12.8 per cent**: on a DGP with a constant margin effect of
log(1.665) in all forty quarters, exactly the effect size the claim asserts, the enumeration
returns OVERTURNED in 1,490 of 2,000 draws and WEAKENED in 254.

Not adjusted. The claim is UNTESTED.

**What the failed control means.** The registered condition asks all 33 deletions to hold a
hazard ratio of at least 1.20 with an interval excluding 1.0. On 40 quarters and 51 events,
of which a deletion removes up to 26, a true gradient of 1.665 cannot deliver that. The
condition is stricter than the design's information content, so no realisation of a true
world would clear it. The paper's sentence is left where the register found it: resting on
one deletion out of 414, with no threshold any outcome could have breached.

---

## 5. A4. INADMISSIBLE, claim UNTESTED

Claim attacked: "the allowance's regulatory-specific component carries no hazard signal
(p = 0.70)"; section 6.3's "a precise zero"; the cover letter's "a precise null".

The design is reproduced as registered: the paper's own auxiliary regression of the allowance
on trailing six-month cost returns R-squared 0.513, matching RESULTS.md, on 28 cap-era
quarters and 43 events, and the joint model returns momentum 6.160 and residual 0.895
(0.512 to 1.565), p = 0.698, matching the paper. The effect grid is the registered ten
deciles of the estimated momentum log coefficient. Both controls ran the literal 2,000
repetitions, each of 10 grid points by 2,000 simulated panels, 80 million fits in total.

The OVERTURNED control returns OVERTURNED in 100.0 per cent of 2,000 repetitions. **The
SURVIVES control returns SURVIVES in 0.0 per cent**: with the residual variance multiplied
by ten it returns WEAKENED in 2,000 of 2,000.

Not adjusted. The claim is UNTESTED.

**What the failed control means, and it is not that the statistic is dead.** The two controls
together show the statistic tracking design information in the right direction: a tenth of
the variance always lands above 1.50, ten times the variance always lands in the 1.30 to 1.50
band. What fails is the registered SURVIVES threshold, which is unreachable for this design
even at ten times the information it has. So this attack can return a verdict against the
paper and can never return one for it, and under the register's own rule that disqualifies
it. The load-bearing null the register identified in P4 remains untested, which is the same
position it was in before the run.

---

## 6. A5. INADMISSIBLE, claim UNTESTED

Claim attacked: that the regulated margin is the state variable, and Methods 5.1's
presentation of M4 as a falsification check.

Derived space as registered: 30 market placebos (9 numeric raw columns of the four named
Ofgem files by level, 6-month and 12-month momentum) plus 4 content-free time functions,
31 eligible for the count.

The OVERTURNED control returns OVERTURNED in 100.0 per cent of 2,000 draws (the decoy itself
is flagged within 2.0 AIC in 90.6 per cent). **The SURVIVES control returns SURVIVES in 0.9
per cent**: on a margin-only Poisson DGP with the observed offsets, the battery returns
OVERTURNED in 498 of 2,000 draws and WEAKENED in 1,483.

Not adjusted. The claim is UNTESTED.

**What the failed control means, which is not nothing.** The control is itself the finding.
In a simulated world where only the regulated margin drives the hazard, this design still
cannot keep correlated market series more than 2.0 AIC away from it. Forty quarters, 51
events and 26 of them in three quarters do not support discrimination among series that
co-move that strongly. That is a limitation to state in section 8, established by simulation
and needing no real-data run, and it is exactly the question P1's spark-spread check was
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
window scan is not stable under the world it is meant to certify: a shorter window inside a
real cluster beats the cluster more than a third of the time. "The observed window is the
argmin of the scan" is therefore a weak sentence whichever space it is computed over, and the
cheapest repair is to drop the sentence rather than to widen the correction.

---

## 8. Findings outside the attack set

These are verified computations and document checks. None is an attack verdict.

1. **"A precise zero" is not supportable on the paper's own interval.** The regulatory
   residual is 0.895 with a 95 per cent interval of 0.512 to 1.565, admitting a 49 per cent
   hazard reduction and a 57 per cent increase. `manuscript/MANUSCRIPT.md:261` and
   `RESULTS.md:175` call this "a precise zero" and `manuscript/cover-letter.md:10` calls it
   "a precise null of hazard ratio 0.90". The word does not survive contact with the number
   it describes, and this needs no attack to see. The abstract's weaker "carries no hazard
   signal (p = 0.70)" still reads absence of evidence as evidence of absence.
2. **Table 4 caption is inaccurate.** It calls the race "Single-covariate models" and section
   6.3 says "one parameter apiece"; the margin row (M2a) carries the cap-in-force dummy that
   Methods 5.1 requires and the momentum rows do not. A1 supplies the matched-parameter
   version, and it favours momentum more strongly.
3. **Table 5 caption contradicts its column.** The caption defines the entrant pool as "the
   share of active suppliers that are post-2015 net entrants"; the column holds counts
   9, 4, 0, 0. As a share, 2021 Q3 is 9 of 49, or 18.4 per cent.
4. **"Three quarters within 50 GBP/yr" is 50.44 GBP/yr** on the paper's own committed values
   (-975.52, -975.17, -925.08).
5. **The withdrawal sweep is incomplete**, repository-wide grep. `README.md` lines 1 and 3
   carry the withdrawn causal title "When the Spark Spread Kills", the withdrawn
   early-warning framing, and Energy Economics as the target where the manuscript names
   Energy Policy; `code/01_download.py:2` and `audit/AUDIT.md:83` carry the same title. The
   withdrawn cap-caused title survives at `RESULTS.md:175` and in seven red-team and response
   files. `manuscript/cover-letter.md:10` still says backward-priced revenue rigidity "kills
   unhedged retailers", which audit correction C3 removed from the manuscript.
6. **The scan statistic, recomputed over the wider space.** Arithmetic extension of the
   paper's own statistic, no verdict attached: the Bonferroni correction over all 7,260
   windows gives 1.1e-15 for the paper's window, so the concentration finding does not depend
   on the truncation; but the argmin of the full space is 2021-09 to 2021-11, three months,
   22 of 51 failures, rate ratio 27.3, not the paper's seven-month window. Section 6.1's
   argmin sentence is true of the 114-window space and false of the 7,260-window space it was
   chosen from.
7. **The census itself was not attacked** and no attack registered here bears on it. It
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
- **A3.** The register's WEAKENED clause "any window of length 5 or less leaves at least 15
  events and returns p > 0.05" is ambiguous between the 414-window enumeration and the
  33-window subfamily. Both readings are computed and both are reported; they agree on every
  control rate to within 2.4 points and the attack is inadmissible on either.
- **A3.** The register does not fix a total event count for either control DGP. Both are
  calibrated to the observed 51, which is the convention the register writes explicitly for
  A1 and A2.
- **A5.** The register's OVERTURNED control says the battery "must flag it and return
  OVERTURNED in at least 95 per cent". The verdict rate is 100.0 per cent and the decoy-flag
  rate is 90.6 per cent, so the two readings of that sentence disagree. Recorded and moot:
  the SURVIVES control fails on either reading.
- **A6.** "2.0 times the reported 17.6" is generalised inside the control worlds to that
  world's own reference rate ratio, since 17.6 is the reference window's rate ratio on the
  real data. On the real data the literal 17.6 is used.
- **A4.** No deviation. Both controls ran the register's literal 2,000 repetitions of the
  whole computation rather than a reduced count.
