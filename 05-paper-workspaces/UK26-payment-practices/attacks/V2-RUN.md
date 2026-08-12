# UK-26 protocol v2 attack run

Run 2026-08-06 by the ANALYST against `attacks/ATTACK-REGISTER-V2.md`, unamended.
Shared venv `_shared-credit-data/.venv/bin/python`, SEED=0, no pip installs, no git.
Code under `code/v2/`, collated record `results/v2_results.json` (0.03 MB).
Full derived cut tables stay beside the code (`code/v2/v2_drift_cells.json` 0.38 MB,
`code/v2/v2_silence_cells.json` 0.32 MB), never in `results/`. Nothing over 50 MB written.

Order of work followed protocol v2 section 2: for every attack both positive controls were
built and run before the attack touched the real data. No control was adjusted after it
failed. Two attacks and one leg of a third failed a control and are reported as
INADMISSIBLE with their results withheld, not as findings.

---

## 0. The machinery is the paper's machinery

Before any attack, `00_verify_prep.py` and `01_verify_silence.py` rebuild the paper's
matched-set design in vectorised form and check it against `results/redteam_fixes.json`
and `results/headline.json`.

- 16 of 16 drift cells reproduce exactly, including 30/55, 28/55, 22/43, 26/51, 26/49
  and the 35/55 baseline-matched late share.
- 6 of 6 silence cells reproduce exactly, including 28/55 with pooled control 0.2729 and
  risk ratio 1.8655, and 37/68 with pooled 0.2777 and ratio 1.9592.
- The deterministic clustering returns 56 corporate groups, as published.

The sweeps therefore run on the paper's pipeline and not on a different one.

---

## 1. Verdicts

| Attack | Controls | Verdict |
|---|---|---|
| A1 abstract and response audit | both pass | OVERTURNED |
| A2 minimum detectable effect | both pass | OVERTURNED |
| A3 derived drift cut space | OVERTURNED control FAILS | INADMISSIBLE, claim UNTESTED |
| A4 derived silence cut space | both pass | OVERTURNED |
| A5 trait versus signal | both pass | SURVIVES |
| A6 nil-taper contrast | both pass | OVERTURNED |
| A7 size and age comparator | OVERTURNED control not constructible | INADMISSIBLE, claim UNTESTED |
| A8 phrase leg | both pass | SURVIVES |
| A8 recovery leg | OVERTURNED control returns WEAKENED | INADMISSIBLE, claim UNTESTED |

---

## 2. A1. The abstract against the results object

Controls. Seeded-corruption abstract (0.545 to 0.554, pooled to mean, 1.87 to 2.10):
all three caught and located, returns OVERTURNED. Mechanically regenerated abstract:
zero findings, returns SURVIVES. Admissible.

Result. **OVERTURNED, on the scope phrase alone.**

- All 37 numeric assertions parsed from the abstract reproduce from the results object
  at the scope claimed. All 14 table rows reproduce exactly from their k and n. This
  paper does not have UK-16's disease, and the register's part 0 reading is confirmed.
- The single condition that fires is D4. Pool C holds 9,888 members, of which **509 are
  absent from the 2026-07 register**. The registered threshold is greater than 0. The
  phrase "purged of every identifiable within-window failure" is false on its face.
  Zero pool members appear in any bounded Gazette notice under any event type, so the
  purge is complete against the record it can see; the record cannot see a within-window
  failure that completed and was struck off before the snapshot.
- Register reconciliation closes with residual 0 on both identities: 237 insolvency
  adjacent equals 186 purged plus 48 failed or event firms plus 3 already removed by the
  CVL census; 532 absent equals 509 in pool C plus 23 outside it.
- The two sets of 55 are distinct objects: intersection 48, seven members each way. The
  twin "28/55, 0.509, 0.381 to 0.636" rows share k and n but not membership. The
  coincidence flagged in the register is a coincidence, not a variable collision.
- D2 confirmed: section 6.2's "entity-level 1.96 to 2.18" matches neither the pooled
  range (1.92 to 2.50) nor the mean range (2.04 to 2.60). Mixed denominators.
- D3 confirmed: the response document's "twelve cuts spanning 0.510 to 0.564" runs over
  eight primary-metric cuts spanning 0.510 to 0.545; 0.564 is the active-controls late
  share, a secondary metric.

---

## 3. A2. The minimum detectable effect

Controls. Size 0.01 at n = 55: power at 0.685 is 0.5274, returns OVERTURNED. Quoted MDE
0.70 at size 0.05: power 0.8125, returns SURVIVES. Admissible.

Result. **OVERTURNED**, reproducing the adversary's blind arithmetic to four places.

- n = 55: exact two-sided rejection region k <= 19 or k >= 36, actual size 0.0300,
  **exact power at 0.685 is 0.7395**, exact 80 per cent MDE **0.697**. The abstract's
  0.685 is the normal fixed point (0.6849) computed by the results object; the estimator
  disagrees with every p-value the paper quotes.
- n = 49: exact power at the quoted 0.695 is 0.7882, exact MDE 0.698. Nearly right.
- Effective n: 55 events, 49 independent groups, 52 distinct change vectors. Exact MDE
  moves only to 0.698 and 0.697 respectively, so the dependence does not bite here.
- Seeded group-block permutation over 49 blocks: **MDE 0.725**, above the registered
  0.71 threshold, so the WEAKENED condition also fires.

The honest statement is that the design leaves true shares up to about 0.70, and up to
0.725 once group blocks are respected, unexcluded.

---

## 4. A3. The derived drift cut space. INADMISSIBLE

Candidate space enumerated from the pipeline's parameter surface: 8 dimensions,
**1,152 cells against 14 reported (82x)**. Dimensions printed in `_a3.json`.

Controls, run before the real sweep.

- SURVIVES control (within-matched-set label permutation, SEED=0): base cell 25/55, and
  4.3 per cent of primary cells exclude one half, at the nominal expectation. **Passes.**
- OVERTURNED control (+12.0 added to the final value of a seeded 12 of the 55 eligible
  failed reporters): base cell moves only from 30/55 to **32/55 = 0.582, Wilson lower
  bound 0.450**, and just **4.0 per cent** of primary cells clear one half. The registered
  requirement is condition (a) on the base cell and a clear majority of primary cells.
  **Fails.**

Under protocol v2 section 2 the attack is inadmissible and the claim is UNTESTED. The
sweep ran and its outcome is withheld from `results/v2_results.json`, which records the
dimension list, the cardinality and the control failure only.

Diagnosis for the ADVERSARY, offered because the register invites amendment in the open
and not as a result. The outcome is an exceedance of the matched-control median, so a
+12.0 shift flips only events whose change already sits within 12 units of that median.
At n = 55 the interval criterion needs k >= 35, five flips from 30; the seeded shift
delivered two. The control is under-powered by construction, not wrong in kind. A faithful
amendment would calibrate the shift to a stated number of flips, or seed it on
non-exceeding events, and would then be capable.

---

## 5. A4. The derived silence cut space

Candidate space enumerated from the pipeline: 7 dimensions, **648 cells against 6
reported (108x)**, of which 216 are sector-matched-events cells, a dimension the paper
reports for drift and never for silence.

Controls. Within-matched-set relabelling of one control as the failed unit: minimum
pooled ratio 0.367 with 632 cells covering 0, returns OVERTURNED. Truncation of every
failed history at 400 days before the event: minimum pooled ratio 1.916 with no cell at
simulation p >= 0.01, returns SURVIVES. Both pass. Admissible.

Result. **OVERTURNED.**

- Minimum pooled risk ratio over cells with at least 30 events is **1.549**, above the
  1.30 floor, so that limb does not fire. Maximum 2.944.
- **Seven cells have a Newcombe difference interval covering 0** and **three have a
  simulation p above 0.05**. Either fires the OVERTURNED condition.
- Every one of the ten firing cells is a **sector-matched-events cell at a 548-day
  window**. The least favourable is 17/47 = 0.362 against pooled 0.233, ratio 1.549,
  difference +0.128 (+0.006 to +0.271), simulation p 0.0238; the widest is
  dedup=group_first, poolA, sector-matched, tenure 0, shift 30, window 548, duty 730 at
  14/39, difference +0.128 (-0.004 to +0.285), simulation p 0.0523.
  [Correction, 2026-08-12, per V2-ADJUDICATION.md section 3: there are SEVEN distinct
  firing cells, not ten; the three at simulation p above 0.05 are a subset of the seven
  whose interval covers zero. And the 17/47 minimum-ratio cell quoted above does not
  fire: its interval is +0.006 to +0.271 and its p is below 0.05. It is the
  minimum-ratio cell, not a member of the firing set. `results/v2_results.json` was
  correct throughout; this run document double-counted.]
- Certification also fails on its own terms: 68 of 648 cells sit at simulation p >= 0.01
  and not every cell reaches a ratio of 1.60.

The abstract calls 28/55 with ratio 1.87 "the least favourable defensible cut". It is not.
The dimension the register said was missing is the dimension in which the claim fails.

---

## 6. A5. Trait or signal

Horizon set derived in 183-day steps, not listed: 0, 183, 366, 549, 732, 915, 1,098 days,
the last surviving at 38 group events, above the registered floor of 30. The registered
1,098-day test point is reached, so no amendment is required.

Controls. Trait world (last filing dates redrawn independent of event timing): ratio of
differences 1.836 at simulation p 0.0000, returns OVERTURNED. Signal world (compliant
filing to exactly 400 days before the event): ratio -0.135, returns SURVIVES. Both pass.
Admissible.

Result. **SURVIVES.**

| h (days) | failed | share | control pooled | ratio | difference (95 per cent) | sim p |
|---|---|---|---|---|---|---|
| 0 | 28/55 | 0.509 | 0.273 | 1.87 | +0.236 (+0.108 to +0.363) | 0.0000 |
| 183 | 24/51 | 0.471 | 0.251 | 1.88 | +0.220 (+0.090 to +0.354) | 0.0003 |
| 366 | 23/51 | 0.451 | 0.226 | 1.99 | +0.225 (+0.096 to +0.360) | 0.0001 |
| 549 | 19/50 | 0.380 | 0.190 | 2.00 | +0.190 (+0.069 to +0.329) | 0.0028 |
| 732 | 12/48 | 0.250 | 0.173 | 1.45 | +0.077 (-0.024 to +0.215) | 0.1082 |
| 915 | 10/41 | 0.244 | 0.158 | 1.55 | +0.086 (-0.019 to +0.236) | 0.1034 |
| 1,098 | 7/38 | 0.184 | 0.098 | 1.88 | +0.086 (-0.006 to +0.236) | 0.1334 |

The difference at three years is 0.366 of the difference at the event, so the OVERTURNED
band (at least 0.50) does not fire; the WEAKENED band (0.25 to 0.50) requires simulation
p below 0.05 and the value is 0.1334, so it does not fire either; and the interval at
1,098 days covers 0, which is the register's explicit certification limb. The temporal
framing, the lead-time reading and the monitoring recommendation stand as registered.

Flag for the ADJUDICATOR, not a change to the verdict. The registered statistic is the
difference, and on the difference scale the profile decays. On the ratio scale the same
profile is flat, 1.87 at the event against 1.88 three years out, because the matched
control rate falls from 0.273 to 0.098 over the same horizons. The verdict is faithful to
the register; the reading is scale dependent and the manuscript should say so.

---

## 7. A6. The nil-taper contrast

Controls. Control rate 0.011 with 11 of 55 failed: P(0 of 55) = 0.544 > 0.05, returns
OVERTURNED. Control rate 0.15 with 0 of 55: P = 0.00013, returns SURVIVES. Both pass.
Admissible.

Result. **OVERTURNED.** Matched-control nil-last rate 0.0103 mean, 0.0134 pooled.

- **P(0 of 55) = 0.564** on the mean rate, 0.477 on the pooled rate, 0.563 by Poisson
  binomial. Zero is the modal outcome under no difference.
- Newcombe difference -0.0134 (-0.0141 to +0.0519), covering 0.
- Strict validity: 0/51, P = 0.660. Group de-duplicated: 0/49, P = 0.602.
- The control nil-last rate would have to exceed **0.0530** for zero of 55 to be
  surprising at 5 per cent.

Section 5.5 already says this correctly. The abstract and the conclusion present a modal
outcome as a distinguishing behaviour of failing firms. The survivable restatement is
panel-wide and descriptive: a nil return is almost never anyone's last report.

---

## 8. A7. Size and age comparator. INADMISSIBLE

Register cover for `accounts_category` and `incorporation_date` is 0.948 of reporters.
Twenty-nine of the failed groups drop for want of a register match or controls, which is
the dissolved margin the register predicted.

Controls.

- SURVIVES control (failure world, silence drawn at 0.51 failed against 0.27 control,
  independent of size and age): unmatched 1.722, matched 1.735, simulation p 0.0049.
  **Passes.**
- OVERTURNED control (size world, silence drawn from `accounts_category` alone, calibrated
  to the observed marginal 0.260 and failed raw mean 0.420): matched ratio 1.394 with
  simulation p 0.9031, but the unmatched ratio reaches only **1.190**. The registered
  OVERTURNED condition conjoins a matched ratio below 1.30 with an unmatched ratio above
  1.60. Sweeping the size-gradient strength from alpha 1.25 to 8.00 the **maximum
  unmatched ratio attainable in any pure-size world is 1.311**, so the conjunction cannot
  be satisfied at any calibration. **Fails, and fails as a matter of constructibility.**

The attack is inadmissible, the claim is UNTESTED, and the real-data statistic is withheld
from `results/v2_results.json`. Diagnosis for the ADVERSARY: `accounts_category` carries
too little of the silence variation for a pure-size world to reproduce the observed raw
contrast, so the unmatched limb of the condition is unreachable by construction. Dropping
that conjunct, or calibrating the size world to the observed unmatched ratio rather than
to the marginal, would make the attack capable.

---

## 9. A8. Selective detection

Two legs, adjudicated separately as registered.

**Phrase leg. Admissible, SURVIVES.** Controls: a complexity world where multi-company
notices lose their number returns a difference of -0.0489 with an interval excluding 0 and
fires; an independent world returns +0.0017 with an interval covering 0 and does not.
On the real bounded window of 13,034 administration and winding-up notices, the
multi-company phrase share is 29/12,450 = 0.00233 among notices with an extracted number
against 1/584 = 0.00171 among those without: **difference +0.00062 (-0.00734 to
+0.00235)**, far inside the registered 0.02 threshold and covering 0. Detection is not a
function of notice complexity in this window.

Worth recording against inherited exposure I1: only **584 of 13,034** bounded notices in
the two event types that supply the paper's events lack an extracted number, 4.5 per cent,
against 34.4 per cent across all 55,716 notices. The whole-artefact figure overstates the
exposure of this paper's event set, because the loss is concentrated in CVL resolutions.

**Recovery leg. INADMISSIBLE.** The selective-world OVERTURNED control recovers 22 events
and returns WEAKENED, not OVERTURNED: the recovered silence share differs by +0.327
(+0.071 to +0.514), which fires the WEAKENED limb, while the augmented pooled ratio stays
at 1.866 with an interval excluding 0, so the OVERTURNED limb does not fire. The
unselective-world SURVIVES control passes. Under the strict reading of protocol v2
section 2 the leg is inadmissible and its result is withheld.

---

## 10. Deviations from the register

None in what was computed. Every attack ran as written: no altered condition, no moved
window, no substituted statistic, no amendment. The three withheld results are withheld
because their controls failed, which is the register's own instruction, and no control was
touched after it failed.

One implementation note that changes nothing: `prep.py` rebuilds the paper's matched-set
machinery in numpy rather than calling `common.build_matched_sets` cell by cell, because
1,152 and 648 cells with per-cell rebuilds do not finish. Section 0 above is the proof
that the rebuild is the same object, cell for cell, on every published cut.

## 11. For the withdrawal sweep

If the ADJUDICATOR withdraws on A1, A2, A4 or A6, the repository-wide grep should carry:
`0.685`, `80 per cent power`, `purged of every identifiable within-window failure`,
`least favourable defensible cut`, `never taper through nil returns`, `0 of 55`,
`1.96 to 2.18` and `twelve cuts`, across `MANUSCRIPT.md`, `manuscript/UK26.docx`,
`response-to-reviewers.md`, `RESULTS.md`, `SPEC.md` and `figures/`.
