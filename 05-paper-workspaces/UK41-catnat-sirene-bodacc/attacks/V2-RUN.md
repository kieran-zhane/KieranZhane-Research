# UK-41 v2 run log, ANALYST

Run 2026-08-06 under adversarial protocol v2 against attacks/ATTACK-REGISTER-V2.md.
Shared venv, SEED=0, 400 commune-cluster bootstrap draws, deterministic, no new
downloads, no falsification condition altered. Python 3.13.11, numpy 2.4.6.
Scripts: code/v2/{lib_v2,preflight,a1_universe,a2_misassign,a3a4_wedge,a5_null,
a6_closure,consolidate}.py. Machine-readable output: results/v2_results.json and
results/v2/*.json.

## Preflight (register Part 2, common notes 1 and 2)

- Epoch pinned: all integer date columns are days since 1970-01-01. catnat_acts
  deb_days minimum and maximum map to 1982-08-15 and 2026-05-09, as required.
- S3 cell definition, taken verbatim from the headline script and not redefined:
  NAF section (22 levels, X for unclassified) by age band at window start
  (0 to 5y, 5 to 15y, 15 to 30y, 30y and over) by commune-size band of the
  exposure commune (establishments alive 2023-07-01: under 100, 100 to 499,
  500 to 4,999, 5,000 and over), with the control rate direct-standardised to the
  exposed cell distribution and cells covered in both arms only.
- Reproduction on the flood-2023 clean establishment cut: 310 populated cells,
  367,048 exposed rows, Delta_etab -0.04034103, Delta_siege -0.36089974, wedge
  +0.32055871, bootstrap interval -0.70346 to +0.57610. All identical to the
  frozen values to machine precision, so the v2 machinery is the frozen estimand.

## Verdict table

| attack | claim | control claim-false (must OVERTURN) | control claim-true (must SURVIVE) | admissible | verdict on real data |
|---|---|---|---|---|---|
| A1 | C1 | SURVIVES | SURVIVES | NO | INADMISSIBLE |
| A2 | C2 | OVERTURNED | SURVIVES | yes | SURVIVES |
| A3 | C3 | OVERTURNED | OVERTURNED | NO | INADMISSIBLE |
| A4 | C4 | OVERTURNED | SURVIVES | yes | OVERTURNED |
| A5 | C5 | OVERTURNED | SURVIVES | yes | SURVIVES |
| A6 | C6 | OVERTURNED | SURVIVES | yes | SURVIVES |

Claim status: C1 dropped (no admissible test), C2 survives, C3 dropped (no
admissible test), C4 overturned, C5 survives, C6 survives.

## A1 against C1, universe filter

Both controls were built from the frozen universe and run before the real
permissive build, as registered.

Claim-false control (40 per cent of exposed event-carrying rows moved into the
missing-creation state, 1,264 rows): Delta_frozen -3.4278, Delta_perm -3.4278,
gap 0.0000, verdict SURVIVES. Required OVERTURNED.

Why it cannot fail: the reinstated rows are placed in the age-unknown band, which
exists only in the exposed arm because only exposed rows were moved. The matched
estimand keeps cells populated in both arms, so all 1,264 reinstated rows are
uncovered and silently dropped. Covered exposed rows are 365,784 in both
universes. The attack is structurally blind to outcome-dependent missingness
confined to one arm, which is exactly the confound it was registered to test.
Per register Part 3 the attack is deleted and C1 is dropped.

Claim-true control (missingness completely at random at 7.84 per cent, 1,747,962
rows): Delta_frozen -0.1050, Delta_perm -0.0413, gap 0.0637, SURVIVES as
required.

Recorded but not a verdict, since the attack is inadmissible: the register's
premise that 7.84 per cent of rows are dropped for a missing creation date alone
does not survive contact with the funnel. Of 43,700,154 census rows, 3,417,249
have a valid commune and no creation date; 2,900,191 of those also pass the
closed-row rules; 64 are still alive on 2021-01-01. Every missing-creation row is
a closed establishment and the median closure date is 1988-12-19. The permissive
universe therefore adds 64 rows, 7 in exposed communes and 24 in control
communes, none carrying an opening event, and Delta_perm is -0.0403403 against
Delta_frozen -0.0403410.

## A2 against C2, misassignment share

Claim-false control (15 per cent of rows in a Paris parent commune with the seat
in a Paris arrondissement code): m_raw 0.1496, x_raw 0.1496, m_corrected 0.0000,
x_corrected 0.0000, OVERTURNED as required.
Claim-true control (13 per cent of seats sent to control communes in another
department): m_corrected 0.1287, x_corrected 0.1287, SURVIVES as required.
Attack admissible.

Real data, 367,048 exposed flood-2023 clean rows alive at the window start:
m_raw 0.12404, x_raw 0.05226 (both reproduce the frozen values exactly);
5,094 rows dropped by the stale-code rule; m_corrected 0.11172,
x_corrected 0.04077. Threshold: OVERTURNED below 0.030 on x or 0.080 on m,
WEAKENED for x in [0.030, 0.040). Verdict SURVIVES, with x_corrected 0.0008
above the WEAKENED boundary.

Decomposition. The arrondissement collapse on its own changes m by nothing at
all (0.12404 before and after), because no exposed row has an establishment and a
seat in two arrondissements of the same city. The whole correction comes from
step (ii): after collapsing, the parent codes 75056, 69123 and 13055 are
themselves absent from commune_size.parquet, so 5,094 rows, of which 5,088 were
misassigned, are dropped rather than merged. Applying (ii) to the raw codes
instead gives m 0.12244 and x 0.05235. Both orderings are reported; the verdict
uses the registered order.

Note for the record, independent of the verdict: 0.183 per cent of exposed rows
have no seat row at all and are counted inside the 12.40 per cent as "seat
differs". The frozen headline reports that share as 0.00 per cent, which is
wrong. Removing them leaves m at 12.22 per cent raw, still far above the 0.080
threshold, so C2 is unaffected.

## A3 against C3, wedge magnitude. INADMISSIBLE

Claim-false control (12.4 per cent of exposed rows relabelled to uniformly drawn
control communes, true wedge zero): omegas +0.092, +0.121, +0.041; paired
intervals cover zero in 2 of 3 cohorts; permutation p 0.34. OVERTURNED as
required.

Claim-true control (the event-carrying exposed rows sent out of the exposed arm,
topped up at random to 12.4 per cent): omegas +8.948, +10.145 and -0.874, all
three paired intervals exclude zero, but the permutation p is 0.2725 and the
registered condition overturns on p above 0.10. Verdict OVERTURNED where
SURVIVES is required.

Why part (b) cannot return a small p on a true claim: under the claim-true
construction every relabelled row is sent to a control commune, so permuting
destinations among the misassigned rows never changes which rows leave the
exposed arm. The only movement left is which control size band a row lands in.
The null interval is +8.9410 to +8.9511 against an observed +8.948, so the
p-value is a coin toss on rounding noise. An attack that returns OVERTURNED on a
case built to make the claim true is non-discriminating. Per register Part 3 it
is deleted and C3 is dropped.

Diagnostics recorded for the ADVERSARY, not verdicts. Part (a) taken alone does
pass both controls: it would return OVERTURNED on the claim-false case (2 of 3
covering zero) and SURVIVES on the claim-true case (0 of 3). On the real data
part (a) gives omega +0.3206 (-0.025 to +0.643) for flood-2023, +0.3422 (-0.092
to +0.836) for flood-2022 and -0.3216 (-1.764 to +0.499) for drought-2022, so 3
of 3 paired intervals cover zero. The destination-permutation null on the real
data is centred at +0.2868 (+0.249 to +0.324) against an observed +0.3206, so 89
per cent of the headline wedge is reproduced by reassigning the same 45,530 rows
at random. Both diagnostics point the same way as U1 in the register: omega is
large mostly because 12.4 per cent of rows change arm, not because the seat
concept carries information. C3 has no admissible test and, on the sub-part that
is discriminating, no support either.

## A4 against C4, wedge sign

Claim-false control: D interval -0.062 to +0.151, sign disagreement 0.095,
OVERTURNED as required. Claim-true control (flood-2023 wedge about +9, drought
mirror about -0.9): D interval +9.087 to +10.573, sign disagreement 1.000,
SURVIVES as required. Attack admissible.

Real data: D = omega(flood-2023) minus omega(drought-2022) has a paired interval
of -0.227 to +1.997, which includes zero, and the sign-disagreement share over
the 400 draws is 0.61 against the 0.90 floor. Both branches of the falsification
condition fire. Verdict OVERTURNED.

Bootstrap coupling, recorded as the register requires: the two exposed commune
sets are disjoint (overlap 0 of 5,658 union communes), so one multinomial over
the union gives shared communes an identical weight by construction and the two
cohorts independent weights. The control arm is the same 22,910 communes
resampled once per draw and shared across cohorts.

## A5 against C5, the precise null

Duration source. date_fin was re-read from catnat_gaspar_2026-07-08.csv inside
gaspar.zip and joined on code_commune, lib_risque_jo and date_debut. 2,181
flood-2023 acts joined, zero with a missing date_fin, median duration 11 days,
p90 23 days. Of the 845 clean communes, 335 are long (maximum act duration 7 days
or more) and 510 short; none is unclassified.

Claim-false control (+3.0 per 1,000 planted in long-duration communes only, 242
event-free rows converted inside an 81,382-row stratum): Delta_long +3.215
(+2.408 to +3.996),
Delta_short -0.121,
cut (b) +0.985 and cut (c) +1.205 also fire. OVERTURNED as required.
Claim-true control (duration label permuted at random, nothing planted):
Delta_long -0.460, Delta_short +0.125, cuts (b) and (c) unchanged, no cut above
+0.58. SURVIVES as required. Attack admissible.

Real data, all four cuts computable:

| cut | Delta per 1,000 | 95 per cent interval | scale |
|---|---:|---|---|
| (a) long duration, 7 days or more | +0.242 | -0.624 to +0.973 | 335 communes |
| (a) short duration | -0.121 | -1.043 to +0.557 | 510 communes |
| (b) controls purged of any 2016 to 2020 act | +0.326 | -0.510 to +0.949 | 16,140 controls |
| (c) controls purged of flood-2023 departments | +0.546 | -0.170 to +1.210 | 3,702 controls |

Paired long minus short +0.362 (-0.795 to +1.480). Every computable cut is at or
below the registered +0.58 bound and every interval covers zero. The pre-declared
NOT COMPUTABLE escape was not invoked: cut (c) leaves 3,702 controls against the
2,000 floor. Verdict SURVIVES.

## A6 against C6, closure margin

Claim-false control (20 per cent of exposed post-window closures re-dated to just
before the window): Delta_restricted -15.334, far outside the frozen interval,
OVERTURNED as required. Claim-true control (same share re-dated symmetrically in
both arms): Delta_restricted -0.182, inside, its own interval covering -2.46,
1 January gap -0.046 points, SURVIVES as required. Attack admissible.

Real data. Restricting closure to rows whose parent legal unit is also ceased in
ul_slim (13,080,910 ceased legal units of 29,803,585, matching 4,034,922
universe rows) gives Delta_restricted +0.131 (-3.867 to
+4.341) against the frozen unrestricted -2.4547, which the run reproduces
exactly. +0.131 is inside the frozen interval -7.17 to +1.87 and the restricted
interval covers -2.46, so the WEAKENED branch does not fire either. Bulk-dating
signature: 1 January closures are 1.315 per cent of exposed post-window closures
and 1.320 per cent of matched control closures, a gap of -0.004 points against
the 5.0-point threshold; month-start closures are 11.99 and 11.74 per cent, a gap
of +0.255 points. Verdict SURVIVES.

## Deviations and implementation choices

1. A5 duration window. The register fixes the join keys but not which acts define
   a commune's duration. Flood acts with an event start in calendar 2023 were
   used, matching the cohort definition in 04_g1_panel.py. Noted because
   07_g2_support.py's RQ4 audit selects acts from calendar 2022 through an
   off-by-one-year window (win_days("post")[0] minus 365 to minus 1); that window
   was not reproduced. RQ4 is dropped in any case.
2. A1 control anchor. The registered condition names Delta_frozen = -0.040. In
   the two controls the frozen universe is itself perturbed, so each control is
   judged against its own recomputed Delta_frozen. The real run uses -0.040
   exactly as registered.
3. A6 matched control arm. "Matched control arm" is implemented as control-commune
   rows inside cells covered by both arms, unweighted. The cell-standardised
   variant is reported beside it (1 January gap -0.193 points) and does not change
   the verdict.
4. A3 and A4 controls were run in one pass over a single perturbed seat column.
   The drought-2022 arm therefore carries the mirror-image relabelling that A4's
   claim-true control requires. A3's verdict is unaffected: its p-value is
   computed on flood-2023 only, and the drought interval excludes zero under
   either relabelling.
5. A2 applies (i) then (ii) in the registered order. Because the collapsed parent
   codes are themselves absent from the live code list, step (ii) drops the
   Paris, Lyon and Marseille rows rather than merging them. The alternative
   ordering is reported alongside and does not change the verdict.

## Live errors found outside the register

- The reported MDE of 0.43 per 1,000 is not consistent with the design's own
  inference. The bootstrap standard error of the headline excess is 0.3356 per
  1,000, so a two-sided 80 per cent power MDE is 0.94 per 1,000, and the
  bootstrap half-width is 0.64. Every sentence resting on 0.43 overstates
  precision by roughly a factor of two. The bound on the null must be quoted from
  the interval, +0.58.
- The frozen headline reports "no siege row" at 0.00 per cent of exposed rows.
  The true share is 0.183 per cent, and those rows are counted as "seat differs"
  inside the 12.40 per cent.
- The RQ4 administrative-lag audit computes its quantiles on 2022 flood acts, not
  2023, through the off-by-one-year window noted above.

## Withdrawal sweep (register Part 3)

Surviving instances of dropped material, counted as matching lines:

| phrase or number | RESULTS.md | SPEC.md | STAGE0.md | MANUSCRIPT.md |
|---|---:|---:|---:|---:|
| MDE bound 0.43 | 7 | 0 | 0 | 12 |
| least-favourable cut +0.48 | 3 | 0 | 0 | 6 |
| drought difference-in-differences +0.265 | 1 | 0 | 0 | 2 |
| seat-only "protective" reading | 3 | 0 | 0 | 6 |
| the wedge as a result | 3 | 3 | 3 | 15 |
| never-ever control cut +3.017 | 1 | 0 | 0 | 2 |

None of these documents has been rebuilt. With C1 and C3 dropped and C4
overturned, the entire address-artefact arm and the MDE precision language must
come out of RESULTS.md and the manuscript before either is quoted again.

## What is left

C2, C5 and C6 survive on attacks that pass a two-sided control. That is a data
descriptor (how often the seat and establishment communes disagree, and how often
the disagreement crosses a treatment boundary) plus a well-powered null (no
detectable insolvency excess after certified flooding, upper bound +0.58 per
1,000, agreeing on the broader administrative-closure margin). The wedge arm,
which carried the paper's first-class result, has no admissible test and no
support from the one sub-part of its attack that discriminates.
