# UK-11 v2 adjudication

Adjudicated 2026-08-06 by the ADJUDICATOR, who wrote neither `attacks/ATTACK-REGISTER-V2.md`
nor `attacks/V2-RUN.md` nor any analysis in this workspace. Protocol
`00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, companion `00-strategy/V1-REVERIFY-BATCH-A.md`.
Target journal on arrival: Ecological Economics. Status on arrival: SUBMISSION READY.

**Result. One claim certified, five untested, one withdrawn, plus two abstract clauses that fail
on the paper's own record without any attack. Every load-bearing number in the paper reproduces
exactly against an independent rebuild. The paper cannot go to a portal unchanged, and unlike
batch A no stated contribution is falsified: the required changes are two abstract clauses and
one rewritten subsection, not a demotion.**

---

## 1. Control audit, then verdict

The mechanical gate first: both controls must have behaved as registered, claim-false returning
OVERTURNED and claim-true returning SURVIVES. Where either failed the attack is inadmissible,
its verdict does not count, and its claim is UNTESTED, which is not the same as true.

| Attack | Control FALSE | Control TRUE | Admissible | Verdict | Claim status |
|---|---|---|---|---|---|
| A1 band exclusion | pass (1.000 not-excluded, floor 0.80) | **fail, 0.820 against 0.95** | no | none | UNTESTED |
| A2 precise null and interval | pass (65.8 per cent of cells fire) | **fail, 0 of 200 reps meet SURVIVES** | no | none | UNTESTED |
| A3 only a zero-effect process | **fail, nominated DGP returns -2.571, 0.000 inside** | pass (20 of 20) | no | none | UNTESTED |
| A4 infeasible as treatment effects | pass (m\* = 0.50) | pass (m\* = 20) | **yes** | **OVERTURNED** | WITHDRAWN |
| A5 the 49 to 245 per cent range | pass (30.3 per cent, detectable) | **fail, min 505.2 against 1,000** | no | none | UNTESTED |
| A6 strongly targeted, r = 0.70 | pass (200 of 200 below 0.30) | **fail, min \|r\| 0.254 against 0.50** | no | none | UNTESTED |
| A7 the tenure hypothesis is refuted | pass (absorption 0.3436) | pass (movement 0.0004) | **yes** | **SURVIVES** | CERTIFIED |

I confirm the ANALYST's admissibility calls. Five of the seven attacks carry a registered
threshold that is unreachable in the world the register itself builds:

- **A2** takes a maximum over 252 heterogeneous cells and asks it to fall below 0.60. Under a
  true zero the maximum is 2.309. The registered OVERTURNED condition (max \|L\| >= 0.87) fires
  on a true zero, so the attack returns OVERTURNED whatever it is fed.
- **A5** asks for required falls above 1,000 per cent on a grid whose own top end (6.0x) produces
  505.2 per cent.
- **A6** asks a genuine quintile gradient to clear \|r\| >= 0.50 across a measure space in which
  it reaches 0.254.
- **A1** binds an analytic limb that survives its true-world control to a bootstrap limb that does
  not: under a true zero, 18.0 per cent of replications put at least one draw at or below the
  floor, so the paper's `0 of 999` is not reproducible in worlds where the claim is true.
- **A3**'s false world could not be built: the register's premise, that Section H's `+0.106` under
  `IMD x year` implies an IMD-loaded true effect would be destroyed, is not borne out. The battery
  returns -2.571 on that DGP, more than the imposed mean.

A7's register assigns OVERTURNED and SURVIVES to the same configuration. The claim under test is
the refutation; the configuration establishes that a control shown to absorb a pure-tenure
coefficient completely leaves the real one at 0.0013. I record **SURVIVES**, as the ANALYST did.

---

## 2. Recomputation, not acceptance

Rebuilt independently with statsmodels OLS on explicit dummies and LA-clustered covariance, a
different code path from both `hdfe()` and `lsq_full_dummy()`, and from the raw workbooks.

| Quantity | Paper | Independent rebuild |
|---|---|---|
| Conventional TWFE | -1.759 (se 0.315) | **-1.7587 (se 0.3148)** |
| Plus region x year FE | -0.920 | **-0.9198** |
| Clean controls | +0.076, p 0.694, CI [-0.300, +0.451] | **+0.0755, p 0.6942, CI [-0.301, +0.452]** |
| Full battery | +0.175 | **+0.1753 (se 0.1737)** |
| Identifying variance retained | 56.7 per cent | **56.74 per cent** |
| Targeting r, paper's cell | 0.70 | **0.6967 (2021 snapshot)** |
| Targeting sweep, 448 cells | not reported | **min \|r\| 0.4392, max 0.7884, 0 below 0.30, 0 sign reversals** |
| Landlord / arrears / s.21 / mortgage, full battery | +0.419 / +0.076 / +0.344 / +0.064 | **+0.41884 / +0.07578 / +0.34361 / +0.06437** |
| Feasibility ceilings | 0.170 / 0.047 | **0.169557 / 0.046778** (mortgage 0.037175) |
| Ceiling ratios | 2.5x / 7.3x / 1.7x | **2.470 / 7.346 / 1.731** |
| Treated share chain | m = 1.722, h = 58.1, 5.81 per cent | **1.72203, 58.0709, 5.807 per cent** |
| A1 derived s, re-parsed from HEE T4.4 | eight sub-tables | **0.37675 to 0.99684, all eight exact** |
| f_lo | 2,472,012 / 24,845,794 | **0.099494** |
| min(floor) over derived space | 0.218 | **0.21766, at s = 0.37675, f = 0.09949** |

Nothing in the paper's arithmetic is wrong. This is the cleanest reproduction in the reverify
programme so far.

### What recomputation did find

1. **`V2-RUN.md` misstates the T4.3 denominator by a factor of two.** It records tenure shares
   computed "over 5,073,272 households of known tenure". The published figure is **2,536,586**
   (HEE 2025 ed T4.3, ECO block; `RESULTS.md` Section T2 has it right). `a4_a5_ceiling.py` sums
   columns 2 onwards of each T4.3 row, which includes the row-total column and the
   valid-percentage column, so every count is its own double plus its own percentage. The error
   cancels exactly in the ratio, because adding `share x 100` to the numerator and `100` to the
   denominator leaves the share unchanged, so all four tenure shares are correct to eight decimals
   and no verdict moves. The printed denominator is still wrong and must not be carried into the
   paper.
2. **The A4 and A5 denominator is England and Wales, not England.**
   `ons_census2021_ts054_tenure_la.csv` carries 22 Welsh authorities; the code sums 24,783,164
   households and prints "TS054 England". England alone is 23,436,053. Recomputed on England only,
   `m*` moves 3.061 to **3.079** (pooled landlord), 1.526 to **1.519** (mortgage), 10.453 to
   **10.550** (s.21). Under 1 per cent, verdict unchanged.
3. **A1's `s` set was not re-derived.** `a1_band.py` reads it from
   `data/processed/redteam_summary.json`, the pipeline's own object, where the register required a
   programmatic derivation from the published matrices. I re-parsed the eight T4.4 sub-tables from
   the raw workbook: every value is exact (T4.4a 6,080/11,512 = 0.52814; T4.4d 1,371/3,639 =
   0.37675; T4.4g 28,049/28,138 = 0.99684). Nothing moves, but this is the shared-code exposure
   the register itself lists as item 1, reappearing inside the attack meant to test it.
4. **The band exclusion is specification-dependent in a way the paper does not report.** Inside
   the paper's own control space (region x year FE and IMD x year) over the full 2019 to 2024
   window, the annual-flow treatment returns lower limits of -1.012, -0.979, -0.928 and -0.899,
   all below the quoted band floor of -0.87. This is precision, not magnitude: the flow
   coefficients run -0.24 to -0.40 with standard errors of 0.29 to 0.35 against 0.19 for the
   cumulative stock. The exclusion holds for the paper's chosen treatment definition and not for
   the flow definition, and the paper says nothing about that.

---

## 3. The manuscript against its own results

Checked independently of every attack, which is where batch A found UK-16.

**Two abstract clauses fail on the paper's own record.**

1. **"adversarial simulation recovers a true effect of conventional magnitude"** (abstract, and
   repeated at section 7.1). The simulation the paper reports imposed **1.0**. The conventional
   estimate is **1.759**. The simulation recovered 57 per cent of the magnitude the word names.
   No attack was needed to find this; section 6.2 of the same manuscript states the imposed value.
   Repairable rather than fatal: the v2 A3 run does impose 1.759 and the full battery returns
   -1.766 to -1.771 across all four confounders, so the sentence is true of a run the paper does
   not yet cite.
2. **"rules out all but a sixth of the conventional magnitude"** (sections 6.2 and 6.3). The
   achieved lower limit is **0.29956**, which is 1/5.87 of 1.759. A sixth would be 0.29317. The
   stated bound is tighter than the interval supports by 2.2 per cent. This is UK-15's defect
   class at a fortieth of UK-15's size, so a wording correction rather than a finding: "a fifth".

**One further drift.** The abstract and section 1 say the band is calibrated "from published
inputs". The band-crossing share `s` is published; the pre-treatment fuel-poverty share `f` is
not, at any geography, as `BLOCKERS.md` item 8 records. Section 6.4 discloses this plainly. The
abstract and introduction do not, and the quoted floor of 0.87 is the product of two chosen
numbers, `5.807 x 0.3 x 0.5`.

Everything else checks out: 0.87 = 5.807 x 0.3 x 0.5, 3.88 = 5.807 x 0.742 x 0.9, MDE 0.415 =
2.8 x 0.148, required fall 7.14 = 0.415 / 0.0581, 245 per cent = 7.14 / 2.92, 49 per cent =
245 / 5, ratios 2.5x, 7.3x and 1.7x, and the 56.7 per cent retention.

---

## 4. A4: the one overturn, and it needed no recomputation

The registered condition is explicit: the verdict is overturned as written if any of the three
margins Table A5 labels infeasible returns `m* <= 3.0`, where 3.0 is not the adversary's number
but the multiple `RESULTS.md` Section T adopts as "R1's case" and uses to withdraw the 245 per
cent headline.

On the ceiling **the paper itself publishes**, two of the three fire: the pooled landlord margin
at **2.47** and mortgage at **1.73**. The paper prints those two ratios in section 6.5 and Table
A5 as 2.5x and 1.7x. On the derived ceiling, mortgage fires at 1.53 and pooled landlord crosses to
3.06. The verdict is overturned on either.

The consequence is not cosmetic. Section 6.5 disposes of three significant positive coefficients
by declaring them arithmetically impossible as treatment effects. For two of the three that
disposal fails at treated baselines the paper's own document treats as plausible. What remains is
a positive, significant association between cumulative delivery and possession claims (+0.419,
p = 0.018; +0.064, p = 0.027) that the paper can no longer rule out on feasibility grounds and,
per certified A7, cannot explain by tenure composition either. The honest position is more
awkward than the one the paper takes, and it has to be written.

The withdrawal sweep is real: 27 surviving instances across `RESULTS.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers.md`, `BLOCKERS.md`,
`code/06_round2.py` and `manuscript/red-team/round2-referee-2-econometrician.md`.

---

## 5. What the untested claims descriptively show

Not adjudicated, and not evidence. Recorded so the rewrite is not blind.

- **A6.** Across 224 rate-based cells no cell falls below 0.44 and none reverses sign. "Strongly
  targeted" is robust in sign and strength; "r = 0.70" is one point in a 0.44 to 0.79 range.
- **A2.** The reported cell reproduces exactly. 32.5 per cent of the 252 cells return
  `b <= -0.87` with `p < 0.05`, but 108 of those cells drop region x year and 108 drop IMD x year,
  which are the specifications the paper's whole argument rejects. Restricted to the paper's own
  control set, the deepest lower limit is -2.294 and 11.1 per cent of cells fire.
- **A1.** `B_star = 0.2996`. Over the derived 688-point space, `min(floor) = 0.218`, 0.58 per cent
  of the space sits at or below `B_star` and **16.7 per cent sits below the quoted 0.87**.
- **A5.** On a single tenure-consistent convention the landlord range is 60.6 to 303.1 per cent
  against the abstract's 49 to 245. Both endpoints move in the conservative direction: detection
  is harder, not easier, so the sentence understates its own case.
- **A3.** 0 of 40 true-effect DGPs land inside the observed interval, and all 20 zero-magnitude
  DGPs do. On the registered conditions alone A3 would have returned SURVIVES.

---

## 6. Required changes

| # | File | Claim | Change |
|---|---|---|---|
| 1 | `manuscript/MANUSCRIPT.md` abstract, section 7.1 | "recovers a true effect of conventional magnitude" | False as the paper stands: the simulation imposed 1.0 against a conventional 1.759. Either state 1.0 and drop "conventional", or run and report the 1.759 simulation. |
| 2 | `manuscript/MANUSCRIPT.md` abstract, Highlight 4, sections 6.4, 7.1, 9 | "excludes the entire band ... (0.87 to 3.88 pp; 0 of 999 bootstrap draws)" | Replace with the interval-supported statement built on `B_star = 0.30`, as the register requires regardless of verdict. Drop `0 of 999` as an exclusion test and keep it only as the covariance check it performs. |
| 3 | `manuscript/MANUSCRIPT.md` section 6.5, Table A5; `RESULTS.md` Sections P, P1; `manuscript/response-to-reviewers.md`; `BLOCKERS.md`; `code/06_round2.py` | "infeasible as treatment effects", 27 instances | OVERTURNED. Withdraw for the pooled landlord and mortgage margins; `m*` is 2.47 and 1.73 against the 3.0x the paper adopts elsewhere. Retain for s.21 only, at 7.35. |
| 4 | `manuscript/MANUSCRIPT.md` sections 6.2, 6.3 | "a sixth of the conventional magnitude" | 0.29956 / 1.759 = a fifth. Write "a fifth", or "all but 0.300 pp". |
| 5 | `manuscript/MANUSCRIPT.md` abstract, section 1 | band "calibrated from published inputs" | `f` is unpublished at any geography. Carry section 6.4's disclosure into the abstract, or drop "published". |
| 6 | `manuscript/MANUSCRIPT.md` section 6.4 | band exclusion | Report that the exclusion holds for the cumulative-stock treatment and not for the annual flow, where four cells of the paper's own control space reach lower limits of -0.90 to -1.01. |
| 7 | `manuscript/MANUSCRIPT.md` section 6.5 | tenure refutation | CERTIFIED by A7 and strengthened. Add the demonstration that the control absorbs a pure-tenure coefficient completely (0.3440 to 0.0004) before it leaves the real one at 0.0013, with the qualification that the calibration scale is lambda = -157.5. |
| 8 | `attacks/V2-RUN.md` | "5,073,272 households of known tenure" | Wrong by a factor of two; the published figure is 2,536,586. Fix the column slice in `code/v2/a4_a5_ceiling.py`. |
| 9 | `code/v2/a4_a5_ceiling.py` | TS054 denominator | Restrict to England; the file carries 22 Welsh authorities. Moves `m*` under 1 per cent. |

---

## 7. Ladder

**Ecological Economics remains the honest target, after items 1 to 7.** This is the first paper in
the reverify programme whose recommended ladder does not drop, and the reason is on the record
rather than in its favour: no stated contribution was falsified, no headline number is wrong, the
one adjudicated overturn sits in a secondary subsection, and the reproduction is exact against an
independent rebuild from the raw workbooks. The conceptual contribution, metric-embedded
treatment, is untouched by anything here.

What the paper cannot say is that it has been tested. Six of seven registered claims carry no
admissible test, and the one certified claim is a supporting one. A referee who presses the band
sentence will be pressing an unpublished parameter, and the paper should meet that by stating
`B_star` rather than by defending 0.87. If the rewrite is not done, Energy Policy or Energy
Economics is the fallback, and the abstract as it stands invites a desk rejection on item 1 alone,
because a referee who reads section 6.2 will see that the simulation imposed 1.0.

Do not describe this paper as submission ready until items 1 to 7 are done.
