# UK-37 measurement rebuild: attack register

ADVERSARY register under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, written blind,
before any number tagged NEW exists. Registered 2026-08-01. Append-only after
this line: amendments go at the foot with a date and a reason and never overwrite
what is above.

One attack per claim in `SPEC-MEASUREMENT.md`, C1 to C37, numbered M1 to M37.

Naming note. `SPEC-MEASUREMENT.md` section 9 calls the G2a artefact
`attacks/GENERAL-DIAGNOSTIC-REGISTER.md`. This file is that artefact under the
filename the commissioning instruction gave. There is one register, not two, and
no file by the SPEC's name may be created.

---

## 0. Blindness declaration

Read to write this register:

- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` in full, section 2 in particular
- `SPEC-MEASUREMENT.md` in full
- `SPEC.md` in full, and `STAGE0.md` by targeted string search only
- `attacks/RESTRICTION-TEST-REGISTER.md` in full, for the procedure's own
  definitions, thresholds, floors, estimators and control constructions
- `attacks/v2r3_restriction.json`, structure and the fields named in the SPEC's
  ADJUDICATED claims. Permitted by the commissioning instruction because this
  object has been through the registered chain and its values are adjudicated
  input
- `data/raw/MANIFEST.md`
- the data dictionary of `data/raw/moa-open-data.csv`: 19,199 rows by 10 columns;
  columns `Reporting Date`, `Entity Group`, `Format`, `Category`, `Row Position`,
  `Column Position`, `Row`, `Observation Type`, `Observation`,
  `Number of Accounts`; 68 reporting dates, 2 entity groups (Banks, Non-Banks),
  2 formats (PDH, BTL), 8 categories, 46 row labels, 7 observation types. Latin-1
  encoded, thousands separators present, leading and trailing spaces in the
  numeric column names
- the header line and archive member list of UK-16's
  `mortgage-landlord-possession-csvs-2026-q1.zip`: members `CSVs/court CSV.csv`,
  `CSVs/LA CSV.csv`, `CSVs/MAP_CSV.csv`; court-level columns `Year`, `Quarter`,
  `possession_type`, `possession_action`, `court`, `region`, `value`
- `attacks/ATTACK-REGISTER-R2.md` by targeted string search only, for the R2-A3
  control-direction text and the appended admissibility defect

Not opened: `results/` in any part, `code/` in any part, `RESULTS.md`,
`manuscript/` in any part, `attacks/v2_results.json`,
`attacks/v2r2_results.json`, `attacks/restriction_test_results.json`,
`attacks/V2-RUN.md`, `attacks/V2-RUN-R2.md`, `attacks/V2-RESTRICTION-RUN.md`,
`attacks/v2_intermediate/`, `attacks/v2r2_intermediate/`,
`attacks/v2r3_intermediate/`, `data/processed/` in any part.

Nothing was computed. No rate, ratio, aggregate or verdict was derived from any
data file. The only file inspections beyond the adjudicated record were data
dictionary passes: column names and distinct label sets, with no value read in
association with any row key. Two documentary string searches were run and are
disclosed at M21 and M36 because they bear on whether those two claims can stand
as the DESIGNER wrote them.

---

## 1. Admissibility gate for every attack in this register

Protocol v2 section 2 requires one control, in which the claim is FALSE, on which
the attack must return OVERTURNED. That requirement is necessary and, on this
workspace's own record, insufficient: R2-A3 and R2-A5 were both recorded
admissible in round two while the control built so the claim was TRUE returned
OVERTURNED with `fires: false`. An attack that returns OVERTURNED whatever it is
fed is not an attack, and one that returns SURVIVES whatever it is fed is not one
either.

**Every attack in this register therefore carries two controls and is
inadmissible until both return as registered.**

- **CONTROL-FALSE.** A construction in which the claim is false. The attack must
  return OVERTURNED.
- **CONTROL-TRUE.** A construction in which the claim is true. The attack must
  return SURVIVES.

Both are run through the same code path as the real application with no parameter
changed. Both verdicts are printed beside the real verdict in the results object,
in fields `control_false_verdict` and `control_true_verdict`, together with a
boolean `attack_admissible` that is true only when the first is OVERTURNED and
the second is SURVIVES.

An attack that returns OVERTURNED on both controls is deleted from the register
and its claim is reported as untestable. An attack that returns SURVIVES on both
is deleted on the same terms. Neither may be repaired by moving its falsification
threshold; the threshold in this file is fixed. If a control cannot be built as
written, the ANALYST records why and returns here for an appended amendment in
the open.

Seeds. Every synthetic construction is generated at SEED = 0 unless a seed sweep
is registered explicitly. Where a control involves random draws, the control
verdict is the modal verdict over seeds 0 to 20 inclusive, and the per-seed
verdicts are printed.

---

## 2. Shared machinery, fixed here so each attack can be short

### 2.1 Notation, inherited unchanged

`I_b,y = P_b,y / A_b,y`; `C_b(y0,y1) = I_b,y0 / I_b,y1`;
`rho(y0,y1) = C_R(y0,y1) / C_N(y0,y1)`; books `b` in {R, N}.
`delta_clean = [ln rho_pre + ln rho_post] / (L_pre + L_post)`;
`k = S / (L_pre + L_post)`; `rho_stable = exp(k [ln rho_pre + ln rho_post])`.

### 2.2 Registered constants, all from `RESTRICTION-TEST-REGISTER.md`

| constant | value | role |
|---|---|---|
| event floor | 25 possessions per adjudicating cell | floor 1 |
| denominator floor | 500 arrears cases per adjudicating cell | floor 2 |
| width floor on SE(ln rho_stable) | 0.20 | floor 3 |
| width floor as a bound ratio | 2.20 upper over lower | floor 3, equivalent |
| width floor as a variance budget | `phi x sum(1/P_cell) <= (0.20/k)^2` | floor 3, equivalent |
| ladder | SURVIVES LB >= 2.20; WEAKENED 1.50 <= LB < 2.20; COLLAPSES LB < 1.50 | step 2 |
| segment floor | 1.20, downgrade only | step 3(a) |
| level-shift materiality | 0.35 in log points with interval excluding zero | integrity branch |
| tiling tolerance | 1e-9 in logs | run-void check |
| MDE80 | `exp(2.802 x SE)` | reported for every variant |
| Monte Carlo | SEED 0, 2,000 draws, negative binomial with variance `phi x mean` | small-cell rule |

`k` is computed from the formula and never read in. For the MLAR primary pair at
T = 2025, `k = 16/13`.

### 2.3 The level-shift estimator, called LS(date, breakset)

Fit, per book, on the quarterly series of `log I_b,t`:

    log I_b,t = alpha_b + beta_b t + sum_j gamma_b,j 1[t >= break_j] + e_b,t

by OLS with Newey-West HAC standard errors at four lags. Return
`gamma_R,date - gamma_N,date`, its standard error and its 95 per cent interval.
Unless an attack says otherwise the difference standard error is
`sqrt(se_R^2 + se_N^2)`, which is the estimator R2-A3 registered and the
restriction test ran unchanged.

### 2.4 The dispersion specification grid, DERIVED and not listed

Several attacks below require phi over a grid. The grid is not hand-written. The
ANALYST enumerates it programmatically from the free parameters of the phi
estimator as that estimator is actually implemented, by reading its signature and
its branch conditions, and prints the grid's shape and the winning cell beside
every number that comes out of it. At registration time the parameters the
estimator is known to carry are: grain in {quarterly, annual}; seasonal terms in
{included, excluded} (degenerate at annual grain and dropped there); trend in
{linear, linear plus post-bridge indicator, year fixed effects}; book aggregation
in {max over books, pooled}. If the implementation carries a parameter this list
does not name, that parameter enters the grid too and the register is amended in
the open to record it. Hand-written candidate lists are inadmissible under
protocol v2 and this clause is what stops one appearing.

`phi_min_grid(series)` and `phi_max_grid(series)` denote the minimum and maximum
over that grid, with the winning cell printed.

### 2.5 The screening statistic H, and the distinction that makes C27 testable

Two quantities, and they are not the same, and the whole of M27 turns on keeping
them apart.

**Realised width floor.** Computed after segmentation, on the eight adjudicating
cells, with the series' own `k`:

    phi_max_realised = (0.20 / k)^2 / sum over the 8 adjudicating cells of 1/P_cell
    H_realised       = phi_max_realised / phi
    width floor passes  <=>  H_realised >= 1

This is an identity, not a prediction. `H_realised >= 1` and
`SE(ln rho_stable) <= 0.20` are the same inequality rearranged.

**Screening statistic H_screen.** Computed from ONE published quarterly count
series with no segmentation, no documentation, no second book and no knowledge of
which years adjudicate:

1. Take the published quarterly count series `x_q` over its full published span,
   dropping incomplete terminal quarters.
2. `phi_screen` = Pearson chi-square over residual degrees of freedom from a
   quasi-Poisson fit of `log x_q` on a constant, a linear trend and three quarter
   dummies.
3. `P_first` and `P_last` are the annual totals of the first and last complete
   published calendar years of that series.
4. `sum_inverse_screen = 4 x (1/P_first + 1/P_last)`, the generic eight-cell proxy
   for a two-book comparison with two books of similar size.
5. `k_screen = 1.230769`, held fixed across all series so that H_screen is
   comparable, and declared in the paper as the decision's carry factor rather
   than a property of any series.
6. `phi_max_screen = (0.20 / k_screen)^2 / sum_inverse_screen`;
   `H_screen = phi_max_screen / phi_screen`.

`H_screen` uses only the published counts. It can disagree with the realised
width floor, and constructions in which it does are given at M27. That is what
makes C27 a claim rather than an identity.

### 2.6 Reference constructions reused across attacks

- **SYN-A**: control A of `RESTRICTION-TEST-REGISTER.md`, unchanged. Every
  intensity constant, true rho 1.000 everywhere, the only event a low-intensity
  second-charge segment moving from the non-regulated book into the regulated
  book at 2016Q2.
- **SYN-B**: control B, unchanged. SYN-A with a genuine threefold regulated
  compression laid underneath.
- **SYN-C1**, **SYN-C2**: controls C1 and C2, unchanged.
- **SYN-A0**: SYN-A with the relabelling removed, so the second-charge segment
  stays in the non-regulated book for the whole span. No event of any kind. Built
  here for the first time and used as a claim-FALSE or claim-TRUE control at M8,
  M10 and M25.
- **SYN-FAT**: SYN-B with every arrears stock multiplied by 20 and possession
  counts drawn Poisson about the implied means, so every adjudicating cell carries
  tens of thousands of possessions and phi is close to 1.
- **SYN-THIN**: SYN-B with the non-regulated core scaled so the minimum
  adjudicating possession cell is 20, below the event floor of 25, and phi close
  to 1.
- **SYN-NB(p)**: SYN-B with quarterly possession counts drawn from a negative
  binomial with mean equal to the SYN-B mean and variance `p x mean`, so the true
  quarterly dispersion is `p` by construction and is the same at every grain.
- **SYN-SEAS**: SYN-B with a deterministic quarter-of-year multiplier of
  (1.9, 0.6, 1.0, 0.5) applied to the possession means and Poisson noise around
  them. True dispersion is 1 at every grain once the seasonals are modelled;
  quarterly phi is large when they are not.

---

## 3. CLAIMS THAT CANNOT BE FALSIFIED AS THE DESIGNER WROTE THEM

Registered here, at the front, because a measurement paper's claims are unusually
easy to make unfalsifiable and because an attack pointed at an unfalsifiable
sentence is worse than no attack: it launders the sentence through the chain.

Six claims fail. In each case the attack below is written against a **restated**
claim, the restatement is given, and **the DESIGNER must adopt the restatement or
drop the claim before G2b**. An ANALYST who computes the original wording rather
than the restatement has run something this register does not cover.

**C4, the tiling identity.** As written, "the identity holds with a log residual
of 0.0 against a 1e-9 tolerance" is arithmetic. Three segments that tile a span
with no gap telescope exactly, in every panel, whether or not any claim about that
panel is true. Protocol v2 names this defect class in terms: "an algebraic
identity returns the same verdict on synthetic data where the claim is false".
RESTATE as: *the tiling check is a live run-void detector, in that it exceeds
1e-9 when the panel is not held fixed across the four computations.* M4 tests the
restatement.

**C22, "reporting rho_stable = 3.62 as a restricted headline is not licensed".**
"Not licensed" is a normative predicate with no computation attached. RESTATE as:
*the governing 95 per cent interval on rho_stable has an upper-to-lower bound
ratio above 2.20, so it does not separate the ladder's own thresholds of 1.50 and
2.20.* M22 tests the restatement.

**C24, "the single sentence the MLAR evidence licenses is ...".** Neither
"single" nor "licensed" is checkable, and no procedure can enumerate the sentences
a body of evidence excludes. RESTATE as: *C17, C22 and C23 all hold, and the
sentence quoted in C24 is entailed by their conjunction.* M24 tests the
restatement and the word "single" must be struck from the manuscript.

**C26, "the procedure can be stated series-independently".** Stateability is not
a property anything can measure. RESTATE as the four mechanical conditions at M26:
one module, byte-identical between runs, containing no series-specific branch,
able to reach all five terminal states, with all four controls passing on both
panels.

**C27, "H predicts whether the width floor will fail".** As written this is an
identity. With `phi_max` defined as the largest phi the observed cell counts can
carry and still meet the width floor, `H = phi_max/phi >= 1` IS the width floor
passing. A statistic cannot predict itself and the attack could never return
OVERTURNED. This is the single most serious defect in the claim list, because C27
is the paper's advertised transportable contribution. RESTATE as: *H_screen, as
defined at section 2.5, computed from the published count series alone with no
segmentation and no documentation, agrees with the realised width-floor outcome on
every series in the demonstration set.* M27 tests the restatement and can fail.

**C32, "the procedure returns a terminal state".** A function whose return type is
a five-element enumeration always returns a terminal state. RESTATE as: *on the
Irish panel the four controls pass, the tiling check does not void the run, the
procedure completes without raising, and it returns the same state on two
successive runs at the same seed.* M32 tests the restatement. Note that under the
restatement C32 carries no claim about which state, which is what the DESIGNER
asked for.

Two further wordings are admissible only with a qualifier attached:

**C6, "nine distinct dated reporting-instruction statements are enumerable".**
Nine is a parser output, not a property of the workbook. M6 tests robustness to
the pattern family and, unless the alternative family returns the same count, the
manuscript must say "at least nine".

**C28, first clause.** "Documentation-first segmentation is not equivalent to
break-search segmentation" is guaranteed once the two dates differ, and they are
already recorded as differing. The falsifiable clause is the second one, that the
two rules produce different verdicts. M28 is written against that clause only.

---

## 4. THE ATTACKS

### Part A. What the published table asserts

---

**M1. Target C1: the published series asserts rho_full = 5.6965 over 2009 to 2025.**

CONFOUND. That the headline number is a property of one convention choice rather
than of the published table, and that the paper's own recomputation reads the
number in from the adjudicated object instead of deriving it.

COMPUTATION. Reassemble the panel from
`mlar-statistics-detailed-long-run.xlsx` sheet 1.7 sections A and B, items 5 and
29, independently of `code/v2r2/r2common.py`, and recompute `rho(2009, 2025)`
under the registered convention (four-quarter mean arrears, item 29 summed over
four quarters). Then recompute it under the closed set of conventions the
published sheet itself supports: arrears basis in {four-quarter mean, year end}
crossed with numerator in {item 29 summed, item 29 at Q4} crossed with the
securitisation treatment the sheet publishes separately, if it publishes one.
Print `rho_full` for every cell with its eight counts.

FALSIFICATION.
- OVERTURNED if the independent recomputation under the registered convention
  differs from 5.696531 by more than 0.5 per cent in absolute relative terms.
- OVERTURNED if the median `rho_full` over the convention set falls below 2.20,
  because then the published table does not assert a large compression contrast,
  one reading of it does.
- WEAKENED if any single convention cell returns `rho_full` below 2.20.

CONTROL-FALSE. Feed the attack a synthetic workbook-shaped panel built so that
`rho(2009, 2025) = 1.000` exactly, together with the asserted value 5.696531.
Required: OVERTURNED. This is the test that the attack recomputes rather than
reads.

CONTROL-TRUE. Feed a synthetic panel built so that `rho(2009, 2025) = 5.6965`
exactly to five significant figures under every convention in the set. Required:
SURVIVES.

---

**M2. Target C2: the eight adjudicating cells are individually large.**

CONFOUND. That "large" is asserted rather than measured against the thing it is
supposed to defeat, which is the small-numbers explanation of the width-floor
failure.

COMPUTATION. Recompute the eight possession cells and the eight arrears cells
from the workbook independently. Compare each against
`power_check.event_floor.cell_P` and `power_check.denominator_floor.cell_A`.
Compute `min(P_cell)/25` and `min(A_cell)/500`.

FALSIFICATION.
- OVERTURNED if any recomputed cell differs from the recorded value by more than
  0.5 per cent.
- OVERTURNED if `min(P_cell) < 1000`, since the claim's work in the paper is to
  say the failure is not thin data, and a minimum cell in the hundreds would not
  support it.
- WEAKENED if `min(P_cell)/25 < 40`.

CONTROL-FALSE. SYN-THIN, minimum adjudicating cell 20. Required: OVERTURNED.

CONTROL-TRUE. SYN-FAT. Required: SURVIVES.

---

**M3. Target C3: each label-stable segment asserts less than half the straddling contrast.**

CONFOUND. That the "less than half" descriptor is an artefact of the segment
endpoints, which were chosen by a rule this paper also authored.

COMPUTATION. Recompute `rho_pre = rho(2009, 2015)` and `rho_post = rho(2018, T)`
independently. Compute `r = max(rho_pre, rho_post) / rho_full`. Then vary the
segment endpoints over the only free choices the register itself admits, which are
the pre fallback (2009 to 2013) and the post variant (2019 to T), and recompute
`r` in each.

FALSIFICATION.
- OVERTURNED if the recomputed `rho_pre` or `rho_post` differs from 1.687458 or
  1.684499 by more than 0.5 per cent.
- OVERTURNED if `r >= 0.5` in the primary pair.
- WEAKENED if `r >= 0.5` in either registered alternative pair.

CONTROL-FALSE. A synthetic panel in which the whole contrast is distributed
uniformly in time, so that `rho_pre` and `rho_post` are each about
`rho_full^(L/S)` and `r` exceeds 0.5. Required: OVERTURNED.

CONTROL-TRUE. SYN-A, where `rho_pre = rho_post = 1.000` against
`rho_full = 2.99`, so `r = 0.33`. Required: SURVIVES.

---

**M4. Target C4 AS RESTATED: the tiling check is a live run-void detector.**

CONFOUND. That the check is arithmetic and returns 0.0 on any panel whatsoever,
in which case it certifies nothing and must not be reported as evidence that the
panel was held fixed.

COMPUTATION. Two runs through the same tiling check.
(i) Real panel, four rho's computed from one loaded panel. Record the residual.
(ii) Deliberate non-fixity: compute `rho_pre`, `rho_bridge` and `rho_post` on the
four-quarter-mean arrears convention and `rho_full` on the year-end convention,
in the same call, and record the residual. Then a second non-fixity case: compute
`rho_full` after applying a 2 per cent multiplicative perturbation to the 2015
regulated arrears cell only, leaving the segment computations on the unperturbed
panel.

FALSIFICATION.
- OVERTURNED if either non-fixity case returns a residual at or below 1e-9. The
  check would then be inert and C4 must be dropped from the claim list entirely,
  not weakened.
- OVERTURNED if the real panel returns a residual above 1e-9, which voids the run.

CONTROL-FALSE. The mixed-convention case above, which is a panel that was not
held fixed. Required: OVERTURNED.

CONTROL-TRUE. The real panel, and separately SYN-A, both computed from a single
loaded panel. Required: SURVIVES.

---

### Part B. What the publisher's own documentation says

---

**M5. Target C5: the Notes sheet dates the reclassification to 2016Q1, one quarter earlier than the statutory date.**

CONFOUND. Quarter labelling. MLAR quarters are reporting periods, and if the
workbook labels the quarter ending 31 March 2016 as "2016Q1", then 21 March 2016
falls INSIDE that quarter and the note is not one quarter early, it is exactly on
the statutory date. The distinctive clause of C5 would then be a labelling
artefact, and the paper's showpiece about a publisher dating a move earlier than
the statute would be wrong.

COMPUTATION.
1. Re-extract Notes rows 20 and 21 from the workbook independently of the
   adjudicated enumeration, by scanning every cell of the Notes sheet for the
   patterns `20\d\d ?Q[1-4]`, `Q[1-4] ?20\d\d` and month-name-plus-year, and
   report every hit with its row.
2. Establish the workbook's quarter labelling convention mechanically: take any
   sheet where a quarter label sits beside a value that can be tied to a known
   calendar reference, and determine whether label `YYYYQn` denotes the quarter
   beginning or the quarter ending in that period. Print the evidence used.
3. Under the established convention, compute the calendar interval covered by the
   label `2016Q1` and test whether 21 March 2016 lies inside it.

FALSIFICATION.
- OVERTURNED if 21 March 2016 lies inside the calendar interval the workbook's
  own convention assigns to `2016Q1`, because the note is then contemporaneous
  with the statute and "one quarter earlier" is false.
- OVERTURNED if the independent scan does not return a Notes row carrying both a
  second-charge token and a regulated-inclusion token dated 2016Q1.
- WEAKENED if the convention cannot be established from the workbook and must be
  assumed.

CONTROL-FALSE. A synthetic notes sheet in which the same sentence is dated
2016Q3, fed to the attack with the assertion "2016Q1". Required: OVERTURNED.

CONTROL-TRUE. A synthetic notes sheet dated 2016Q1 under an explicitly
quarter-beginning convention. Required: SURVIVES.

---

**M6. Target C6: nine dated reporting-instruction statements, two material.**

CONFOUND. That "nine" is a property of one regular expression. A count is only a
finding if a differently written parser returns it.

COMPUTATION. Re-enumerate with three independent pattern families over every
non-numeric cell of every sheet:
(F1) `20\d\d ?Q[1-4]`; (F2) `Q[1-4] ?20\d\d`; (F3) month name or abbreviation
followed by a four-digit year, mapped to the containing quarter. Report the count
under each family, under their union, and the count of note rows containing a
reclassification token (`reclassif`, `moved from`, `moved to`, `included in`,
`transferred`) case-insensitively. Recompute `mlar_note_landing.material` by the
registered rule (on sheet 1.7 or inside an endpoint year).

FALSIFICATION.
- OVERTURNED if the union count differs from 9 by 3 or more, since the claim's
  arithmetic precision would then be spurious.
- OVERTURNED if the material count is not 2 under the registered landing rule.
- WEAKENED if the union count differs from 9 by 1 or 2, in which case the
  manuscript must say "at least nine" and print the family that produced the
  count.

CONTROL-FALSE. A synthetic notes workbook carrying 20 dated statements of which
only 9 match family F1, fed to a single-family enumeration. Required: OVERTURNED.

CONTROL-TRUE. A synthetic notes workbook carrying exactly 9 dated statements, all
of which match all three families. Required: SURVIVES.

---

**M7. Target C7: a second documented change sits inside the terminal endpoint year.**

CONFOUND. Relevance. A note dated 2025Q2 is only a threat to the estimand if it
touches a series the estimand uses. Sheet 1.7 publishes both a possession stock
and item 29, new possessions in the quarter, and a note about the stock does not
contaminate the flow the numerator takes.

COMPUTATION. Re-extract the sheet 1.7 note at row 203 and its quarter. Classify
it mechanically against the estimand's two inputs:
(i) does the text name item 5 or the arrears-accounts concept;
(ii) does it name item 29 or the new-possessions-in-quarter concept;
(iii) does it name only the possession stock at end of quarter.
Then quantify: recompute `rho_full` and `rho_post` with 2025 replaced by 2024 as
the terminal year and report the change in each.

FALSIFICATION.
- OVERTURNED if the note names neither of the estimand's two inputs under (i) or
  (ii) and falls under (iii) only, because C7 would then be a documented change
  to a series the paper does not use.
- OVERTURNED if replacing 2025 by 2024 as terminal year moves `rho_full` by less
  than 2 per cent, because the endpoint-year contamination would then be
  immaterial to everything the paper reports and C7 is decorative.
- WEAKENED if the note names the arrears input but not the possession input.

CONTROL-FALSE. A synthetic note dated 2025Q2 concerning balances outstanding
only. Required: OVERTURNED.

CONTROL-TRUE. A synthetic note dated 2025Q2 naming new possessions in the quarter
explicitly, on a panel where dropping 2025 moves `rho_full` by 15 per cent.
Required: SURVIVES.

---

**M8. Target C8: a material differential level shift at the documented date.**

CONFOUND. Two, both of which can move the interval across the 0.35 threshold.
First, the difference standard error `sqrt(se_R^2 + se_N^2)` assumes the two
books' regression errors are independent. They are not: common macroeconomic and
court-listing shocks hit both books, and positive residual correlation widens the
true interval. Second, the estimate is conditional on a break set that was chosen
rather than derived.

COMPUTATION.
1. Re-run LS(2016Q1, breakset) and LS(2016Q2, breakset) independently.
2. Compute the Pearson correlation `r` of the two books' HAC-adjusted residuals
   over the fitted span and recompute the difference standard error as
   `sqrt(se_R^2 + se_N^2 - 2 r se_R se_N)`. Print `r`. Recompute both intervals.
3. Re-run under three break sets, enumerated programmatically rather than listed:
   (B1) the single tested break alone; (B2) the registered set {2014Q2, 2016Q2,
   2020Q1}; (B3) the registered set plus every quarter returned by the M6
   enumeration that lies inside the fitted span.

FALSIFICATION.
- OVERTURNED if, under the correlation-corrected standard error, the 95 per cent
  interval includes zero at BOTH 2016Q1 and 2016Q2 under the registered break set
  B2.
- OVERTURNED if `|gamma_R - gamma_N| < 0.35` at BOTH 2016Q1 and 2016Q2 under any
  one of B1, B2, B3.
- WEAKENED if either condition holds at exactly one of the two dates, or under
  exactly one break set.

CONTROL-FALSE. SYN-A0, which has no relabelling and no event of any kind at 2016.
Required: OVERTURNED, that is `|difference| < 0.35` with an interval including
zero, so the estimator does not manufacture a shift where none exists.

CONTROL-TRUE. SYN-A, which has the documented relabelling and nothing else.
Required: SURVIVES, that is `|difference| > 0.35` with an interval excluding zero
under B2 and under the correlation correction.

---

**M9. Target C9: the pre segment is not contaminated, so the integrity branch does not fire.**

CONFOUND. This is a null claim and it is the one place in the paper where a null
is read as clean rather than as uninformative, which is the exact error the paper
exists to name. The recorded intervals at 2014Q2 and 2015Q2 reach -0.4845 and
-0.5214, both beyond 0.35 in absolute value, while the branch reads the point
estimate alone. A branch that reads only the point estimate will declare a segment
clean whenever it lacks the power to declare it dirty.

COMPUTATION.
1. Re-run LS(2014Q2, B2) and LS(2015Q2, B2) independently and record the
   difference, its standard error and its interval.
2. Compute the minimum detectable shift at 80 per cent power,
   `MDS80 = 2.802 x se_difference`, at each date.
3. Compute whether the 95 per cent interval on `|difference|` contains 0.35 at
   each date.
4. Apply the paper's own reasoning to itself: run the width-floor logic on the
   integrity branch by asking whether the branch could have separated 0.00 from
   0.35 at these standard errors.

FALSIFICATION.
- OVERTURNED if `MDS80 > 0.35` at either 2014Q2 or 2015Q2, because the branch's
  non-firing is then a statement about its power and not about the segment, and
  C9's clean-pre-segment reading is unsupported.
- WEAKENED if the 95 per cent interval on the absolute difference contains 0.35 at
  either date, in which case the manuscript must disclose that the pre segment is
  declared clean at a confidence the bridge is not declared dirty at.

CONTROL-FALSE. SYN-B with an additional genuine differential shift of 0.50 log
points planted at 2014Q2. Required: OVERTURNED.

CONTROL-TRUE. SYN-B with no shift at 2014Q2 and arrears stocks scaled up so that
`se_difference < 0.10` and `MDS80 < 0.28`. Required: SURVIVES.

---

**M10. Target C10: 13.7 per cent of the regulated arrears denominator arrives in the move quarter.**

CONFOUND. Baseline and date. The percentage is computed against one baseline (the
mean of four preceding quarters) at one date (2016Q2), while the paper's own
documentation-first rule says the workbook dates the move to 2016Q1. If the jump
is invisible at the documented date, either C5 or C10 is wrong.

COMPUTATION. Recompute the one-quarter change in `A_R` and `A_N` against
(i) the mean of the four preceding quarters and (ii) the immediately preceding
quarter, at both 2016Q1 and 2016Q2, under both arrears conventions. Report the
level change, the percentage change and the implied share of the regulated
denominator, twelve numbers in all, with the counts printed.

FALSIFICATION.
- OVERTURNED if the recomputed 2016Q2 regulated gain differs from +20,415 by more
  than 1 per cent under the registered baseline and convention.
- OVERTURNED if the regulated gain at 2016Q1 under the registered baseline is
  below 5,000 cases, because the documented date would then carry no visible
  transfer.
- OVERTURNED if the non-regulated change is not of opposite sign to the regulated
  change at the date where the regulated change is largest, since a transfer must
  show opposite signs.
- WEAKENED if the implied share moves outside 10 to 18 per cent across the twelve
  cells.

CONTROL-FALSE. SYN-A0, in which no population moves between books at any date.
Required: OVERTURNED.

CONTROL-TRUE. SYN-A, in which a known population of the registered size moves at
2016Q2. Required: SURVIVES.

---

### Part C. What the restriction procedure returns on MLAR

---

**M11. Target C11: the excised bridge is itself undecided, interval spanning 1.00.**

CONFOUND. The bridge interval is built with `phi = 280.05`, which was estimated on
the union of the ADJUDICATING windows, and the bridge is by construction excluded
from those windows. An off-window dispersion parameter is being imported into an
interval it was not estimated for, and it is the width of that interval, not the
point estimate, that keeps the three-part reclassification finding from firing.
The claim that "the bridge is undecided" may therefore be an artefact of the
import.

COMPUTATION.
1. Recompute `rho_bridge` and its analytic interval as registered, with
   `phi = 280.05281`.
2. Re-estimate phi on the bridge quarters alone, 2016Q1 to 2017Q4, by the same
   quasi-Poisson fit, calling it `phi_bridge`, and print the residual degrees of
   freedom. Where the degrees of freedom fall below 4, report that and fall back
   to the whole-span phi estimated over 2009Q1 to 2025Q4 with the bridge included,
   calling it `phi_span`.
3. Recompute the bridge interval under `phi_bridge` and under `phi_span`.
4. Report, for each, whether the interval includes 1.00 and whether the lower
   bound exceeds 1.00.

FALSIFICATION.
- OVERTURNED if the 95 per cent interval on `rho_bridge` excludes 1.00 under
  `phi_bridge` or under `phi_span`, because then the bridge is decided and C11 is
  false, and by the coupling at M23 the three-part reclassification finding
  becomes live.
- WEAKENED if the interval includes 1.00 under all three dispersion choices but
  the lower bound rises above 0.90 under any.

CONTROL-FALSE. A synthetic bridge with a true contrast of 3.00 across it and
possession cells of 5,000 each drawn Poisson, so the interval is tight and
excludes 1.00. Required: OVERTURNED.

CONTROL-TRUE. SYN-A's bridge under a true contrast of 1.000 with dispersion
matched at every grain by SYN-NB(280). Required: SURVIVES.

---

**M12. Target C12: the width floor fails, SE = 0.7860 against 0.20. THE LOAD-BEARING ATTACK.**

CONFOUND. Grain mismatch. `SE(ln rho_stable)` is a statement about eight ANNUAL
cell counts, and the variance multiplier applied to it, `phi = 280.05`, was
estimated from QUARTERLY residuals. If the excess quarterly dispersion is
within-year structure, seasonal, listing-driven, or a level pattern that averages
out across four quarters, then the annual cells are far less dispersed than the
quarterly ones and the registered SE overstates the width by a large factor. This
is the single point at which the paper's whole verdict can be wrong, and if this
attack fires the UNDERPOWERED verdict does not stand.

COMPUTATION.
1. Re-derive `sum(1/P_cell)` over the eight adjudicating cells and reproduce
   `SE = k sqrt(phi sum(1/P_cell))` at `phi = 280.05281`.
2. Estimate phi at the ANNUAL grain: quasi-Poisson fit, per book, of
   `log P_b,y` on a constant, a linear year trend and a post-bridge indicator,
   over the adjudicating years 2009 to 2015 and 2018 to 2025, Pearson chi-square
   over residual degrees of freedom, `phi_annual = max over books`. Print n and
   df per book.
3. Recompute `SE_annual = k sqrt(phi_annual sum(1/P_cell))`, the interval, the
   bound ratio and MDE80.
4. Report the ratio `phi / phi_annual` and the implied inflation of the width.
5. As a second, non-parametric route, estimate the variance of `ln rho_stable`
   directly by a moving-block bootstrap on the two books' annual log-intensity
   series, block length 3 years, 2,000 replications, SEED 0, and print the
   resulting SE beside the two analytic ones.

FALSIFICATION.
- OVERTURNED if `SE_annual <= 0.20`, or if the block-bootstrap SE is at or below
  0.20. The width floor would then pass and the MLAR verdict would not be
  UNDERPOWERED.
- WEAKENED if `0.20 < SE_annual <= 0.40`, in which case the floor still fails but
  the manuscript may not describe the failure as "by a factor of about four on
  MDE" and must restate it at the measured factor.

CONTROL-FALSE. SYN-SEAS, where every bit of the quarterly dispersion is
deterministic seasonality and the true annual dispersion is 1. The quarterly phi
will be large, the annual phi close to 1, and the attack must detect that the
width-floor failure is a grain artefact. Required: OVERTURNED.

CONTROL-TRUE. SYN-NB(280), where the dispersion is genuine and identical at every
grain. Quarterly and annual phi must agree to within a factor of 1.5 and the floor
must fail at both. Required: SURVIVES.

---

**M13. Target C13: the failure is not a small-numbers problem.**

CONFOUND. That "not small numbers" is conditional on the quasi-Poisson variance
model being the right one, and that the factors 119 and 78 are arithmetic
restatements of the floors rather than evidence.

COMPUTATION. Recompute `min(P_cell)/25`, `min(A_cell)/500`,
`sum(1/P_cell)` over the eight cells, and the counterfactual
`SE(phi = 1) = k sqrt(sum(1/P_cell))`.

FALSIFICATION.
- OVERTURNED if `SE(phi = 1) > 0.20`, because the counts alone would then be
  insufficient and the failure would not be attributable to dispersion.
- OVERTURNED if `min(P_cell)/25 < 10`.
- WEAKENED if `min(A_cell)/500 < 20`.

CONTROL-FALSE. SYN-THIN, where `SE(phi = 1) > 0.20` by construction. Required:
OVERTURNED.

CONTROL-TRUE. SYN-FAT. Required: SURVIVES.

---

**M14. Target C14: the failure is entirely dispersion, phi 280.05 against an allowance of 18.13.**

CONFOUND. Specification. phi is the Pearson dispersion of the residuals from a
chosen mean model, and every feature the mean model omits arrives as dispersion.
A trend that is not linear, a break that is not modelled, or seasonality that is
not stable will all inflate phi without any of the series being overdispersed in
the sense the claim needs.

COMPUTATION. Compute phi over the DERIVED grid of section 2.4, printing the grid
shape, every cell, and the winning cell. Report `phi_min_grid`, `phi_max_grid` and
the median. Recompute `H_realised = 18.132 / phi` at `phi_min_grid`.

FALSIFICATION.
- OVERTURNED if `phi_min_grid <= 18.132`, because some defensible specification
  then places the series inside the floor's allowance and the failure is a
  specification choice rather than a property of the series.
- WEAKENED if `phi_min_grid < 50`.

CONTROL-FALSE. SYN-THIN at phi close to 1: the width floor fails there for count
reasons and not dispersion reasons, so the claim "the failure is entirely
dispersion" is false by construction. Required: OVERTURNED.

CONTROL-TRUE. SYN-NB(280) with fat counts: the floor fails, the counts pass by
orders of magnitude, and `phi_min_grid` stays above 18.132. Required: SURVIVES.

---

**M15. Target C15: the dispersion is not a pandemic artefact.**

CONFOUND. The pre segment 2009 to 2015 is not pandemic-affected but it is the
steepest part of the post-crisis possession decline, and a mis-specified trend
inflates phi exactly as an unmodelled shock does. Showing that phi is high in a
window with no pandemic does not show that phi is high for reasons other than
model mis-specification.

COMPUTATION. Re-estimate pre-segment phi over 2009Q1 to 2015Q4 under three mean
models: (i) linear trend plus quarter dummies, as registered; (ii) quadratic
trend plus quarter dummies; (iii) year fixed effects plus quarter dummies. Repeat
for the post segment excluding 2020 and 2021. Print n, df and phi for each of the
six fits and for each book.

FALSIFICATION.
- OVERTURNED if pre-segment phi falls to at or below 18.132 under any of the three
  mean models, because the excess would then be trend mis-specification and the
  pandemic argument would be answering the wrong objection.
- WEAKENED if pre-segment phi falls below 50 under any of the three.

CONTROL-FALSE. A series with a strong deterministic non-linear trend and pure
Poisson noise around it: phi is large under a linear trend and close to 1 under
year fixed effects. Required: OVERTURNED.

CONTROL-TRUE. SYN-NB(150) over the pre-segment span: phi stays high under all
three mean models. Required: SURVIVES.

---

**M16. Target C16: no registered variant rescues the comparison.**

CONFOUND. The four variants are a hand-written list, and protocol v2 makes
hand-written candidate lists inadmissible where a least-favourable or
best-available cut is reported. "No variant rescues it" is a best-available claim
over a space of four when the pipeline varies more than four things.

COMPUTATION. Enumerate the candidate space programmatically from the dimensions
the pipeline actually varies, discovered by reading the implementation's own
parameters rather than by writing them out. At registration the dimensions known
to exist are: pre end year in the set of complete years from 2011 to 2015; post
base year in {2018, 2019, 2020, 2021, 2022} subject to the register's rule that no
endpoint year may be 2016, 2017, 2020 or 2021; terminal year in {2024, 2025};
arrears convention in {four-quarter mean, year end}; phi specification over the
section 2.4 grid. For every cell compute SE, the three floors and the informative
flag. Report the count of informative cells and the cell with the smallest SE,
with its counts printed beside it, labelled non-adjudicating.

FALSIFICATION.
- OVERTURNED if any cell in the derived space is informative, that is passes all
  three floors, since "no variant rescues the comparison" would then be true of
  the four listed and false of the space. Finding such a cell does NOT license
  reporting its `rho_stable`; it licenses only the statement that the closed grid
  was too small.
- WEAKENED if the minimum SE over the derived space is below 0.40 while the
  registered four all exceed 0.78.

CONTROL-FALSE. A synthetic panel identical to the real one except that one
non-registered window pair carries phi close to 1, so exactly one derived cell is
informative. Required: OVERTURNED.

CONTROL-TRUE. SYN-NB(280) across the whole span, where no cell in the derived
space is informative. Required: SURVIVES.

---

**M17. Target C17: the verdict is UNDERPOWERED at step 1, under both dispersion specifications.**

CONFOUND. Order of operations. If the ladder ran before the floor, the primary
variant's lower bound of 0.775 would return COLLAPSES, and the paper's central
"neither reading is licensed" position depends entirely on the floor being
evaluated first. The ordering must be shown to have been registered in advance
rather than selected.

COMPUTATION.
1. Re-run the registered decision rule from the recomputed inputs of M12 and M14
   under both dispersion specifications, printing the step that produced the
   verdict and every downgrade considered.
2. Verify from `RESTRICTION-TEST-REGISTER.md` that step 1 is the power floor and
   that the ordering is described as binding.
3. Record the filesystem modification times of `attacks/RESTRICTION-TEST-REGISTER.md`
   and `attacks/v2r3_restriction.json` and report whether the register predates
   the results object. No git operation is used or permitted for this check.

FALSIFICATION.
- OVERTURNED if, under either dispersion specification, the primary variant
  passes all three floors, since the verdict is then not UNDERPOWERED.
- OVERTURNED if the register text does not place the power floor at step 1.
- WEAKENED if the register file's modification time is later than the results
  object's, since the pre-registration of the ordering would then be
  unevidenced on this workspace's own record.

CONTROL-FALSE. SYN-FAT at phi close to 1, where all three floors pass and the
verdict is SURVIVES. Required: OVERTURNED.

CONTROL-TRUE. SYN-C1, whose truth is favourable and whose width floor fails.
Required: SURVIVES.

---

### Part D. What the procedure is demonstrably capable of

---

**M18. Target C18: the procedure returns COLLAPSES when the contrast is false by construction.**

CONFOUND. Seed dependence. A control that passes at SEED 0 and nowhere else is a
coincidence dressed as a warrant.

COMPUTATION. Regenerate SYN-A at seeds 0 to 20 inclusive and run the whole
procedure unchanged on each. Record the verdict, `rho_full`, `rho_stable` and the
lower bound at every seed. Separately, run the noiseless audit and compare
`rho_full`, `rho_pre`, `rho_post`, `rho_bridge` and `rho_stable` against the
register's stated construction values.

FALSIFICATION.
- OVERTURNED if COLLAPSES is returned in fewer than 19 of the 21 seeds.
- OVERTURNED if the noiseless audit's maximum absolute relative difference against
  the register's stated values exceeds 1 per cent.
- WEAKENED if COLLAPSES is returned in 19 or 20 of 21.

CONTROL-FALSE. SYN-B, where the contrast is true by construction, run through the
same path. Required: OVERTURNED, that is the procedure must NOT return COLLAPSES;
if it does, the COLLAPSES verdict is unconditional and C18 carries no information.

CONTROL-TRUE. SYN-A itself at the 21 seeds. Required: SURVIVES.

---

**M19. Target C19: the procedure returns SURVIVES when the contrast is true by construction.**

CONFOUND. The mirror of M18, and the direction in which the procedure is most
likely to be broken, since a procedure that is conservative by construction can
fail to return SURVIVES on any real or constructed case.

COMPUTATION. Regenerate SYN-B at seeds 0 to 20 and run the procedure unchanged.
Record the verdict, `rho_stable`, the interval and the minimum segment contrast at
every seed. Report the proportion of seeds at which the lower bound clears 2.20.

FALSIFICATION.
- OVERTURNED if SURVIVES is returned in fewer than 19 of 21 seeds.
- OVERTURNED if the noiseless audit's `rho_stable` differs from the register's
  stated 2.775 by more than 1 per cent.
- WEAKENED if SURVIVES is returned in 19 or 20 of 21.

CONTROL-FALSE. SYN-A at the 21 seeds. Required: OVERTURNED, that is the procedure
must NOT return SURVIVES on a panel whose true contrast is 1.000.

CONTROL-TRUE. SYN-B at the 21 seeds. Required: SURVIVES.

---

**M20. Target C20: the power floor overrides a favourable truth, at the width floor in C1 and the event floor in C2.**

CONFOUND. Floor attribution. If C1 fails the event floor as well as the width
floor, it does not isolate the width floor and the claim that the two controls
exercise two different floors is false.

COMPUTATION. Regenerate SYN-C1 and SYN-C2 at seeds 0 to 20, run the procedure
unchanged, and record for each seed the verdict, the full `failing_floors` list,
the minimum possession cell, the minimum arrears cell and the SE. Report the
proportion of seeds where `failing_floors` for C1 is exactly {width} and for C2
contains {event}.

FALSIFICATION.
- OVERTURNED if either control returns SURVIVES or WEAKENED at any of the 21
  seeds.
- OVERTURNED if C1's `failing_floors` contains the event floor at more than 2 of
  the 21 seeds, since C1 would not then isolate the width floor.
- OVERTURNED if C2's `failing_floors` does not contain the event floor at 19 or
  more of the 21 seeds.

CONTROL-FALSE. SYN-B unthinned, whose truth is the same 2.775 and which must NOT
return UNDERPOWERED. Required: OVERTURNED, demonstrating that UNDERPOWERED is
driven by the thinning and not by the construction.

CONTROL-TRUE. SYN-C1 and SYN-C2 at the 21 seeds. Required: SURVIVES.

---

**M21. Target C21: a documented perimeter move acting alone manufactures a headline of the size and direction predicted.**

CONFOUND. Two, and this is the paper's showpiece so both must be closed.
First, provenance: "the size and direction the original specification predicted"
requires the prior range 2.6 to 3.9 to exist in a document that predates the
attack registers. Second, tuning: control A has free parameters (the second-charge
stock, its intensity, the relabelling quarter), and if only the chosen cell lands
inside the prior range then the demonstration was fitted to its own conclusion.

DISCLOSURE. A documentary string search run while scoping this register found
"2.6 to 3.9" and "between 2.6 and 3.9" in `attacks/ATTACK-REGISTER-R2.md` line 53,
`attacks/RESTRICTION-TEST-REGISTER.md` lines 20 and 431 and
`attacks/V2-RESTRICTION-RUN.md` line 71, each attributing the range to `SPEC.md`,
and did not find it, or any numeric magnitude prior, in `SPEC.md`. The ANALYST
runs the check below regardless and reports what it finds; the ADVERSARY records
the expectation that it fires.

COMPUTATION.
1. Search `SPEC.md` and `STAGE0.md`, the two documents that predate every attack
   register, for a disclosed magnitude prior on rho, under patterns for numeric
   ranges and for the words "prior", "expect", "predict" and "disclosed". Report
   every hit with its line.
2. Sweep control A over a derived parameter grid: second-charge arrears stock at
   2009Q1 in {20,000, 40,000, 80,000, 160,000}; second-charge intensity in
   {0.002, 0.004, 0.008, 0.016, 0.032}; relabelling quarter in {2016Q1, 2016Q2,
   2016Q3}; sixty cells. For each, compute `rho_full` and `rho_stable` and record
   whether `rho_full` lies inside 2.6 to 3.9.
3. Reverse the direction: repeat the sweep with the moved segment set to HIGH
   intensity, 0.10, relative to the receiving book, and record the sign of
   `ln rho_full`.

FALSIFICATION.
- OVERTURNED if no disclosed magnitude prior is found in `SPEC.md` or
  `STAGE0.md`, because C21's phrase "the prior the original specification
  disclosed" would then describe a document that does not contain it. The claim
  must be restated as a prior disclosed in the round-two attack register, which is
  a weaker provenance and must be labelled as such.
- OVERTURNED if fewer than 15 of the 60 grid cells return `rho_full` inside 2.6 to
  3.9, since the registered cell would then be a tuned one.
- OVERTURNED if `rho_full` exceeds 1.00 in the high-intensity reversal, since the
  direction argument would not hold.
- WEAKENED if between 15 and 30 of the 60 cells land inside the range.

CONTROL-FALSE. A parameter grid in which only the single registered cell lands
inside 2.6 to 3.9 and all 59 others fall outside. Required: OVERTURNED.

CONTROL-TRUE. A parameter grid built so that at least 45 of 60 cells land inside
the range for structural reasons. Required: SURVIVES.

---

### Part E. What is and is not licensed on MLAR

---

**M22. Target C22 AS RESTATED: the interval on rho_stable does not separate 1.50 from 2.20.**

CONFOUND. That "not licensed" is a normative assertion with no computation behind
it, and that the interval's width is inherited entirely from the phi choice that
M12 attacks.

COMPUTATION. Recompute the governing 95 per cent interval on `rho_stable` under
each of: the registered phi; `phi_annual` from M12; the block-bootstrap variance
from M12; `phi_min_grid` from M14. For each, compute the bound ratio and record
whether the interval contains both 1.50 and 2.20.

FALSIFICATION.
- OVERTURNED if the bound ratio is at or below 2.20 under any of the four, because
  the interval would then separate the ladder's own thresholds and reporting the
  point estimate with its interval would be licensed.
- WEAKENED if the interval ceases to contain 1.50 under any of the four while the
  bound ratio stays above 2.20.

CONTROL-FALSE. SYN-B, whose interval is about 2.37 to 3.25 and whose bound ratio
is below 2.20. Required: OVERTURNED.

CONTROL-TRUE. SYN-C1, whose interval fails the width floor. Required: SURVIVES.

---

**M23. Target C23: withdrawal is equally not licensed, because the three-part reclassification finding did not fire.**

CONFOUND. Condition (iii) alone. Conditions (i) and (ii) are satisfied on the real
panel by the recorded band and by `rho_full = 5.6965`, and the finding fails only
because the bridge lower bound is 0.733 rather than above 1.00. That lower bound
is a function of the imported phi that M11 attacks. C23 and C11 stand or fall
together and the coupling is registered here so it cannot be dissolved later.

COMPUTATION. Evaluate the three registered conditions explicitly under each of the
dispersion choices enumerated at M11: (i) the band at step 3; (ii) `rho_full >=
2.20`; (iii) `rho_bridge >= 1.80` with a 95 per cent lower bound above 1.00. Print
each condition's truth value under each dispersion choice. Also report
`min(rho_pre, rho_post)` and whether it exceeds 1.20, since C23's second limb
rests on the two segments carrying contrasts inconsistent with the whole contrast
living in the bridge.

FALSIFICATION.
- OVERTURNED if all three conditions hold under any dispersion choice at M11,
  because withdrawal as a measurement artefact would then be licensed and the
  paper's "neither reading" framing collapses to one reading.
- OVERTURNED if `min(rho_pre, rho_post) < 1.20`, because C23's second limb would
  then fail on its own terms and the segments would not corroborate.
- WEAKENED if condition (iii) holds under `phi_bridge` but not under the
  registered phi.

CONTROL-FALSE. A synthetic panel in which the entire contrast is placed inside the
bridge, with `rho_pre = rho_post = 1.000`, `rho_full = 5.70`, `rho_bridge = 5.70`
and cells fat enough for a tight bridge interval. All three conditions fire.
Required: OVERTURNED.

CONTROL-TRUE. SYN-A, where `rho_bridge = 2.99` but the panel is dispersed at
SYN-NB(280) so the bridge interval spans 1.00. Required: SURVIVES.

---

**M24. Target C24 AS RESTATED: the conjunction of C17, C22 and C23 holds and entails the quoted sentence.**

CONFOUND. That an unfalsifiable sentence ("the single licensed sentence") is being
carried into the abstract on the strength of three claims that are individually
attackable, and that the failure of any one of them would leave the sentence
standing in the manuscript.

COMPUTATION. Read the verdicts returned by M17, M22 and M23 and compute their
conjunction. Then run the entailment check mechanically: the quoted sentence
asserts non-separability of the contrast from the documented 2016 move; verify
that the results object contains, for the primary variant, both a failing width
floor and a bridge interval spanning 1.00, which are the two facts the sentence
rests on.

FALSIFICATION.
- OVERTURNED if any of M17, M22 or M23 returns OVERTURNED.
- OVERTURNED if the word "single" survives in the manuscript at G3, since no
  computation supports it and the register requires it struck.
- WEAKENED if any of the three returns WEAKENED.

CONTROL-FALSE. A results object in which the width floor passes. Required:
OVERTURNED.

CONTROL-TRUE. The results object as recorded, with all three limbs holding.
Required: SURVIVES.

---

**M25. Target C25: the undocumented break scan fires in 9 of 45 candidate quarters.**

CONFOUND. Multiple testing under serial correlation. Forty-five tests at a nominal
95 per cent level give about 2.25 expected firings under a strict null, and a
series with phi in the hundreds and strong serial dependence will produce many
more. Nine firings may be exactly what the null predicts, in which case the scan
is detecting its own noise and the claim describes nothing.

COMPUTATION.
1. Re-run the 45-quarter scan and reproduce the firing set and the maximum at
   2015Q4.
2. Build a null distribution: fit the registered mean model per book, take the
   residuals, and resample them with a moving-block bootstrap of block length 4
   quarters, 2,000 replications, SEED 0, preserving the two books' contemporaneous
   pairing so cross-book correlation is retained. Reconstruct synthetic series,
   re-run the full 45-quarter scan on each replication, and record the number of
   firings and the maximum absolute difference.
3. Report the observed count of 9 against the null distribution's 50th, 95th and
   99th percentiles, and the observed maximum of 0.41044 against the null
   distribution of maxima.

FALSIFICATION.
- OVERTURNED if the observed firing count of 9 lies at or below the 95th
  percentile of the null distribution of firing counts, because the scan would
  then be uninformative and C25 must be restated as a null result.
- OVERTURNED if the observed maximum absolute difference lies at or below the 95th
  percentile of the null distribution of maxima, since the 2015Q4 break would then
  not be distinguishable from noise and the C28 comparison it feeds would be
  built on a non-finding.
- WEAKENED if the firing count clears the 95th percentile but the maximum does
  not.

CONTROL-FALSE. SYN-A0 with SYN-NB(280) dispersion and no breaks planted anywhere:
the scan's firings must fall inside the null. Required: OVERTURNED.

CONTROL-TRUE. SYN-A0 with nine differential shifts of 0.5 log points planted at
nine of the 45 candidate quarters: the observed count must clear the null 95th
percentile. Required: SURVIVES.

---

### Part F. The generalised procedure (NEW)

---

**M26. Target C26 AS RESTATED: one module, no series-specific branch, all five states reachable, controls passing on both panels.**

CONFOUND. That "runs unchanged" is asserted rather than enforced, and that a
five-state enumeration is claimed while only four states have ever been returned.
An unreachable state is not a state, and UNDECIDABLE has never been returned by
anything in this workspace.

COMPUTATION.
1. Compute the sha256 of the procedure module before the MLAR run and after the
   second-series run and compare. Record both digests in the results object.
2. Grep the module source, excluding docstrings and comments, for the
   case-insensitive tokens `mlar`, `fca`, `cbi`, `ireland`, `irish`, `second
   charge`, `1.7`, and report the count of matches in executable lines.
3. Reachability: construct one input per terminal state and run the module on
   each. For UNDECIDABLE, feed a panel whose pre segment has no complete year
   before the first documented move, which is the failure mode section 3.4 prices
   for the Irish series. Record which of the five states is returned in each case.
4. Run the four controls on both panels through the same module and record eight
   verdicts.
5. Confirm the returned state on each real panel lies in the five-element set.

FALSIFICATION.
- OVERTURNED if the module's sha256 differs between the two runs.
- OVERTURNED if the executable-line token grep returns a count above zero.
- OVERTURNED if any of the five terminal states is unreachable by any constructed
  input, UNDECIDABLE included.
- OVERTURNED if any of the eight control verdicts fails.
- WEAKENED if the module requires a series-specific configuration file whose
  content goes beyond the four inputs the SPEC names (panel, chronology, two ladder
  thresholds, three floors).

CONTROL-FALSE. A copy of the module with one deliberate `if series == "mlar"`
branch inserted in an executable line. Required: OVERTURNED.

CONTROL-TRUE. The module with that branch removed and both panels run through it.
Required: SURVIVES.

---

**M27. Target C27 AS RESTATED: H_screen agrees with the realised width-floor outcome. THE ATTACK ON THE PAPER'S TRANSPORTABLE CONTRIBUTION.**

CONFOUND. Circularity. As the DESIGNER wrote C27, `H = phi_max/phi` with `phi_max`
defined as the largest phi the observed cell counts can carry and still meet the
width floor, `H >= 1` and "the width floor passes" are the same inequality, and no
data could ever make them disagree. Section 3 of this register restates the claim
so that the screening statistic is computed from inputs the width floor does not
use. The attack tests the restatement and can return OVERTURNED.

COMPUTATION.
1. Implement `H_screen` exactly as section 2.5 defines it, as a function whose
   argument list is the published quarterly count series and nothing else.
   Verify mechanically that its signature contains no segment endpoint, no
   documentation object and no second-book argument.
2. For every series in the demonstration set (MLAR regulated, MLAR non-regulated,
   the Irish numerator series by book) compute `H_screen` and the predicted
   width-floor outcome, `pass` if `H_screen >= 1` and `fail` otherwise.
3. For the same series compute the REALISED width-floor outcome from the full
   procedure after segmentation.
4. Build the two-by-two agreement table and report the count of disagreements.
5. Comparability probe, required by SPEC section 8 risk 6. Build two pairs.
   Pair COMP: two series identical in relative count profile and in true
   dispersion but at different periodicities, one quarterly and one monthly
   aggregated to quarterly. Pair NONCOMP: two series with the same true dispersion
   where one carries strong deterministic seasonality that the screening fit
   models and the other does not. Report `H_screen` for all four.

FALSIFICATION.
- OVERTURNED if `H_screen` and the realised outcome disagree on 2 or more series
  in the demonstration set.
- OVERTURNED if `H_screen`'s implemented signature accepts any segmentation or
  documentation argument, since the prediction would then be the identity again
  and the attack would be inert.
- OVERTURNED if `H_screen` differs by more than 25 per cent across pair COMP,
  since H would not then be comparable across periodicities and the screening
  panel could not be read as one distribution.
- WEAKENED if there is exactly 1 disagreement in the demonstration set.

CONTROL-FALSE. A constructed series whose published counts are large at the start
and end of the record but tiny in the four adjudicating endpoint years, so that
`H_screen >= 1` while the realised width floor fails. The attack must record the
disagreement. Required: OVERTURNED.

CONTROL-TRUE. A constructed series with a flat count profile and constant
dispersion, where the endpoint-year cells are representative of the whole series,
so screening and realised outcomes agree. Required: SURVIVES.

---

**M28. Target C28, SECOND CLAUSE ONLY: the two segmentation rules produce different verdicts.**

CONFOUND. That the whole content of C28 is two adjacent quarters differing, which
is arithmetic, and that the interesting half, different verdicts, is very likely
false: a one-quarter shift in the pre segment boundary will not move phi, will not
move the counts by an order of magnitude, and will therefore return UNDERPOWERED
either way.

COMPUTATION. Run the full procedure twice on each of the two real panels.
Run 1, documentation-first: windows as registered, pre ending at the last complete
year before the documented quarter.
Run 2, break-search: pre segment ending at the last complete year before the
quarter with the largest absolute differential shift inside the candidate set, and
the post segment beginning six quarters after it, mirroring the buffer rule.
Report both segmentations, both sets of segment contrasts, both SEs and both
terminal verdicts, on MLAR and on the Irish panel.

FALSIFICATION.
- OVERTURNED if the two rules return the same terminal verdict on BOTH panels,
  because the non-equivalence would then be a difference of dates with no
  consequence, and the manuscript may claim only that the dates differ.
- WEAKENED if they return the same verdict on one panel and differ on the other,
  in which case the claim holds only on the series where it holds and must be
  stated that way.

CONTROL-FALSE. A constructed panel where the documented date and the largest
data-driven break fall in the same quarter, so the two rules give identical
segmentations. Required: OVERTURNED.

CONTROL-TRUE. A constructed panel where the documented date and the largest break
are 8 quarters apart, with the contrast concentrated between them, so the two
rules return different verdicts. Required: SURVIVES.

---

**M29. Target C29: the width floor, not the event or denominator floor, is the binding constraint.**

CONFOUND. Selection of the screening panel. Every series currently listed is a
national or near-national aggregate with large counts, and the claim that the
width floor always binds first is a property of that selection rather than of
published administrative statistics. The MoJ court-level file is published at
court grain, where cells are small, and a panel that excludes small-cell series
cannot test the claim at all.

COMPUTATION. For every series in the demonstration and screening sets compute the
three floor outcomes at a common decision width of 0.20. Extend the screening set
downward in grain wherever the publisher publishes a finer grain: MoJ England and
Wales at court grain as well as national, CGPJ at TSJ grain as well as national,
CBI by Format (PDH, BTL) as well as by Entity Group. Build the cross-tabulation of
{event floor passes, fails} against {width floor passes, fails}. Report the count
in each of the four cells.

FALSIFICATION.
- OVERTURNED if the cell {event floor fails, width floor passes} has a count of 1
  or more, since C29 asserts it is empty.
- OVERTURNED if the count of series where the width floor is the sole failing
  floor is below half the count of series failing any floor.
- WEAKENED if the finer-grain extension is not run, since the claim would then be
  untested at the grain where it is most likely to fail.

CONTROL-FALSE. The screening set augmented with SYN-THIN, which fails the event
floor while passing the width floor. Required: OVERTURNED.

CONTROL-TRUE. A screening set of fat, highly dispersed series only. Required:
SURVIVES.

---

### Part G. The second full application (NEW)

---

**M30. Target C30: the CBI series admits the same estimand.**

CONFOUND. That the Irish table is forced into the MLAR shape. The estimand needs a
count numerator and a count denominator, per book, at annual grain, at four
endpoint years, reconciling to a published total. The CBI file carries `Entity
Group` in {Banks, Non-Banks} crossed with `Format` in {PDH, BTL}, seven observation
types and a documented partial vintage at 2026Q1 with the Banks PDH block absent,
so the two-book split is a four-cell split that must be collapsed, and the
collapse is a modelling choice that can create the very perimeter it is supposed to
measure.

COMPUTATION.
1. Assemble the panel: numerator from the `Repossessions` category rows
   `properties repossessed on foot of an order` plus
   `properties voluntarily surrendered/abandoned`; denominator from the `Arrears`
   category row `Total mortgage accounts in arrears`; books from `Entity Group`;
   summed over `Format` unless PDH alone is registered as the estimand's scope,
   which the ANALYST fixes at G1 and prints.
2. Reconciliation: for every reporting date and every row used, check that the sum
   over `Entity Group` and `Format` equals the published total where a total row
   exists, to 0.5 per cent. Report the share of reconciling cells.
3. Completeness: report cell presence for every candidate endpoint year for both
   books and both items, and identify the years affected by the documented
   phase-in and by the 2026Q1 partial vintage.
4. Confirm the numerator is a flow and the denominator a stock, matching the MLAR
   estimand, and print the check.

FALSIFICATION.
- OVERTURNED if the reconciliation fails on more than 5 per cent of reporting-date
  by row cells.
- OVERTURNED if the numerator or the denominator is missing for either book in any
  year that a defensible segmentation would use as an endpoint. Section 3.3's
  panel-failure branch then fires and the second application is deleted rather
  than weakened.
- OVERTURNED if the numerator turns out to be a stock rather than a flow, since
  the estimand would not be the same one.
- WEAKENED if the estimand can be formed only after collapsing `Format`, and the
  collapse changes `rho_full` by more than 20 per cent against the PDH-only
  version.

CONTROL-FALSE. A synthetic two-book panel with a third, unpublished book absorbing
10 per cent of both items, so the books cannot be reconciled to the published
total. Required: OVERTURNED.

CONTROL-TRUE. A synthetic two-book panel that reconciles exactly at every date.
Required: SURVIVES.

---

**M31. Target C31: the publisher's own documentation dates the contaminating moves to a quarter.**

CONFOUND. Date laundering. The most likely failure is that a commentary gives a
year, or a vague "during 2019", and the quarter is supplied by the analyst from the
data, which is precisely the move the procedure forbids and the reason section 3.3
exists.

COMPUTATION. Every chronology entry must carry: publication title; publication
date; page number; a verbatim quotation of at most 15 words; and the assigned
quarter. Then run the mechanical check: the quotation itself must contain a token
matching `Q[1-4] ?20\d\d`, `20\d\d ?Q[1-4]`, or a month name plus year that maps to
exactly one quarter. Classify each entry as SEGMENTATION-CRITICAL if the pre, bridge
or post boundary depends on it, and PERIPHERAL otherwise. Report the pass rate
separately for the two classes. Additionally, record for each entry whether the
quarter was assigned before or after any data inspection, by requiring the
chronology file to be written and its sha256 recorded before the Irish panel is
loaded.

FALSIFICATION.
- OVERTURNED if any SEGMENTATION-CRITICAL entry fails the quoted-token check.
- OVERTURNED if the chronology file's sha256 is not recorded before the panel is
  loaded, since the dates could then have been read off the data.
- WEAKENED if more than 30 per cent of PERIPHERAL entries fail the token check.

CONTROL-FALSE. A chronology in which the segmentation-critical entry quotes only
"in 2019". Required: OVERTURNED.

CONTROL-TRUE. A chronology in which every segmentation-critical entry quotes an
explicit quarter, for example "from Q3 2019". Required: SURVIVES.

---

**M32. Target C32 AS RESTATED: controls pass, run not void, procedure completes, verdict deterministic.**

CONFOUND. That "returns a terminal state" is guaranteed by the return type and the
claim as written cannot fail. The restatement puts the weight on the four things
that can fail.

COMPUTATION. Run the procedure on the Irish panel and record: the four control
verdicts on the Irish code path; the tiling residual; whether the call completed
without raising; and the verdict from two successive runs at SEED 0. Print the
verdict, the segment contrasts, the bridge, the tiling residual, phi, the three
floors and the eight cell counts.

FALSIFICATION.
- OVERTURNED if any of the four controls fails on the Irish code path.
- OVERTURNED if the tiling residual exceeds 1e-9, which voids the run.
- OVERTURNED if the procedure raises, returns null, or returns a state outside the
  five-element set.
- OVERTURNED if two successive runs at SEED 0 return different verdicts.
- No condition is registered on WHICH state is returned, as the DESIGNER
  requested, and none may be added later.

CONTROL-FALSE. The Irish panel with its tiling deliberately broken by computing
`rho_full` on a different `Format` scope from the segments. Required: OVERTURNED.

CONTROL-TRUE. The Irish panel run twice at SEED 0 with all four controls passing.
Required: SURVIVES.

---

**M33. Target C33: at least one series exercises a terminal state MLAR does not.**

CONFOUND. Softening. The temptation, once both real series return UNDERPOWERED, is
to count a different failing floor, or a different reason string, as a different
terminal state. The claim is about the five-element enumeration and nothing else.

COMPUTATION. Collect the terminal state returned by each series in the
demonstration set: MLAR regulated versus non-regulated; the Irish Banks versus
Non-Banks panel; and any further real series the demonstration set contains.
Compute the cardinality of the set of distinct states. Report the states and, for
each, the reason string, separately and without merging them.

FALSIFICATION.
- OVERTURNED if the cardinality of the set of distinct terminal states across the
  real demonstration set is 1.
- OVERTURNED if the cardinality is claimed to exceed 1 on the basis of differing
  failing floors, differing reason strings or differing phi, rather than differing
  members of the five-element enumeration.
- The claim must be reported as failed rather than engineered around, per the
  SPEC's own instruction, and no series may be added to the demonstration set after
  its state is known.

CONTROL-FALSE. A demonstration set of two real series both returning UNDERPOWERED,
with differing failing floors. Required: OVERTURNED, since differing floors are not
differing states.

CONTROL-TRUE. A demonstration set containing one series returning UNDERPOWERED and
one constructed series returning SURVIVES. Required: SURVIVES.

---

### Part H. The screening panel (NEW)

---

**M34. Target C34: overdispersion far above Poisson as a rule, not as an exception.**

CONFOUND. That the panel-wide phi is measuring model mis-specification rather than
dispersion, exactly as at M14 and M15, and that reporting the maximum-over-books or
the registered specification stacks the deck. A claim about published series in
general must survive the most favourable defensible specification for each series,
not the least.

COMPUTATION. For every series in the screening panel compute phi over the derived
grid of section 2.4 and report `phi_min_grid` per series, with the winning cell
printed. Compute `H_screen` per series at `phi_min_grid`. Report the panel median
and quartiles of `phi_min_grid`, and the count and share of series with
`H_screen < 1`. Report the same quantities at `phi_max_grid` for contrast, clearly
labelled.

FALSIFICATION.
- OVERTURNED if the panel median of `phi_min_grid` is below 5, since "far above
  Poisson as a rule" would then be false at the specification most favourable to
  the series.
- OVERTURNED if fewer than half the screening series have `H_screen < 1` at
  `phi_min_grid`, since interval-based readings would then not be systematically
  overconfident.
- WEAKENED if the panel median of `phi_min_grid` is below 18.132.

CONTROL-FALSE. A screening panel of ten simulated pure-Poisson series with
realistic trends and seasonality. Required: OVERTURNED.

CONTROL-TRUE. A screening panel of ten SYN-NB(100) series. Required: SURVIVES.

---

**M35. Target C35: MLAR's dispersion is not an outlier within the panel.**

CONFOUND. Panel composition. With five publishers and a handful of series, one
choice about which series to include decides whether MLAR is typical, and the
claim is two-sided by the DESIGNER's own instruction so the attack must be capable
of returning both answers.

COMPUTATION. Compute `phi_min_grid` and `H_screen` for every screening series.
Report MLAR's rank on each, the panel median, Q1, Q3 and the interquartile range.
Test whether MLAR's `H_screen` lies inside `[Q1 - 1.5 IQR, Q3 + 1.5 IQR]` and
whether it is the panel minimum or maximum. Repeat under a leave-one-publisher-out
resampling, five panels, and report the rank in each.

FALSIFICATION.
- OVERTURNED if MLAR's `H_screen` is the minimum or the maximum of the panel.
- OVERTURNED if MLAR's `H_screen` lies outside `[Q1 - 1.5 IQR, Q3 + 1.5 IQR]`.
- WEAKENED if MLAR's rank changes by more than two positions under any
  leave-one-publisher-out panel.
- The outcome is reported either way, and if MLAR is an outlier the manuscript
  weakens the generality claim rather than dropping the test.

CONTROL-FALSE. MLAR inserted into a panel of nine pure-Poisson series, where it is
the maximum by construction. Required: OVERTURNED.

CONTROL-TRUE. MLAR inserted into a panel of nine SYN-NB series with dispersion
drawn from 100 to 500, where it sits mid-distribution. Required: SURVIVES.

---

### Part I. Reflexive claims about the certification chain (NEW)

---

**M36. Target C36: R2-A3 was recorded admissible while its two-sided control had failed, which protocol v2 section 2 does not permit.**

CONFOUND. The normative clause. C36 has two limbs: a recorded fact, and an
assertion that protocol v2 section 2 forbids it. The second limb is the one the
paper's reflexive contribution rests on, and it may be false. Protocol v2 section 2
requires a case in which the claim is FALSE, on which the attack must return
OVERTURNED. It does not, in its text, require a case in which the claim is TRUE.
If the protocol does not require a claim-TRUE control, then a failed claim-TRUE
control is a breach of R2-A3's own register, if R2-A3 registered one, and not of
protocol v2, and C36 must be restated accordingly. A paper that mis-states its own
governing protocol in a section about protocol failures is worse off than one that
omits the section.

DISCLOSURE. A documentary reading of `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`
section 2 while scoping this register found a requirement for a claim-FALSE control
and no requirement for a claim-TRUE control. The ANALYST runs the check below
regardless and reports what it finds; the ADVERSARY records the expectation that
it fires.

COMPUTATION.
1. Read `attacks/v2r2_results.json` and record R2-A3's `controls.control_true`
   verdict and `fires` flag, and its `admissible` flag, verbatim.
2. Search `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` for any requirement that a
   control built so the claim is TRUE must return SURVIVES. Report every matching
   sentence, or the absence of one.
3. Search `attacks/ATTACK-REGISTER-R2.md` for R2-A3's own registered controls and
   determine whether a claim-TRUE control was registered there and what it
   required.
4. Classify the breach: PROTOCOL if condition 2 finds a requirement; REGISTER if
   condition 2 finds none and condition 3 does; NEITHER if both find none.

FALSIFICATION.
- OVERTURNED if the classification is NEITHER, since there would then be no rule
  to have broken.
- OVERTURNED if the recorded flags do not match the claim: that is, if
  `control_true.verdict` is not OVERTURNED, or `fires` is not false, or
  `admissible` is not true.
- WEAKENED if the classification is REGISTER rather than PROTOCOL, in which case
  the manuscript must say that R2-A3 breached its own register and that protocol
  v2 as written does not require a two-sided control, and the paper's reflexive
  contribution becomes a proposal to amend the protocol rather than a finding that
  it was violated.

CONTROL-FALSE. A synthetic protocol text containing no control requirement of any
kind, paired with a synthetic results object recording a failed claim-TRUE control
and admissibility true. Required: OVERTURNED, classification NEITHER.

CONTROL-TRUE. A synthetic protocol text containing an explicit sentence requiring
a claim-TRUE control to return SURVIVES, paired with the same results object.
Required: SURVIVES, classification PROTOCOL.

---

**M37. Target C37: a positive control can be registered with the confound running in the wrong direction and still pass.**

CONFOUND. That the general claim, "control direction is a distinct and checkable
failure mode", is being carried by three recorded numbers rather than by a
mechanism. If the sign of the manufactured headline is not in fact governed by the
relabelled segment's intensity relative to the receiving book, then "direction" is
not the diagnosis and the reflexive contribution is a story about three numbers.

COMPUTATION.
1. Verify the recorded headlines from the adjudicated object:
   `R2A3_control_false_literal_rho_headline`,
   `R2A3_control_false_mirror_rho_headline`, and control A's `rho_full`.
2. Verify from `attacks/ATTACK-REGISTER-R2.md` that R2-A3's register claims its
   literal claim-FALSE control produces an apparent confirmation, and quote at most
   15 words of the sentence that does so.
3. Establish the mechanism: sweep the intensity of the relabelled segment relative
   to the receiving book over the ratio grid {0.05, 0.1, 0.2, 0.5, 0.8, 1.0, 1.25,
   2, 5, 10, 20}, holding the moved stock and the relabelling quarter at their
   registered values, and record `ln rho_full` at each. Locate the ratio at which
   `ln rho_full` crosses zero by linear interpolation in log ratio.
4. Repeat the sweep varying the moved STOCK over {10,000, 40,000, 80,000, 160,000}
   at a fixed intensity ratio of 1.0, to test whether stock size rather than
   intensity governs the sign.

FALSIFICATION.
- OVERTURNED if the zero crossing of `ln rho_full` in the intensity sweep is
  further than 0.02 in the ratio from 1.00, since direction would then not be the
  mechanism.
- OVERTURNED if `ln rho_full` changes sign anywhere in the stock sweep at a fixed
  intensity ratio of 1.00, since stock size would then govern the sign and the
  direction framing would be wrong.
- OVERTURNED if R2-A3's register does not contain the apparent-confirmation
  sentence, since C37's characterisation of what was registered would be false.
- WEAKENED if the crossing lies between 0.02 and 0.10 in the ratio from 1.00.

CONTROL-FALSE. A construction in which the sign of the manufactured headline is
driven by the moved stock size and is invariant to the intensity ratio. Required:
OVERTURNED.

CONTROL-TRUE. The registered control A construction swept over intensity, where
the crossing sits at a ratio of 1.00. Required: SURVIVES.

---

## 5. Attack-level admissibility table

Filled by the ANALYST at G2b. No claim verdict is admissible until its row shows
OVERTURNED in the first column and SURVIVES in the second.

| attack | claim | CONTROL-FALSE required OVERTURNED | CONTROL-TRUE required SURVIVES | attack_admissible |
|---|---|---|---|---|
| M1 | C1 | | | |
| M2 | C2 | | | |
| M3 | C3 | | | |
| M4 | C4 restated | | | |
| M5 | C5 | | | |
| M6 | C6 | | | |
| M7 | C7 | | | |
| M8 | C8 | | | |
| M9 | C9 | | | |
| M10 | C10 | | | |
| M11 | C11 | | | |
| M12 | C12 | | | |
| M13 | C13 | | | |
| M14 | C14 | | | |
| M15 | C15 | | | |
| M16 | C16 | | | |
| M17 | C17 | | | |
| M18 | C18 | | | |
| M19 | C19 | | | |
| M20 | C20 | | | |
| M21 | C21 | | | |
| M22 | C22 restated | | | |
| M23 | C23 | | | |
| M24 | C24 restated | | | |
| M25 | C25 | | | |
| M26 | C26 restated | | | |
| M27 | C27 restated | | | |
| M28 | C28 second clause | | | |
| M29 | C29 | | | |
| M30 | C30 | | | |
| M31 | C31 | | | |
| M32 | C32 restated | | | |
| M33 | C33 | | | |
| M34 | C34 | | | |
| M35 | C35 | | | |
| M36 | C36 | | | |
| M37 | C37 | | | |

## 6. Couplings the ADJUDICATOR must not dissolve

Registered here so that a claim cannot be rescued by adjudicating its neighbour
first.

- **M11 and M23.** C23 fails only through the bridge lower bound. If M11 returns
  OVERTURNED, M23 must return OVERTURNED on the same run and the paper's "neither
  reading is licensed" position becomes "withdrawal is licensed".
- **M12, M14, M17, M22, M24.** All five depend on the phi that M12 attacks. If M12
  returns OVERTURNED, the MLAR verdict is not UNDERPOWERED, and C17, C22 and C24
  fall with it. The ADJUDICATOR reads M12 first.
- **M25 and M28.** C28's break-search arm uses the 2015Q4 break. If M25 shows the
  scan's firings are inside its own null, the break-search segmentation is being
  driven by noise and M28's comparison must be reported as a comparison against a
  noise-selected date.
- **M27 and M34 and M35.** All three use `H_screen`. If M27 returns OVERTURNED
  because the signature accepts a segmentation argument, M34 and M35 are void, not
  weakened, because they would be reporting the identity across a panel.
- **M30 and M31 and M32 and M33.** If either M30 or M31 returns OVERTURNED,
  section 3.3 of the SPEC fires, the second application is deleted, M32 is void and
  M33 is OVERTURNED by cardinality 1.

## 7. What this register does not test

Stated now so that none of it can later be presented as a discovery.

1. Whether the restriction procedure is the right procedure. Every attack here
   takes the ladder, the floors and the verdict scale as given and asks whether
   the claims made using them hold. A referee who rejects the 0.20 width floor
   rejects the paper, and no attack in this register defends it.
2. Whether the MCD's conduct content, as opposed to its perimeter content, is
   separable. It is not, the register that preceded this one said so as its clause
   1, and no attack here can test it.
3. Whether the Irish estimand is the right Irish estimand. M30 tests
   reconciliation and completeness. It does not test whether Banks against
   Non-Banks is the comparison an Irish housing economist would make.
4. Whether the screening panel is representative of published administrative
   statistics. It is a convenience sample of what is on disk, M35 tests only
   whether MLAR is typical of that sample, and the manuscript must say so.
5. The reference list. Reference verification is a separate agent and a separate
   gate.

## Amendment log

None. Amendments are appended here with date and reason and never overwrite the
text above.

---

**The line above, recording None, is superseded by the entries that follow. It is
left standing because this log is append-only.** Three control constructions were
replaced at run time and the replacements were recorded only in
`results/measurement.json`'s deviations block, not here, which is the defect the
adjudication of 2026-08-02 recorded. The three are entered now, in the open, with
the reason for each. No verdict, threshold or falsification condition is altered
by these entries; they record what was built.

**A1. 2026-08-02. M4 control assignment.** REGISTERED: CONTROL-FALSE is the
mixed-convention case, and CONTROL-TRUE is the real panel together with SYN-A
computed from a single loaded panel. BUILT: CONTROL-FALSE is an interior-cell
perturbation, and CONTROL-TRUE is the mixed-convention case together with the
held-fixed real panel. REASON: the mixed-convention case is one in which the
restated claim, that the check is a live detector, is TRUE, because the check
does fire on it, so it cannot serve as the claim-false control. The interior-cell
perturbation is a non-fixity the check provably cannot see, which is a
construction in which the claim is false. EFFECT: none on the real verdict, which
is read from the registered falsification conditions unchanged. M4 returned
OVERTURNED, so nothing is certified on the substituted control.

**A2. 2026-08-02. M27 CONTROL-FALSE mechanism.** REGISTERED: a constructed series
whose published counts are large at the start and end of the record but tiny in
the four adjudicating endpoint years, so that `H_screen >= 1` while the realised
width floor fails. BUILT: a series whose published record extends well beyond the
adjudicating window at both ends, so that the first and last complete published
years are not adjudicating years, with the terminal years excluded as endpoints
by the chronology. REASON: `H_screen` takes the first and last complete published
years, so the only way to separate its inputs from the adjudicating cells is a
published record that extends past the adjudicating window; a count dip confined
to the adjudicating years inflates `phi_screen` by exactly the amount that
removes the disagreement. EFFECT: the substitute delivers the two disagreements
the falsification condition counts, but in the MIRROR of the registered
direction. The recorded control carries `H_screen_at_phi_screen` of 0.435209 and
0.550265, both predicting failure, against realised width-floor passes on both
books. It is not the registered construction of `H_screen` at or above 1 against
a realised failure, and any note saying otherwise is wrong. The control still
discharges its function, which is to make the attack return OVERTURNED when the
screening statistic and the realised outcome part company. M27 returned SURVIVES,
so this substitution is the one that matters and it is recorded in full here.

**A3. 2026-08-02. M28 CONTROL-FALSE construction.** REGISTERED: a constructed
panel where the documented date and the largest data-driven break fall in the
same quarter. BUILT: a dispersed panel carrying a dominant undocumented break, on
which the two segmentation rules return the same terminal verdict at every seed.
REASON: the registered undocumented break scan excludes documented quarters from
its candidate set by construction, so the largest data-driven break can never
fall in a documented quarter and the registered control is unbuildable as
written. The falsification condition is about the two rules returning the same
terminal verdict, and the substitute is a construction in which that is true.
EFFECT: none on the real verdict. M28 returned OVERTURNED, so nothing is
certified on the substituted control.

**A4. 2026-08-02. Section 2.3, which standard error the code reports.** No change
to section 2.3, which stands as written and governs: the difference standard
error is `sqrt(se_R^2 + se_N^2)` unless an attack says otherwise. Recorded here
because `meascore.py level_shift()` reported the HAC standard error of the
differenced regression under that name in every run up to and including the run
adjudicated on 2026-08-02. The code now reports the registered quantity as
`difference_se` and the differenced-regression value beside it as
`difference_se_hac_differenced`, and both are printed for every level shift the
pipeline reports. The registered formula is primary because it is what was
registered, not because of which answer it gives.

**A5. 2026-08-02. M8 break-set provenance.** No change to the M8 computation,
which stands: B3 is the registered set plus every quarter the M6 enumeration
returns inside the fitted span. Recorded here because the label B3 was carried by
two different sets, the enumerated ten-quarter set on the real panel and a
hard-coded four-quarter stand-in on the synthetic controls that includes 2015Q2,
a quarter no M6 enumeration returns. Every break set is now printed with its
provenance string beside its membership, and the synthetic stand-in is labelled
as constructed rather than enumerated.

**A6. 2026-08-02. Section 2.5, the name `H_screen`.** No change to section 2.5,
which stands as written and governs: `H_screen = phi_max_screen / phi_screen`.
Recorded here because a second statistic of the same form, `phi_max_screen`
divided by `phi_min_grid`, is what M35 ranks on, and both were emitted under the
name `H_screen` in every run up to and including the run adjudicated on
2026-08-02. For the primary regulated book they are 0.041911 and 0.293119, so the
collision is not cosmetic. Section 2.5's quantity is now emitted as
`H_screen_at_phi_screen` and M35's as `H_screen_at_phi_min_grid`, and every table
that carries either records which it carries. No formula, threshold or
falsification condition is altered; the two computations are exactly the ones
section 2.5 and the M35 entry already specify.


---

# ROUND 4 AMENDMENTS. 2026-08-02. Repair round for the Journal of Official Statistics.

Written by an ADVERSARY who has computed no statistic on the Irish panel, has not
opened `results/measurement.json`, and has read only `SPEC-MEASUREMENT.md`, this
register, `attacks/CERTIFICATION-MEASUREMENT.md`, the chronology at
`data/processed/cbi_chronology.json`, and the column and label dictionary of
`data/raw/moa-open-data.csv`. Appended, never overwriting. Every falsification
threshold above stands unless an entry below says in terms that it is restated,
and no threshold is lowered anywhere in this round.

This round repairs three things the certification of 2026-08-02 recorded:
nine attacks inadmissible on their own two-sided controls (R4.2); one
reconciliation rule that was vacuous as registered and was substituted at run time
without an amendment (R4.3); and a second full application deleted for a collection
gap rather than for a property of the data (R4.4).

## R4.0 Standing of this round

Nothing here licenses a number. R4.2 re-registers attacks so that they can be run;
R4.3 amends a tolerance; R4.4 registers, before any Irish number exists, whether the
second application is admissible at all. Three general rules are added first, because
each of the nine failures below is an instance of one of them.

## R4.1 Three general rules, added to section 1

**R4.1.1 Verdict precedence, and the firing condition must be printed.** Where a
registered OVERTURNED condition and a registered WEAKENED condition both hold, the
verdict is OVERTURNED. Every attack, on the real panel and on both controls, must
print the identifier of every condition that fired and the value that fired it. A
control whose verdict cannot be traced to a named condition is not a control.

**R4.1.2 A control that returns the right verdict for the wrong reason is not a
control.** Where an attack carries more than one OVERTURNED condition, its
CONTROL-FALSE is admissible only if the condition that fires is the one the claim
is about. The M23 CONTROL-FALSE below is repaired under this rule: as registered it
would have fired on the segment-floor condition rather than on the three-part
reclassification condition, and would have looked like a passing control while
testing nothing.

**R4.1.3 Falsification conditions stated against the real panel's absolute values
cannot be transported to a synthetic control.** Any condition of the form "differs
from `<real panel value>` by more than x per cent" is restated as "differs from the
construction's own registered target by more than x per cent", where the target is
an input supplied to the attack alongside the panel. On the real panel the target
is the value already registered above and nothing changes. On a control the target
is the value the construction was built to carry, and for a claim-FALSE control
built to lack the feature the target is the value the claim asserts, so that the
measured value differs from it and the attack overturns. M10 below is the instance.

---

## R4.2 Task one: the nine inadmissible attacks

### M9 REPAIRED. Target C9 restated.

**Diagnosis.** The CONTROL-FALSE was SYN-B with a genuine 0.50 log point shift
planted at 2014Q2, and it returned WEAKENED. It could not have returned anything
else. C9's attack overturns on a POWER statement, `MDS80 > 0.35`, while the control
was built to make a CONTAMINATION statement false. On SYN-B the cells are fat, the
standard error is small, `MDS80` is far below 0.35, and the planted 0.50 shift puts
0.35 inside the interval on the absolute difference, which is precisely the
registered WEAKENED condition. The control and the falsification condition were
pointed at two different propositions.

**C9 RESTATED.** *At the registered pre-segment dates the integrity branch has the
power to detect a differential shift of 0.35 log points, so its failure to fire is
informative about the segment rather than about the branch.* The DESIGNER must
adopt this restatement or drop C9. The manuscript may not say "the pre segment is
not contaminated"; it may say only what the restatement says.

**COMPUTATION.** Unchanged, steps 1 to 4 as registered above.

**FALSIFICATION.** Unchanged. OVERTURNED if `MDS80 > 0.35` at either 2014Q2 or
2015Q2. WEAKENED if the 95 per cent interval on the absolute difference contains
0.35 at either date. Under R4.1.1 OVERTURNED governs when both fire.

**CONTROL-FALSE, repaired.** SYN-B with no shift planted anywhere and with both
books' arrears stocks and possession counts scaled down by a common factor `s` until
the analytic `se_difference` at 2014Q2 exceeds 0.1250, which puts
`MDS80 = 2.802 x se_difference` above 0.3503 and therefore above 0.35. The claim is
false on this construction by definition: the branch cannot separate 0.00 from 0.35.
`s` is found by bisection on a pre-specified bracket, and the ANALYST must print `s`,
the realised `se_difference` and the realised `MDS80`, and must ABORT if the realised
`MDS80` falls outside [0.45, 0.75]. Required: OVERTURNED, and under R4.1.1 the firing
condition must be the `MDS80` condition.

**CONTROL-TRUE, unchanged.** SYN-B with no shift at 2014Q2 and arrears stocks scaled
up until `se_difference < 0.10` and `MDS80 < 0.28`. Required: SURVIVES.

**Why each control can now return its required verdict.** `MDS80` is a monotone
increasing function of `se_difference` and `se_difference` is a monotone decreasing
function of the common scale `s`, so the two controls are the two ends of one
one-dimensional family and both ends are reachable. The claim-TRUE control carries no
planted shift, so with `MDS80 < 0.28` the 95 per cent interval on the difference has
half-width below 0.25 about a true zero and cannot contain 0.35, which is what the
old control-false could not avoid.

### M10 REPAIRED. Target C10 unchanged.

**Diagnosis, two defects.** First, the CONTROL-TRUE was SYN-A, whose move occurs at
2016Q2 only, while the registered WEAKENED condition reads the implied share across
all twelve cells including the four at 2016Q1, where SYN-A has no move and the share
is near zero, outside 10 to 18 per cent by construction. Second, two of the three
OVERTURNED conditions are written against the real panel's absolute values, +20,415
and 5,000 cases, which no synthetic panel reproduces, so SYN-A would have overturned
on those as well. The control was unreachable three times over.

**COMPUTATION.** Unchanged: twelve numbers, printed with counts.

**FALSIFICATION, restated under R4.1.3 and R4.1.1.** The attack takes two inputs
beside the panel: `target_gain`, and `documented_date`. On the real panel
`target_gain = 20414.5`, `documented_date = 2016Q1` and `realised_date = 2016Q2`, so
every threshold below is numerically identical to the one registered above.
- OVERTURNED if the recomputed gain at `realised_date` under the registered baseline
  and convention differs from `target_gain` by more than 1 per cent.
- OVERTURNED if the gain at `documented_date` under the registered baseline is below
  5,000 cases, or below `0.245 x target_gain` where `target_gain` is not the real
  panel's, the coefficient being 5000/20414.5 held fixed.
- OVERTURNED if the non-regulated change is not of opposite sign to the regulated
  change at the date where the regulated change is largest.
- WEAKENED if the implied share lies outside 10 to 18 per cent **in any of the four
  cells at `realised_date`**, the two baselines crossed with the two conventions. The
  eight cells at other dates are printed and are not read for this condition.

**CONTROL-TRUE, repaired.** SYN-A-13.7: SYN-A with the moved segment sized so that at
the transfer date the moved population equals 13.7 per cent of the receiving book's
four-quarter-mean arrears denominator, and with `documented_date` and `realised_date`
both set to the transfer date. The ANALYST verifies before running the attack that the
constructed share is 13.7 per cent to within 0.1 percentage points and prints it, and
ABORTS otherwise. `target_gain` is the constructed moved population. Required:
SURVIVES.

**CONTROL-FALSE, repaired.** SYN-A0, in which no population moves at any date, run
with `target_gain` set to SYN-A-13.7's constructed moved population and with the same
two dates. The measured gain is then near zero against a non-zero target, so the first
condition fires, and the opposite-sign condition fires as well because there is no
transfer to have signs. Required: OVERTURNED, firing on the first condition.

**Why each control can now return its required verdict.** The four cells the WEAKENED
condition reads all sit at the date where SYN-A-13.7 puts a move of exactly the
registered share, and the two absolute conditions are now evaluated against the
construction's own target rather than against the FCA workbook's. Supplying the
claim-FALSE control a non-zero target is what makes it fail: it is the deliberate
mismatch between what the claim asserts and what the panel contains.

### M11 REPAIRED. Target C11 unchanged.

**Diagnosis.** Both controls returned OVERTURNED, so under section 1 the attack as
registered is deleted. The reason is visible in the falsification condition: it
overturns if the interval excludes 1.00 **under `phi_bridge` or under `phi_span`**,
and the computation also produces the interval under the registered `phi`. That is a
three-way disjunction of tests of the same null, one of them estimated on a window
with three residual degrees of freedom. Its size is far above 5 per cent, so it
cannot return SURVIVES on a construction whose bridge contrast is truly 1.000. An
attack whose size approaches one is not an attack.

**COMPUTATION, repaired to a single pre-specified test.** Steps 1 to 3 above are
retained as REPORTING and all three intervals are printed. The VERDICT is read from
exactly one of them, selected by a rule fixed here and evaluated before any interval
is inspected:
1. Fit the quasi-Poisson dispersion on the bridge quarters alone and print the
   residual degrees of freedom.
2. If the residual degrees of freedom are 4 or more, the governing dispersion is
   `phi_bridge`. Otherwise the governing dispersion is `phi_span`, estimated over
   2009Q1 to 2025Q4 with the bridge included. No third option exists and the
   registered `phi` is never governing for this attack.
3. Compute one 95 per cent interval on `rho_bridge` at the governing dispersion.
The MLAR bridge spans 2016Q1 to 2017Q4, eight quarters, and the registered
quasi-Poisson mean model carries a constant, a trend and three seasonal terms, so the
residual degrees of freedom are 3 and the rule selects `phi_span` deterministically.
The ANALYST prints the selection and the degrees of freedom beside the verdict.

**FALSIFICATION, restated.**
- OVERTURNED if the single governing 95 per cent interval on `rho_bridge` excludes
  1.00.
- WEAKENED if the governing interval includes 1.00 and its lower bound exceeds 0.90.
The two non-governing intervals are printed and are not read for the verdict.

**CONTROL-FALSE, unchanged in substance.** A synthetic bridge with a true contrast of
3.00 and eight possession cells of 5,000 each drawn Poisson, evaluated under the same
selection rule. Required: OVERTURNED at 21 of 21 seeds, and the per-seed verdicts
printed.

**CONTROL-TRUE, repaired.** SYN-A's bridge at a true contrast of 1.000 with dispersion
SYN-NB(280), evaluated under the same selection rule, at seeds 0 to 20. Required:
SURVIVES as the modal verdict AND coverage of 1.00 by the governing interval at 18 or
more of the 21 seeds, printed. If coverage falls below 18 of 21 the test is
mis-sized rather than the claim false, and the ANALYST returns here rather than
recording a verdict.

**Why each control can now return its required verdict.** A single correctly sized
95 per cent interval covers a true 1.000 at about 95 per cent of seeds, which is what
the 18-of-21 coverage requirement checks directly; the disjunction that destroyed the
old control is gone. The claim-FALSE control's bridge carries 40,000 possessions
across eight cells at a true contrast of 3.00, so its interval is narrow enough to
exclude 1.00 whatever dispersion the rule selects. **The ADJUDICATOR is reminded of
the coupling at section 6: if M11 returns OVERTURNED, M23 must return OVERTURNED on
the same run, and the paper's "neither reading is licensed" framing, already withdrawn
at C24, may not return.**

### M19 REPAIRED. Target C19 restated.

**Diagnosis, and it is a reliability finding, not a construction error.** The
CONTROL-TRUE was SYN-B, which is also the attack's own subject, so the attack was its
own control. It returned SURVIVES at 15 of 21 seeds, a per-seed detection rate of
0.714. The registered threshold of 19 of 21 is passed with 90 per cent reliability
only when the per-seed rate is at least 0.947, and is passed with probability 0.036
at a rate of 0.714. SYN-B's true `rho_stable` is 2.775 against a SURVIVES threshold of
2.20, that is 26.1 per cent above it. No honest test has 95 per cent power at an
alternative 26 per cent above its own decision threshold; power there is governed by
the width floor the procedure exists to enforce. **The threshold of 19 of 21 was not
wrong as a threshold. The construction was wrong as a place to apply it.** The
threshold is therefore retained unchanged and the construction is replaced, and the
15-of-21 result is retained and reported as a power property rather than discarded.

**C19 RESTATED.** *On a panel whose true `rho_stable` is at least twice the SURVIVES
threshold and whose cells are fat enough that the width floor passes at every seed,
the procedure returns SURVIVES at 19 or more of 21 seeds.* Separately and not as part
of the claim, the procedure's detection rate at a near-threshold alternative is
reported as a number.

**SYN-B-FAR, new construction.** SYN-B with the genuine compression raised so that the
noiseless `rho_stable` is 5.00 or more, and with arrears stocks and possession counts
scaled so that at seed 0 `SE(ln rho_stable) <= 0.15` and every adjudicating possession
cell exceeds 1,000. The ANALYST verifies and prints the noiseless `rho_stable`, the
seed-0 SE and the minimum cell, and ABORTS if `rho_stable < 4.40` or `SE > 0.15`.

**COMPUTATION.** Run the procedure unchanged at seeds 0 to 20 on SYN-B-FAR and record
the verdict, `rho_stable`, the interval and the minimum segment contrast at every
seed. Report the proportion of seeds at which the lower bound clears 2.20. Report the
same proportion on SYN-B, at `rho_stable` 2.775, as the near-threshold detection rate,
labelled as a power statement and not read for any verdict.

**FALSIFICATION.**
- OVERTURNED if SURVIVES is returned in fewer than 19 of 21 seeds on SYN-B-FAR.
- OVERTURNED if the noiseless audit's `rho_stable` on SYN-B-FAR differs from the
  construction's printed target by more than 1 per cent.
- WEAKENED if SURVIVES is returned in 19 or 20 of 21 on SYN-B-FAR.

**CONTROL-FALSE, repaired and now genuinely distinct from the subject.** SYN-B-FAR-THIN:
SYN-B-FAR with all possession and arrears counts scaled down by a common factor until
the seed-0 `SE(ln rho_stable)` exceeds 0.30, so the contrast remains true at 5.00 by
construction while the width floor fails and the procedure returns UNDERPOWERED rather
than SURVIVES. This is a construction on which the restated claim is FALSE: the
contrast is true and the procedure does not return SURVIVES. Required: OVERTURNED at
21 of 21 seeds.

**CONTROL-TRUE.** SYN-B-FAR itself at the 21 seeds, with the pre-run verification above
discharged. Required: SURVIVES.

**Why each control can now return its required verdict.** With `rho_stable` at 5.00 and
`SE <= 0.15`, the lower bound is `5.00 x exp(-1.96 x 0.15) = 3.73`, clear of 2.20 by
70 per cent, so per-seed detection is far above the 0.947 the 19-of-21 threshold needs.
The claim-FALSE control holds the truth fixed and moves only the precision, which
isolates exactly the failure mode the restated claim denies.

### M20 REPAIRED. Target C20 unchanged.

**Diagnosis, arithmetic.** The CONTROL-TRUE failed because SYN-C2's event floor was
shown at 16 of 21 seeds against a required 19. SYN-C2 places a single adjudicating
possession cell at a mean of 20 against an event floor of 25, and
`P(Poisson(20) >= 25) = 0.1568`, so the event floor fails at a per-seed rate of
0.8432, giving an expected 17.7 of 21 and a probability of only 0.339 of reaching 19.
The observed 16 is within one standard deviation of the expectation. The threshold and
the construction were mutually inconsistent at registration, and the construction is
what moves.

**SYN-C2 REPARAMETERISED.** The single thin adjudicating cell's mean moves from 20 to
10. `P(Poisson(10) >= 25) = 4.695e-05`, so the event floor fails at 21 of 21 seeds
with probability 0.9990 and the 19-of-21 threshold is reached with probability
0.9999999999. The ANALYST prints the noiseless minimum cell, which must be 10, the
realised minimum cell at every seed, and ABORTS if any realised minimum reaches 25.

**SYN-C1 REPARAMETERISED.** SYN-C1 must fail the width floor and only the width floor.
It is rebuilt as SYN-B-FAR with dispersion SYN-NB(60) applied to the quarterly
possession counts and with no thinning, so every adjudicating possession cell exceeds
1,000 and every adjudicating arrears cell exceeds 500, while `SE(ln rho_stable)` is
driven above 0.20 by dispersion alone. SYN-NB is required rather than any other noise
model because its dispersion is equal at every grain by construction, which is what
prevents `phi_min_grid` from collapsing at annual grain and rescuing the width floor.
The ANALYST prints, at every seed, the minimum possession cell, the minimum arrears
cell, the SE and `failing_floors`, and ABORTS if any minimum possession cell falls
below 500.

**COMPUTATION and FALSIFICATION.** Unchanged, all four conditions as registered above,
now evaluated on the reparameterised constructions.

**CONTROL-FALSE, repaired.** SYN-B-FAR unthinned and undispersed, which must NOT return
UNDERPOWERED. SYN-B was the registered choice and is replaced because SYN-B returns
SURVIVES at only 15 of 21 seeds, so its non-UNDERPOWERED status was itself uncertain;
SYN-B-FAR returns SURVIVES deterministically under the M19 verification. Required:
OVERTURNED.

**CONTROL-TRUE.** SYN-C1 and SYN-C2 as reparameterised, at the 21 seeds. Required:
SURVIVES.

**Why each control can now return its required verdict.** The event-floor condition is
a Bernoulli count whose per-seed rate is now 0.99995 instead of 0.8432, and the
width-floor isolation condition is guaranteed by a floor on the minimum cell rather
than by hope. Neither threshold moved.

### M22 REPAIRED. Target C22, restatement narrowed.

**Diagnosis.** The CONTROL-TRUE was SYN-C1, whose interval fails the width floor, and
it returned WEAKENED. The registered WEAKENED condition fires when the interval
ceases to contain 1.50 while the bound ratio stays above 2.20. SYN-C1's truth is far
above 1.50, so an interval wide enough to fail the width floor can still sit entirely
above 1.50, and the WEAKENED condition fires by construction. The restated C22 has
two limbs, a bound-ratio limb and a contains-both-thresholds limb, and only the first
is a property of the interval's width; the second is a property of where the interval
sits, which the claim is not about.

**C22 RESTATED AGAIN, narrowed to one limb.** *The governing 95 per cent interval on
`rho_stable` has an upper-to-lower bound ratio above 2.20 under every dispersion
choice the register enumerates, so it does not separate the ladder's own thresholds of
1.50 and 2.20.* Whether the interval contains 1.50 or 2.20 is printed as a diagnostic
and is read for no verdict.

**COMPUTATION.** Unchanged: the bound ratio under the registered `phi`, under
`phi_annual`, under the block-bootstrap variance and under `phi_min_grid`.

**FALSIFICATION, now binary.**
- OVERTURNED if the bound ratio is at or below 2.20 under any of the four.
- SURVIVES otherwise. No WEAKENED band is registered, because any band keyed to the
  same quantity would be a free parameter and this register does not admit one.

**CONTROL-FALSE, repaired.** SYN-B-FAR, whose seed-0 `SE(ln rho_stable)` is verified at
or below 0.15, giving a bound ratio of `exp(3.92 x 0.15) = 1.800`, below 2.20 under
the registered dispersion; the three other dispersion choices are computed and the
control is admissible only if at least one of the four is at or below 2.20, which the
registered one is by the M19 verification. Required: OVERTURNED.

**CONTROL-TRUE, repaired.** SYN-C1 as reparameterised at M20, built on SYN-NB(60) so
that dispersion is grain-invariant. The ANALYST verifies and prints that
`SE(ln rho_stable) > 0.25` under all four dispersion choices at all 21 seeds, and
ABORTS otherwise. A bound ratio at `SE = 0.25` is `exp(3.92 x 0.25) = 2.664`, above
2.20 under every one of the four. Required: SURVIVES.

**Why each control can now return its required verdict.** Bound ratio is
`exp(3.92 x SE)`, a strictly increasing function of SE alone, and the two controls are
built at SE values on opposite sides of the value `ln(2.20)/3.92 = 0.2011` that the
threshold corresponds to. Removing the location limb removes the only condition SYN-C1
could not satisfy.

### M23 REPAIRED. Target C23 unchanged.

**Diagnosis.** The CONTROL-TRUE was SYN-A, on which the true contrast is 1.000
everywhere, so `min(rho_pre, rho_post) = 1.000`, below the 1.20 segment floor, and the
second OVERTURNED condition fires deterministically. The control could never have
returned SURVIVES. Separately, and under R4.1.2, the registered CONTROL-FALSE has
`rho_pre = rho_post = 1.000` as well, so it would have overturned on the same
segment-floor condition rather than on the three-part reclassification condition the
claim is about: a control returning the right verdict for the wrong reason.

**COMPUTATION and FALSIFICATION.** Unchanged, with R4.1.1 applied: the run prints which
OVERTURNED condition fired.

**CONTROL-TRUE, repaired.** SYN-WITHHOLD, built new: `rho_pre = rho_post = 1.60`, above
the 1.20 segment floor; `rho_full` about 5.70, so condition (ii) holds; a bridge whose
true contrast is 2.20, so condition (iii)'s point-estimate limb holds; and bridge
possession cells dispersed at SYN-NB(280) so that the bridge 95 per cent lower bound
falls below 1.00 and condition (iii) fails. Conditions (i) and (ii) hold, (iii) fails,
and the segment floor is cleared, so the claim is true on this construction. The
ANALYST verifies and prints at seed 0 that `min(rho_pre, rho_post) >= 1.55`, that
`rho_full >= 5.00` and that the bridge lower bound is below 0.95, and ABORTS otherwise.
Required: SURVIVES as the modal verdict over seeds 0 to 20.

**CONTROL-FALSE, repaired under R4.1.2.** `rho_pre = rho_post = 1.30`, above the 1.20
segment floor so that the segment condition cannot fire; the remainder of the contrast
placed inside the bridge so that `rho_full = 5.70` and `rho_bridge` is large; bridge
cells fat enough that the bridge 95 per cent lower bound exceeds 1.00. All three
conditions then fire and withdrawal is licensed, so the claim is false. Required:
OVERTURNED, **and admissible only if the firing condition printed is the three-part
condition and not the segment-floor condition.**

**Why each control can now return its required verdict.** The two controls now differ
in exactly the quantity the claim is about, the bridge lower bound relative to 1.00,
and agree in the quantity that used to decide both of them, the segment contrasts,
which are held above 1.20 in each.

### M25 REPAIRED, with a registered drop condition. Target C25 unchanged.

**Diagnosis.** The CONTROL-TRUE planted nine differential shifts of 0.5 log points and
required the observed firing count to clear the scan's own null 95th percentile. The
null is built by moving-block bootstrap of the residuals of the fitted mean model **of
the same series**, and the planted shifts are not in that mean model, so they enter the
residuals and inflate the null they are supposed to clear. The control was
self-defeating: the larger the planted signal, the larger the null it must beat.

**COMPUTATION, repaired.** Steps 1 to 3 unchanged on the real panel. Two additions,
both required on the controls and printed on the real panel:
4. The null is computed twice, once with the mean model as registered and once with the
   candidate break dates included in the mean model, and both nulls are printed. The
   verdict is read from the registered null only; the second is a contamination
   diagnostic.
5. **Detection floor.** On the CONTROL-TRUE the planted shift size `S` is searched over
   the fixed ladder {0.5, 1.0, 1.5, 2.0, 3.0} log points in that order, and the search
   stops at the first `S` whose seed-0 firing count exceeds the registered null's 99th
   percentile. `S` is printed and is reportable: it is the smallest differential shift
   the scan can resolve in this series, planted nine times.

**FALSIFICATION.** Unchanged, both OVERTURNED conditions and the WEAKENED condition as
registered above.

**CONTROL-FALSE, unchanged.** SYN-A0 with SYN-NB(280) and no breaks planted anywhere.
Required: OVERTURNED. This side of the control already returned as required.

**CONTROL-TRUE, repaired.** SYN-A0 with nine differential shifts of size `S` planted at
nine of the 45 candidate quarters, `S` selected by the ladder at step 5. Required:
SURVIVES.

**DROP CONDITION, registered now.** If no `S` in the ladder clears the registered
null's 99th percentile, C25 is UNTESTABLE on this series and is dropped, and the
manuscript reports that the scan cannot resolve a threefold per-quarter differential
shift planted nine times in its own series. **Further, and whatever the outcome: if the
selected `S` exceeds the observed maximum absolute difference of 0.41044, the
manuscript must state that the scan's detection floor lies above the break it
selected, and the 2015Q4 break may not be used, at M28 or anywhere else.**

**Why the claim-TRUE control can now return SURVIVES.** The failure was a magnitude
mis-specification inside a self-contaminated null, not a structural impossibility, so a
ladder search on the control's planted signal is the correct repair; the falsification
threshold, the scan's own null 95th percentile, is untouched. Searching a control's
construction until it is a valid control is what protocol v2 section 2 requires;
searching a falsification threshold until it passes is what it forbids, and no threshold
is searched here.

### M29a DROPPED AS UNTESTABLE. C29's event-floor limb.

**The cell the CONTROL-FALSE had to occupy is empty by arithmetic, not by evidence, and
no construction can occupy it.** The width floor, in the register's own variance-budget
form at section 2.2, is

    phi x sum over the 8 adjudicating cells of 1/P_cell  <=  (0.20 / k)^2

Since the sum is at least `1/P_min`, a necessary condition for the width floor to pass
is `phi / P_min <= (0.20/k)^2`, that is

    P_min  >=  25 x phi x k^2

because `1 / 0.20^2 = 25`. The event floor is `P_min >= 25`. **The event floor is
therefore implied by the width floor whenever `phi x k^2 >= 1`, and the event-floor
constant 25 is exactly the width floor's own necessary condition evaluated at
`phi x k^2 = 1`, because the register set the event floor at 25 and the width floor at
0.20 and 25 is `1/0.20^2`.** The two floors are not independent and never were.

`k = S / (L_pre + L_post)` where the two segments are disjoint subsets of the span, so
`k >= 1` on every panel the procedure can be applied to. Hence `phi x k^2 >= 1` holds
for every panel with `phi >= 1`, and at MLAR's `k = 16/13`, `k^2 = 1.514793`, it holds
for every panel with `phi >= 0.660156`. The cell {event floor fails, width floor
passes} is reachable only by a count series dispersed at less than two thirds of
Poisson, which is not a property any published administrative count series in this
workspace's screening panel has, and the previous ANALYST's SYN-THIN failed the width
floor for exactly this reason rather than by error.

**C29's event-floor limb is therefore not a claim about published administrative
statistics. It is an arithmetic consequence of two constants this register chose.** It
is dropped, and the drop is reportable in the terms protocol v2 section 2 gives for a
confound that is not testable. Two things follow for the manuscript and both are
positive results rather than losses:
- The cross-tabulation of {event floor} against {width floor} has one structurally
  empty cell, and the paper must label it structurally empty rather than empirically
  empty. Reporting it as evidence would be the defect class this register exists to
  catch.
- The procedure's three floors are not independent, and the event floor is redundant
  against the width floor on any series with `phi x k^2 >= 1`. That is a design finding
  about the procedure, it is stated here before any panel is recomputed, and it belongs
  in the methods section rather than in the results.

**Sweep targets for the withdrawal script:** any sentence asserting that the width
floor binds before the event floor as an empirical finding; "binding constraint" applied
to the event floor comparison; and any reported count for the cell {event floor fails,
width floor passes}.

### M29b REPAIRED. C29's denominator-floor limb, which survives as a claim.

**Why this limb is not vacuous.** The width floor's variance budget is a function of the
possession counts only; the arrears denominators enter no floor except their own. So the
cell {denominator floor fails, width floor passes} is not closed by any identity. It
requires `A_min < 500` and `P_min >= 25 x phi x k^2`, and since a possession must first
be an arrears case, `P_min <= A_min`, so the cell is reachable exactly when
`25 x phi x k^2 < 500`, that is `phi x k^2 < 20`, at an implied possession-per-arrears
intensity of at least `phi x k^2 / 20`, which at `phi = 1` and `k = 16/13` is 0.0757.

**C29 RESTATED.** *The width floor, and not the denominator floor, is the binding
constraint across the demonstration and screening sets at a common decision width of
0.20.*

**COMPUTATION.** As registered above, with the cross-tabulation now taken of
{denominator floor passes, fails} against {width floor passes, fails}, and with the
finer-grain extension unchanged and still required: MoJ England and Wales at court
grain, CGPJ at TSJ grain, CBI by `Format` as well as by `Entity Group`.

**FALSIFICATION, restated to the surviving limb.**
- OVERTURNED if the cell {denominator floor fails, width floor passes} has a count of 1
  or more.
- OVERTURNED if the count of series where the width floor is the sole failing floor is
  below half the count of series failing any floor, counting the event floor as a
  failing floor wherever it fails.
- WEAKENED if the finer-grain extension is not run.

**CONTROL-FALSE, repaired and buildable.** SYN-DENOM: a synthetic panel with eight
adjudicating arrears cells drawn about a mean of 460, below the 500 denominator floor,
and eight adjudicating possession cells drawn about a mean of 400, above
`25 x phi x k^2 = 37.87` at `phi` near 1, so `sum(1/P_cell) = 0.0200` against the
budget of 0.0264 and the width floor passes while the denominator floor fails. The
implied intensity of 0.87 is not realistic for a possession series and is not required
to be: the construction's only job is to occupy the cell. The ANALYST prints the
realised minimum arrears cell, the realised minimum possession cell, `sum(1/P_cell)`,
`phi` and the two floor outcomes, and ABORTS if the width floor does not pass or the
denominator floor does not fail. Added to the screening set, this makes the claim false.
Required: OVERTURNED.

**CONTROL-TRUE, unchanged.** A screening set of fat, highly dispersed series only, in
which the denominator floor passes everywhere and the width floor fails everywhere.
Required: SURVIVES.

**Why each control can now return its required verdict.** The arithmetic above shows the
target cell is non-empty for `phi x k^2 < 20`, and SYN-DENOM is a point inside it with a
margin of 24 per cent on the variance budget and 8 per cent on the denominator floor.
The construction that failed before, SYN-THIN, was aimed at the event-floor cell, which
R4.2's M29a shows is empty.

---

## R4.3 Task two: M30's reconciliation rule. AMENDMENT A7.

**A7. 2026-08-02. M30 step 2, the reconciliation identity and its tolerance.** The rule
registered above, "the sum over `Entity Group` and `Format` equals the published total
where a total row exists, to 0.5 per cent", was VACUOUS on this file: the CBI open data
CSV publishes no total row over `Entity Group` and `Format`, so the condition had no
referent and could neither pass nor fail. The previous ANALYST substituted the
publisher's stock-flow identity at the same 0.5 per cent relative tolerance and recorded
79 of 186 cells failing. That substitution was the right instinct and the wrong
tolerance, and it was made at run time without an amendment, which is the defect this
entry repairs. Nothing above is overwritten; step 2 is superseded by A7.1 to A7.4 below.

### A7.1 The identity, stated in the file's own row labels

The `Repossessions` category publishes five rows per `Entity Group` by `Format` cell:
`Residential properties in possession at beginning of quarter`;
`properties repossessed on foot of an order`; `properties voluntarily
surrendered/abandoned`; `properties disposed`; and `Residential properties in
possession at end of quarter`. Two residuals are registered, and both are computed and
printed at every cell:

    R1(t) = end(t) - begin(t) - repossessed(t) - surrendered(t) + disposed(t)
    R2(t) = begin(t) - end(t-1)

`R1` is the within-quarter flow identity and isolates a missing or mis-scoped flow. `R2`
is the across-quarter continuity check and isolates restatement of an opening stock.
Registering both is what makes ordinary revision separable from a failure of the
estimand, and neither alone can do it.

### A7.2 The tolerance, justified in absolute and relative terms

    a cell reconciles  <=>  |R| <= max( 5 , 0.005 x (begin(t) + repossessed(t) + surrendered(t)) )

applied to `R1` and to `R2` separately.

*The absolute arm, 5 accounts.* These are integer counts of accounts and the identity
contains five integer terms, so a one-account difference in the quarter-end cut-off of
each term is the smallest discrepancy the identity can produce without any error at all.
Five is that bound. It is also, deliberately, strictly below the smallest reclassification
the publisher itself names anywhere in the chronology, the 9 PDH accounts of the 2015Q3
release, so the tolerance can never absorb a documented event whole. It is fixed here at
5 and not chosen after seeing the residual distribution: the ADVERSARY writing this entry
has seen five example residuals reported in the commissioning brief and no distribution.

*The relative arm, 0.5 per cent.* Retained at the value registered above, because this is
an amendment and not a renegotiation, and because a relative arm is needed for the large
cells where a half-per-cent estimation adjustment to cover a sold loan book is exactly
what the publisher says it applies. Its base is changed from the closing stock to the
opening stock plus the two inflows, which is the quantity the identity's error can
actually scale with.

*Why the registered rule was impossible rather than strict.* At a closing stock of 126 a
0.5 per cent relative tolerance demands agreement within 0.63 of a unit on data that moves
in units of one. Every cell below a stock of 200 was required to reconcile exactly, and
a single account differing in cut-off between two of the five rows breaks it. That is not
a strict test; it is a test no integer series can pass, and a failure rate computed under
it measures the tolerance and not the file.

### A7.3 What residual pattern means the series does not admit the estimand, as
against ordinary rounding and revision

The failure rate alone cannot distinguish these and must not be asked to. Four
discriminators are registered, all computed at cell grain and all printed:

- **D1, sign balance.** Under rounding and revision the non-zero `R1` residuals are
  sign-balanced. Report the share positive. A share outside [0.35, 0.65] indicates a
  systematically signed discrepancy, which is what a missing flow term produces.
- **D2, scale.** Regress `|R1|` on the opening stock across cells. Under rounding the
  slope is indistinguishable from zero; under a missing proportional flow it is positive.
  Report the slope, its 95 per cent interval and the fitted `|R1|` at the median opening
  stock.
- **D3, reconstruction.** Test whether `R1` is explained by `R2`, that is whether the
  within-quarter residual is the opening-stock restatement carried through. Report the
  share of failing `R1` cells at which `|R1 - R2| <= max(5, 0.005 x base)`. A high share
  means the failure is restatement, which is ordinary revision.
- **D4, concentration on documented quarters.** Report the failing-cell rate separately
  for reporting dates inside the twenty chronology entries' quarters and the quarter
  following each, and for all other reporting dates. Documented revision concentrates;
  a structural failure does not.

**FALSIFICATION for M30 step 2, restated. The 5 per cent trigger registered above is
retained unchanged and is now evaluated under the A7.2 tolerance.**
- OVERTURNED if the failing-cell rate **on reporting dates the chronology does not
  document** exceeds 5 per cent under the A7.2 tolerance, on `R1` or on `R2`.
- OVERTURNED, independently of the failing rate, if D1's positive share lies outside
  [0.35, 0.65] **and** the mean `|R1|` exceeds the A7.2 tolerance at the median cell,
  since the identity is then missing a term and the published rows do not close.
- OVERTURNED, independently, if D2's slope is positive with a 95 per cent interval
  excluding zero **and** the fitted `|R1|` at the median opening stock exceeds the A7.2
  tolerance.
- WEAKENED if the failing-cell rate exceeds 5 per cent overall but the excess is
  attributable to documented quarters under D4, or if D3 attributes 90 per cent or more
  of failing `R1` cells to opening-stock restatement.
The failing-cell rate under the old 0.5 per cent relative-only rule is printed beside the
new one so the amendment's effect is visible and not hidden.

### A7.4 Standing of A7 given R4.4

The M30 and M31 coupling at section 6 fires on M31 regardless of M30, so under R4.4 the
second application is deleted and no Irish estimand is formed. A7 nonetheless stands and
the repaired M30 step 2 **is still to be run and reported**, because SPEC section 3.3
requires the paper to report the deletion together with its reason, and a reconciliation
result is part of that reason. Its output is a data-quality statement about the published
file and is not a ratio, a rate or a verdict on any contrast.

---

## R4.4 Task three: the second full application, registered against the chronology now
on disk. AMENDMENT A8.

**A8. 2026-08-02. Admissibility of the second full application, decided before any Irish
number exists.**

### A8.1 What the retrieval changed, and what it did not

The collector retrieved five Central Bank of Ireland documents and wrote twenty
chronology entries, nineteen of which carry the publisher's own words against a dated
quarter, all machine-verified verbatim against a sha256-recorded source. Three of the
four SEGMENTATION-CRITICAL entries are now filled from source: the first arrears duration
bucket regime at 2012Q3, the second at 2019Q3, and a bank to non-bank reclassification at
2014Q2. Sixteen further dated changes were found that no register had contemplated.

**The fourth segmentation-critical entry is still undated, and it is the one the estimand
splits on.** The non-bank reporting population phase-in carries an empty quotation and a
null date, after a full-text search of the Explanatory Notes, two accompanying workbooks,
the open data portal dataset page and 53 quarterly statistical releases for 2012Q1 to
2025Q4. The publisher nowhere dates the entry of non-bank entities into the reporting
population or the start of the `Banks` against `Non-Banks` split. A second entry, the
2019Q2 change in the non-bank book's composition wording from "unregulated loan owners"
to "credit servicing firms", is also undated by the publisher and is visible only by
comparing consecutive releases. **Both undated items are on the book-defining dimension
and on no other.**

This changes the reason for the deletion and not the deletion. Certification defect 4
recorded that section 3.3 had fired on a collection gap: no publisher documentation was
on disk and no download had been made. That is now repaired. Section 3.3 now fires on
the branch the SPEC actually registered, "the dates of the second series' reclassification
events cannot be established from the publisher's own published documentation to a
quarter", and it fires on a documented search rather than on an absence of effort. **The
paper may now say that the publisher does not date the change that defines its own
segments. It may not say, and never could, that the second application was not attempted.**

### A8.2 The admissibility condition, stated as a condition and not as an outcome

**CONDITION A, documentary, decisive, and NOT SATISFIED.** A second full application on
`Entity Group` is admissible only if the publisher's own published documentation dates
the completion of the non-bank reporting population phase-in to a quarter. It does not.
Therefore M31 returns OVERTURNED on its registered condition, "OVERTURNED if any
SEGMENTATION-CRITICAL entry fails the quoted-token check", an entry with an empty
quotation failing that check trivially; by the coupling at section 6, SPEC section 3.3
fires, the second full application is deleted, M32 is void, and M33 is OVERTURNED by
cardinality 1. **C30, C31, C32 and C33 remain withdrawn and the withdrawal sweep targets
recorded in the certification stand unchanged.**

**A second application resting on a guessed phase-in date is not admissible under any
condition.** Three specific guesses are named here so that none can be made later:
- The SPEC's own section 3.4 asserts the population "phases in over 2009Q3 to 2012Q1".
  The collector found no publisher basis for that window anywhere. **The SPEC's window is
  itself undocumented and may not be used as a date, in this paper or in any successor.**
- The first appearance of a section headed "Residential Mortgages issued by Non-Bank
  Lenders" in the Q4 2013 release is an observation about the release archive, not a
  publisher date, and using it would be exactly the date laundering M31 was written to
  catch.
- The first reporting date at which `Entity Group = Non-Banks` cells are non-empty in
  `moa-open-data.csv` is a property of the data and using it would be a break search on
  the segmentation dimension, which the procedure's first rule forbids.

**CONDITION B, the conditional route, registered now and currently unreachable.** If a
future round retrieves a publisher statement dating the phase-in completion to a quarter
`Q*`, the application becomes conditionally admissible subject to all of the following,
each of which is checked and printed before any contrast is computed:
- **B1, phase-in buffer, 12 quarters.** The pre segment's first endpoint year must begin
  no earlier than the fourth complete calendar year after `Q*`. Twelve quarters is twice
  the longest back-revision reach the publisher documents anywhere in the chronology,
  which is the 2018Q3 release's revision "back to Q1 2017", six quarters. A buffer shorter
  than the longest documented reach would admit a segment the publisher has already told
  us it rewrote.
- **B2, segment buffer, 2 quarters each side of every documented date.** No segment may
  contain a quarter within two quarters of any date in the chronology, and no segment may
  contain a quarter that any documented revision reaches back into. The candidate set of
  such quarters is enumerated programmatically from `cbi_chronology.json` and never
  hand-listed.
- **B3, floors.** The eight adjudicating cells must clear the event floor of 25
  possessions and the denominator floor of 500 arrears cases, printed before any ratio is
  formed.
- **B4, bridge.** The excised bridge must contain every estimand-relevant documented date
  lying between the pre and post segments, enumerated from the chronology and printed with
  its membership and provenance, under amendment A5's rule.
- **B5, mandatory disclosure, not a gate.** `S`, `L_pre`, `L_post` and
  `k = S / (L_pre + L_post)` must be printed beside the verdict, and the manuscript must
  state the Irish span against the primary application's 16 years. This is registered as
  disclosure and not as a pass or fail threshold, because the ADVERSARY derived the
  achievable spans from the chronology before writing this entry, as A8.3 records, and a
  threshold set with that knowledge would be tuned.

**CONDITION C, the contamination test, and what result would show the undated phase-in
had contaminated the comparison.** Registered now so that a future application cannot be
run without it. All three tests can only DELETE; none of them licenses anything, and the
non-firing of all three is not evidence that the phase-in is absent. They are one-sided
by construction and that is what keeps them compatible with documentation-first
segmentation: they never choose a date.
- **C-i, share trajectory.** Compute the `Non-Banks` share of the arrears denominator by
  quarter across the full span. A reporting-population phase-in appears as a rise from
  near zero concentrated in an early window. **Delete the application if the `Non-Banks`
  share of the denominator rises by more than 5 percentage points across the pre segment,
  or if its quarterly first difference is positive in more than 75 per cent of the pre
  segment's quarters.**
- **C-ii, cell entry.** Report the first reporting date at which each
  `Non-Banks x Format x Category x Row` cell used by the estimand is non-empty. **Delete
  the application if any such cell first becomes non-empty in or after the pre segment's
  first endpoint year.**
- **C-iii, zero numerator.** **If the `Non-Banks` possession numerator is zero at any
  adjudicating endpoint year the contrast is undefined and the procedure returns
  UNDECIDABLE.** That is a terminal state and a result, not a failure, and it is the fifth
  state the SPEC hoped a second series would exercise; it is reportable as such and may
  not be engineered around by moving an endpoint.

### A8.3 The documented changes are dense, and this is registered as a finding in its own
right

Derived programmatically from `cbi_chronology.json` by
`code/00b_cbi_segmentation_windows.py`, not hand-listed. Complete calendar years in the
published span are 2010 to 2025; 2009 carries two quarters and 2026 one. A year is
contaminated if a chronology entry is dated in it or if a publisher-stated revision
reaches back into it. Two readings are computed and neither is privileged.

- **Reading A, every dated entry contaminates its year.** Contaminated: 2011, 2012, 2013,
  2014, 2015, 2017, 2018, 2019, 2020, 2023. Maximal label-stable runs of complete calendar
  years: {2010}, {2016}, {2021, 2022}, {2024, 2025}. Longest run 2 years. Best admissible
  segment pair: pre 2021 to 2022, post 2024 to 2025, `L_pre = 1`, `L_post = 1`, `S = 4`,
  `k = 2.000000`, a width-floor allowance penalty of 2.640625 against the primary
  application's `k = 16/13`.
- **Reading B, estimand-relevant entries only**, excluding the arrears-values revision the
  publisher states does not affect account numbers, the legal-proceedings definitions, the
  withdrawn-cases entries and the borrower-engagement section. Contaminated: 2011, 2012,
  2013, 2014, 2015, 2017, 2018, 2019, 2023. Runs: {2010}, {2016}, {2020, 2021, 2022},
  {2024, 2025}. Longest run 3 years. Best pair: pre 2020 to 2022, post 2024 to 2025,
  `L_pre = 2`, `L_post = 1`, `S = 5`, `k = 1.666667`, penalty 1.833767.

**The finding to register, and it is the same answer the primary series gave.** Against
the primary application's pre segment of 7 years and post segment of 8 years across a
16-year span, the Central Bank of Ireland documentation admits a longest label-stable run
of 2 or 3 complete calendar years and a span of 4 or 5 years. Neither admissible window
contains 2014Q2, the only quarter at which the publisher's own words name a
reclassification on the `Entity Group` dimension. **A second application built inside
these windows would not be the long-run analogue of the primary contrast that SPEC section
3.1 registered; it would be a five-year contrast excising a bridge at 2023.** This is a
statement about the publisher's documentation and it is derived before any Irish value is
computed. It is a second, independent reason the second full application is not available,
and it stands even if CONDITION A is ever satisfied.

### A8.4 What the paper may now say, and what it may not

MAY: that a second publisher's documentation was retrieved in full, five documents and 53
statistical releases searched; that nineteen of twenty chronology entries carry the
publisher's own words against a dated quarter; that the two arrears duration bucket
regimes are dated by the publisher to 2012Q3 and to 2019Q3, each in two independent
documents; that a bank to non-bank reclassification is dated by the publisher to 2014Q2;
that the publisher publishes no consolidated transfer chronology and never states that a
stock of accounts moved from the `Banks` segment to the `Non-Banks` segment on a named
date; that the change defining the two books, the entry of non-bank entities into the
reporting population, is nowhere dated by the publisher; and that section 3.3's
documentation branch therefore fires on evidence.

MAY NOT: any Irish contrast, verdict, segment, bridge, dispersion, floor outcome or
terminal state; any statement that the demonstration set contains more than one real
series; UNDECIDABLE as an exercised state; and any date for the non-bank phase-in from any
source other than the publisher.

**The distinction certification defect 4 asked for, stated in one sentence for the
manuscript.** On this series the segmentation dimension that CAN be documented, the
arrears duration buckets, is not the dimension the estimand splits on, and the dimension
the estimand splits on, `Banks` against `Non-Banks`, is the one the publisher never dates.

---

## R4.5 Round 4 summary

| attack | round 3 status | round 4 disposition |
|---|---|---|
| M9 | inadmissible, CONTROL-FALSE returned WEAKENED | re-registered; C9 restated to a power claim; CONTROL-FALSE rebuilt by scaling to `MDS80` in [0.45, 0.75] |
| M10 | inadmissible, CONTROL-TRUE returned WEAKENED | re-registered; WEAKENED condition confined to the four cells at the transfer date; absolute conditions made target-relative under R4.1.3 |
| M11 | inadmissible, both controls OVERTURNED | re-registered as a single pre-specified test at a rule-selected dispersion; CONTROL-TRUE adds an 18-of-21 coverage requirement |
| M19 | inadmissible, CONTROL-TRUE returned OVERTURNED at 15 of 21 | re-registered; threshold of 19 of 21 RETAINED; construction replaced by SYN-B-FAR; 15 of 21 reported as a near-threshold power rate |
| M20 | inadmissible, CONTROL-TRUE returned OVERTURNED at 16 of 21 | re-registered; thresholds RETAINED; SYN-C2's thin cell moved from mean 20 to mean 10; SYN-C1 rebuilt on SYN-NB(60) |
| M22 | inadmissible, CONTROL-TRUE returned WEAKENED | re-registered; restatement narrowed to the bound-ratio limb; attack made binary |
| M23 | inadmissible, CONTROL-TRUE returned OVERTURNED | re-registered; both controls rebuilt with segment contrasts above 1.20 under R4.1.2 |
| M25 | inadmissible, CONTROL-TRUE returned OVERTURNED | re-registered with a planted-shift ladder and a registered drop condition; thresholds untouched |
| M29 event limb | inadmissible, CONTROL-FALSE returned SURVIVES | **DROPPED AS UNTESTABLE.** The cell is empty by arithmetic: `P_min >= 25 phi k^2` and `k >= 1` always |
| M29 denominator limb | not separately adjudicated | re-registered as M29b with SYN-DENOM as CONTROL-FALSE |
| M30 step 2 | vacuous as registered, substituted without amendment | amended at A7: two residuals, tolerance `max(5, 0.5 per cent of opening stock plus inflows)`, four pattern discriminators, 5 per cent trigger retained |
| M30 to M33 | second application deleted on a collection gap | amended at A8: deleted on the documentation branch, on evidence; CONDITION A not satisfied; CONDITIONS B and C registered for any future round |

Eight attacks re-registered with both controls buildable, one attack split with its
event limb dropped as untestable and its denominator limb re-registered, one
reconciliation rule amended, and the second application's admissibility decided before any
Irish number exists. No falsification threshold was lowered in this round.
