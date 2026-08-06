# UK-39 protocol v2: ANALYST run record

Run 2026-08-06 against `attacks/ATTACK-REGISTER-V2.md` (including Amendment 1).
Python only, shared venv `_shared-credit-data/.venv/bin/python`, SEED = 0,
deterministic, no pip installs. Scripts under `code/v2/`, results object
`results/v2_results.json`. No falsification condition, window or statistic was
altered; everything that could not be implemented as written is in section 5.

## 1. What was run, and in what order

For every attack the two controls of register section 1 were built and run
BEFORE the real data were touched: a CONTROL-FALSE in which the claim is false
by construction, which must return OVERTURNED, and a CONTROL-TRUE in which the
claim is true by construction, which must return SURVIVES. Both go through the
same `attack()` function as the real application, with no branch on which input
is which, and no threshold was moved after seeing a control.

Population history was rebuilt from source rather than read from the paper's
result objects: `code/v2/prep_freddie_worker.py` (107 origination quarters
enumerated from the directory listing, all 32 performance columns),
`prep_epc.py` (15 year files, 93 columns, 23,568,263 certificates),
`prep_nl.py` (6,185,693 certificates, 42 columns) and `prep_dpe.py` (three
ADEME generations, field lists read from the API schema endpoint). The only
attacks that consume an existing result object are A8, which is registered as a
rebuild of the paper's own forecasting comparison, and A7's
mortgage-performance leg, which uses the same monthly series.

The Freddie pass reads 40.2 GB of zipped performance files. It was first run
through pandas and then re-run through a pyarrow reader for speed
(`prep_freddie_arrow.py`); the two readers were validated against each other on
a whole vintage (2000Q1, 3,831,867 rows) and agree exactly on every
first-populated month, every monthly loan-month total and every monthly
populated count, so the change of reader carries no change of result.

## 2. Admissibility gate (register section 1)

| attack | CONTROL-FALSE | CONTROL-TRUE | admissible |
|---|---|---|---|
| A1 vs C1 | OVERTURNED | SURVIVES | yes |
| A2 vs C2 | OVERTURNED | SURVIVES | yes |
| A3 vs C3 | OVERTURNED | SURVIVES | yes |
| A4 vs C4 | OVERTURNED | SURVIVES | yes |
| A5 vs C5 | OVERTURNED | SURVIVES | yes |
| A6 vs C6 | SURVIVES | OVERTURNED | **no** |
| A7 vs C7 | OVERTURNED | SURVIVES | yes |
| A8 vs C8 | OVERTURNED | SURVIVES | yes |
| A9 vs C9 | OVERTURNED | SURVIVES | yes |
| A10 vs C10 | OVERTURNED | SURVIVES | yes |
| A11 vs C11 | OVERTURNED | SURVIVES | yes |
| A12 vs C12 | OVERTURNED | SURVIVES | yes |

Eleven of twelve attacks are admissible. A6 is struck from the record with its
claim, per section 1, and C6 is reported as an untestable confound. Neither of
its controls was adjusted.

## 3. Results

| claim | registered statistic | computed | verdict |
|---|---|---|---|
| C1 | G = abs(D1_field) - abs(D1_witness), three registers | 69.32, 96.35, 98.01 pp; witnesses -1.89, -1.51, -1.33 pp | SURVIVES |
| C2 | n_distinct, b over vintages originated at or before 2013 | 1 distinct month (2014-01) over 60 vintages, b = 0.0000 | SURVIVES |
| C3 | m, passing registers of four | 2 (French, Dutch pass; certificate, mortgage-performance fail) | WEAKENED |
| C4 | k, surviving silent births | 2 | OVERTURNED |
| C5 | p_old, p_new by method family | EnergieIndex 0.4916 / 0.0000; Energieklasse 1.0000 / 0.9831 | OVERTURNED |
| C6 | h, p_chance | undocumented movement set is empty | INADMISSIBLE |
| C7 | r = F_observed / F_sorted | 1.000000, 1.000000, 1.000000 | SURVIVES |
| C8 | DM (NW lag 4), MDE_pc | DM 1.1945, MDE_pc 14.78 | SURVIVES |
| C9 | n_new_min over three normalisations | 68 (winning rule N-c) | WEAKENED |
| C10 | q failing rows, d contradictory registers | q = 9 of 9, d = 2 | OVERTURNED |
| C11 | abs(D1_union), rel_med | 1.51 pp, 0.3048 | OVERTURNED |
| C12 | j, symmetric difference | 24 (27 derived against 5 coded) | OVERTURNED |

## 4. Attack by attack

**A1 (C1) SURVIVES.** D1 at the documented event month, 36 months either side:
certificate register +71.21 pp (`mains_gas_flag` Y-share) against a witness of
-1.89 pp; French register +97.86 pp (`surface_habitable_logement` pooled by
exact name over the three published generations) against -1.51 pp; Dutch
register +99.34 pp (`Energiebehoefte`) against -1.33 pp. Every witness is far
inside the 20 pp overturn band and every G clears 55. The three field values
reproduce the register's prior expectations to two decimal places from a
rebuild of the population history, which is a useful independent check on the
paper's own pipeline.

**A2 (C2) SURVIVES.** All 107 origination quarters under `02-datasets/Freddie
Data/` were enumerated from the directory listing and streamed in full, 2.8
billion loan-months. Every one of the 60 vintages originated at or before 2013,
that is every quarter from 1999Q1 to 2013Q4, first populates
`borrower_assistance_status_code` in exactly 2014-01, at loan ages running from
3 to 180 months, so n_distinct = 1 and b = 0.0000 months per origination year.
Over all 107 vintages there are 48 distinct first months and b = 4.93, which is
what a calendar horizon looks like once vintages originated after it are
included. A seasoning mechanism cannot produce one calendar month at fifteen
different cohort ages, so the 2014-01 onset is a backfill horizon of the
September 2020 disclosure and not cohort seasoning.

**A3 (C3) WEAKENED.** Three dating rules were applied to every event-attributed
candidate field in each of the four registers with monthly pre-event history.
The certificate register fails: `mains_gas_flag` and `photo_supply` are dated
2014-12 by all three rules, but `uprn` and `uprn_source` are dated 2012-01,
2012-03 and 2018-07 against a documented November 2021. The
mortgage-performance register fails on all six tested fields, including
`borrower_assistance_status_code`, which every rule dates to 2020-04, the COVID
forbearance surge, five months before the September 2020 release that created
it. The French and Dutch registers pass: their event-attributed fields are dated
2021-07 and 2021-01 by all three rules. m = 2 is the WEAKENED band. The register
admits two attributions of fields to the French and Dutch events; the binding
verdict is the one least favourable to the claim (born fields only, m = 2), and
the inclusive attribution, which also charges retired fields to the event, gives
m = 0 and SURVIVES. Both are printed.

**A4 (C4) OVERTURNED.** Screening all 215 queryable fields of the post-2021
French register produced five silent-birth candidates, of which two survive
recomputation inside the modal `type_batiment` (`facteur_couverture_solaire_n1`
and `cop_generateur_n1_ecs_n1`). k = 2 is inside the overturn band. The claim of
at least five silent mid-version births is not supported once the composition
control is applied field by field.

**A5 (C5) OVERTURNED.** Cross-tabulating populated status against the method
stamp over all 6,185,693 certificates gives `EnergieIndex` on 49.16 per cent of
old-method certificates, not the 95 per cent the claim requires, and on 0.00 per
cent of new-method ones. The second overturn branch does not fire:
`Energieklasse` is populated on 98.31 per cent of new-method certificates, so
the tabulation is reading the field and not the stamp. The retirement is
complete going forward and the field was never universal going back.

**A6 (C6) INADMISSIBLE.** Every one of the 23 movements of 5 pp or more found by
sup-F across the 42 Dutch columns lies within one month of the register's single
chronology entry, so the undocumented set is empty. The registered CONTROL-FALSE
replaces the undocumented months and therefore inherits cardinality zero, and
the registered CONTROL-TRUE supplies one month, at which the smallest attainable
p_chance is 0.19, above the 0.10 overturn threshold. Nothing was adjusted. C6 is
untestable in this register, and the finding behind it, that no movement of 5 pp
or more in the Dutch register is undocumented, is worth reporting in its place.

**A7 (C7) SURVIVES.** r = 1.000000 exactly for all three step-from-zero
registers: the observed arrangement attains the permutation supremum, so the
permutation p is degenerate and no break-test inference is available. The
mortgage-performance register, reported separately as registered, gives
r = 0.6455, which is what a series that does not step from a structural zero
looks like and shows the ratio is not an identity of the code.

**A8 (C8, null) SURVIVES.** Rebuilt under the paper's own 15 per cent trimming
rule, the real-time monitor cannot flag the 2014-01 break until origin 2016-06,
which is the first admissible origin. Over 70 one-step forecasts the naive
pipeline's RMSFE is 10.58 per cent higher, DM with Newey-West lag 4 is 1.1945,
below 1.645. The stationary bootstrap puts the minimum detectable effect at 80
per cent power at MDE_pc = 14.78 per cent, inside the 25 per cent band, so the
null is informative rather than empty. Both branches of the condition were
exercised: adding 0.006 to the naive absolute error lifts DM to 2.6953.

**A9 (C9) WEAKENED.** New-name counts are 88 raw, 74 under slug normalisation
and 68 once `derived_`-prefixed and `_name`-suffixed columns are dropped from
both years. n_new_min = 68 sits in the WEAKENED band: the 2018 rule adds a large
block of names under every normalisation, but not the 80 the claim asserts.

**A10 (C10) OVERTURNED.** All nine chronology event rows fail the documentary
check: not one carries a verbatim quote or a document date anywhere in the
object, and the workspace sweep finds contradictory event dates in two registers,
including the known instance the register said the attack must find unaided
(`SPEC.md` line 26 records the property-reference release as November 2020 and
`STAGE0.md` line 91 as November 2020, against the chronology's November 2021).
q = 9 and d = 2 against thresholds of 3 and 1. The date sweep is deliberately
loose, flagging any month-year token on a line naming an event's fields, so some
of its hits are adjacent facts rather than contradictions; the verdict does not
depend on it, because q = 9 overturns on its own.

**A11 (C11) OVERTURNED.** The union repair passes its first half and fails its
second. D1 on the union series at 2021-07 is -1.51 pp, comfortably inside the
5 pp band, so pooling on the union does remove the manufactured shift. But on
the transition months where both registers are populated the median areas
diverge: 67.0 against 71.2 m2 in 2021-07, 53.65 against 70.0 in 2021-08, 61.9
against 71.0 in 2021-09 and 81.6 against 70.8 in 2021-10, giving rel_med =
0.3048 against a 0.15 overturn threshold. The two names are not shown to carry
the same construct where the claim is testable, so the recommended remedy is not
validated as a same-construct join.

**A12 (C12) OVERTURNED.** The registered age-versus-calendar concentration rule
classifies 27 of the 32 performance columns as `lifecycle_mechanical`, because
across 107 quarterly vintages almost every column is populated at loan age zero
to three months while its first populated calendar month moves with the vintage.
The paper's coded set, read from the chronology as the register requires, has
five members (`mi_recoveries`, `net_sale_proceeds`, `zero_balance_removal_upb`,
`delinquent_accrued_interest` named verbatim, plus `cumulative_modification_cost`
by the entry's own 2000-2001 population-birth clause). j = 24 against an overturn
threshold of 5. The verdict does not depend on how generously the coded set is
read: with 27 derived members, any coded set of at most 14 fields, which is the
largest figure the paper's own record uses, leaves j at 13 or more. The rule as
registered does not mechanise the lifecycle label; it fires on every column that
is present from each vintage's first month.

## 5. Deviations from the register, with reasons

1. **D1 split point.** The register defines D1 as "the difference of post-event
   and pre-event segment means ... inside a local window of 36 months either
   side of the event month". It is implemented as a split at the DOCUMENTED
   EVENT MONTH, with that month in the post segment, rather than at a detected
   break. This is the plain reading and it removes a detection step from the
   estimator. It reproduces the paper's published D1 values exactly.
2. **Certificate-register pre-window.** The E&W EPC extract on disk begins at
   lodgement month 2012-01, so the pre-event segment for the 2014-12 event is 35
   months rather than 36. The window is truncated by data availability, not by
   choice, and the realised segment lengths are printed in the results object.
3. **A4 queryable fields.** "Every queryable field" is derived from the ADEME
   schema listing as those fields on which the register has not disabled exact
   value filtering (`x-capabilities.index` false); `_exists_` queries on the
   others are rejected by the API with HTTP 400. Fifteen fields of the post-2021
   register are excluded on that ground and are listed in the prep object.
4. **A11 medians.** The API's `metric_agg` does not support a median on these
   fields, so raw values were paginated out of the `lines` endpoint and the
   median computed exactly client-side, for the real run and both controls
   alike.
5. **A8 MDE convention and its CONTROL-TRUE.** The minimum detectable effect is
   computed with the noise drawn by stationary bootstrap from the DEMEANED loss
   differential and the effect supplied as the added constant, so the observed
   effect is not counted twice; the literal alternative would report a smaller
   MDE and a weaker null. Note also that the registered CONTROL-TRUE, in which
   the reset never fires, makes the two pipelines identical, so its loss
   differential is exactly zero and its MDE branch is degenerate (MDE_pc = 0.0).
   It still discriminates in the DM branch and returns SURVIVES as registered,
   and it was not adjusted.
6. **A10 sweep scope.** The repository-wide date sweep excludes `attacks/` and
   `code/v2/`, which are this protocol's own documents rather than the paper's
   record; including them could only add contradictions, so the exclusion is
   conservative for the paper. Verbatim-quote checking has no stored document
   corpus to check against because no row carries a quote; the check fails at
   the earlier condition and the failure is reported as such.

## 6. Paper-level outcome under register section 5

Read mechanically, with no judgement added.

- **"C1, C2 and C3 are the paper."** None of the three is OVERTURNED. C1 and C2
  SURVIVE and C3 is WEAKENED, so the paper stands as a measurement result, with
  its cross-register dating claim reduced from at least three registers of four
  to two of four. The two registers that do misdate, the certificate and
  mortgage-performance registers, are the two whose events are backfilled, which
  is the mechanism the paper is about.
- **C7 and C10 are integrity claims, and an OVERTURNED verdict on either is a
  withdrawal.** C7 SURVIVES. C10 is OVERTURNED: no chronology row carries a
  verbatim quote or a document date, and the workspace contradicts itself on the
  certificate register's property-reference date. The five-register schema
  chronology cannot be offered as a documented citable appendix on this
  evidence.
- **C4, C5, C6, C9, C11 and C12 are supporting; two or more OVERTURNED withdraws
  the supporting census.** Four are OVERTURNED (C4, C5, C11, C12), one is
  WEAKENED (C9) and one is untestable (C6). The supporting census is withdrawn
  and what remains is the three demonstrations plus the join.
- **C8 is a null and carries no weight either way.** It SURVIVES as an
  informative null: MDE_pc = 14.78 per cent is well inside the 25 per cent band,
  so the design would have detected a materially larger cost and did not. The
  register's recommendation to retarget off the International Journal of
  Forecasting is untouched by this run, because a null is what the forecasting
  leg now is.

What survives, stated positively: an administrative field born mid-window
manufactures a level shift of 71 to 99 pp in a naively pooled series while a
same-construct witness moves less than 2 pp, in three registers in three
countries; the mortgage register's onset is a calendar backfill horizon shared by
all sixty pre-horizon vintages at ages 3 to 180 months; population history alone
misdates the documented event in two of four registers; the break statistic on a
series stepping from a structural zero is degenerate, so the magnitude is the
finding and no inference is available; and the forecasting cost of the naive
window reset is a well-powered null.
