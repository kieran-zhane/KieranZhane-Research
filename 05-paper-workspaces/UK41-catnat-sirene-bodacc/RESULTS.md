# UK-41 RESULTS - a three-register linkage of French catastrophe certification, and what it can measure

Rebuilt 13 August 2026 to the adjudicated outcome of adversarial protocol v2. The
governing record is `attacks/ATTACK-REGISTER-V2.md` with its round-2 amendment,
run in `attacks/V2-RUN-ROUND1.md` (round 1) and `attacks/V2-RUN.md` (round 2, which
governs). Round 2's verdicts are: K1 overturned, K2 dropped for want of an
admissible test, K3 survives, K4 survives. Everything the two rounds removed is
listed in `attacks/WITHDRAWN.txt` and swept for repository-wide.

Every number below is computed by the pipeline in `code/` and `code/v2/` on real
downloaded data (provenance in `data/raw/MANIFEST.md`). SEED=0, deterministic; the
only stochastic elements are the seeded 400-draw resampling schemes. Nothing is
carried over from an earlier stage without recomputation.

Scripts, in order: `00_stage0.py` (the gate), `02_g1_bodacc.py`, `03_g1_sirene_extra.py`,
`04_g1_panel.py` (the frozen panel uk41-panel-1.0.0), then the v2 attack scripts
`code/v2/{lib_v2,lib_r2,a7_misassign,a8_clustering,a9_closure,a10_wedge}.py`, then
`code/v2/envelope_check.py` (the specification envelope) and
`code/v2/vintage_check.py` (the vintage audit). Machine-readable outputs under
`results/` and `results/v2/`; the frozen panel under `data/processed/panel/`.

Altitude, binding on every number: this is a measurement paper about what a
three-register linkage of state catastrophe certification to a firm census and an
insolvency record can and cannot measure. It makes no causal claim about disasters,
and after round 2 it makes no substantive claim about firm failure at all.

---

## The certified claim set

Four claims were carried into round 2. Two survive their attacks, one is
overturned, one has no admissible test.

| claim | statement tested | attack | verdict |
|---|---|---|---|
| K1 | misassignment share is at least 8 per cent on m and 3 per cent on x, in every cohort and handling | A7 | OVERTURNED |
| K2 | the insolvency null and its upper bound | A8 | no admissible test, claim dropped |
| K3 | the administrative-closure margin, bounded rather than signed | A9 | SURVIVES |
| K4 | the seat-join discrepancy is arm reassignment, not seat information | A10 | SURVIVES |

Both surviving attacks passed a two-sided control before they were run on real
data. A7 and A8 also printed register geometry on the way through, and that
geometry is a descriptor the paper may quote even though K1's registered
thresholds failed.

## Finding 1 - the linkage exists, at census scale, from open data

Three open French registers, no account at any source. GASPAR yields 247,701
certification acts at commune by peril by episode grain over 34,699 communes, with
event starts from 1982-08-15 to 2026-05-09. SIRENE's 43,700,154-row establishment
census reduces to a 22,294,044-row alive-window universe carrying both the physical
establishment commune and the legal-seat commune of the parent legal unit. BODACC
yields 769,512 collective-procedure notices reducing to 242,120 deduplicated
opening judgments. Total network usage was 1.31 GB against a self-imposed 2 GB cap.
The universe spans 35,180 communes, of which 12,271 carry a CatNat act of some
peril over 2021 to 2025 and 22,910 carry none and form the primary control set.

Cohorts are calendar-anchored: flood-2023 has 1,480 communes of which 845 are
clean, flood-2022 has 749 of which 509 are clean, and drought-2022 has 6,903 of
which 4,813 are clean, clean meaning no other CatNat act in the two years before
certification.

## Finding 2 - the register geometry, quoted as a band because K1 failed

A7 evaluated the misassignment share over a programmatic 2 x 2 x 3 factorial of
no-seat handling, stale-code handling and cohort, and printed all twelve cells.
Two shares: m, the share of exposed establishment rows whose legal-seat commune
differs from their own commune; and x, the share whose seat lies inside the control
set, which is the part that moves a row across the treatment boundary.

| quantity | band over the twelve printed cells | minimum at | maximum at |
|---|---|---|---|
| m, seat commune differs | 0.10469 to 0.11336 | flood2022, no-seat B, code D | flood2023, no-seat A, code C |
| x, seat inside the control set | 0.02730 to 0.04077 | flood2022, no-seat A, code D | flood2023, no-seat B, code C |

K1 as registered required m at or above 0.080 and x at or above 0.030 in every
cell. The m half holds comfortably everywhere. The x half does not: the flood-2022
cohort puts 0.02730 of seats inside the control set, below the 0.030 floor, so the
claim as registered is OVERTURNED and no narrower restatement was admissible in
that round. The band above is therefore reported as a printed descriptor of the
register, not as a claim with a floor under it.

Two further descriptors, both printed by A8 and neither carrying a verdict. The
share of exposed rows whose SIREN has establishments in more than one commune is
0.19512, and those firms contribute 0.32342 of the exposed openings: 344,182
distinct SIRENs over 367,048 exposed rows, a mean of 1.0664 rows per SIREN and a
maximum of 276. Rows with no seat row at all are 0.183 per cent of the flood-2023
cohort, 0.066 per cent of flood-2022 and 0.228 per cent of drought-2022. The frozen
G2 headline reported that share as zero, which was wrong, and the corrected figures
are these; the earlier figure is withdrawn.

## Finding 3 (K4, SURVIVES) - the seat address carries almost no information

The discrepancy between an estimate joined on the legal-seat commune and the same
estimate joined on the physical establishment commune is dominated by the
mechanical fact that a fixed share of rows change arm, not by anything the seat
address knows. A10 tests this by permuting destination communes at random across
the same misassigned rows and asking how much of the observed discrepancy survives.

On real data, 45,530 exposed rows carry a seat commune different from their
establishment commune. The observed discrepancy is omega = +0.32056 per 1,000.
Permuting destinations across those same rows, 400 SEED=0 draws, gives a null mean
of +0.28678 with a 2.5 to 97.5 range of +0.24936 to +0.32390. The ratio R of null
mean to observed is 0.8946 against a registered SURVIVES floor of 0.70: 89.5 per
cent of the discrepancy is reproduced by reassigning the same rows at random.

The paired commune-cluster intervals on omega cover zero in three cohorts of three:
flood-2023 +0.32056 (-0.0250 to +0.6428), flood-2022 +0.34221 (-0.0922 to +0.8359),
drought-2022 -0.32157 (-1.7636 to +0.4988). The attack's own controls behave: on a
world built so the claim is false, R falls to 0.2112 and every paired interval
excludes zero; on a world built so it is true, R is 0.8636 and all three cover zero.

This is a negative measurement result and it is stated as one. Choosing the seat
join over the establishment join moves an estimate, but the movement is what
reassigning a tenth of the sample at random would produce anyway.

## Finding 4 (K3, SURVIVES on its registered grid) - the closure margin on six cells

A9 evaluated the administrative-closure margin on a 2 x 3 grid, outcome by control
set, with two resampling schemes, and mapped the verdict against a registered
reference of +7.35 per 1,000. Every computable point estimate is at or below that
reference, so the verdict is SURVIVES. No direction is attached to any point
estimate: the two outcome definitions straddle zero.

| control set | outcome | excess per 1,000 | commune-cluster 95 per cent | SIREN-cluster 95 per cent |
|---|---|---:|---|---|
| primary (22,910) | any closure | -2.4547 | -7.172 to +1.872 | -3.652 to -1.333 |
| primary (22,910) | parent ceased | +0.1314 | -3.867 to +4.341 | -0.854 to +1.164 |
| purge 2016-2020 (16,140) | any closure | -0.6263 | -6.041 to +3.397 | -1.903 to +0.513 |
| purge 2016-2020 (16,140) | parent ceased | +2.1838 | -2.657 to +6.279 | +1.015 to +3.246 |
| department purge (3,702) | any closure | -0.4548 | -6.173 to +4.754 | -1.777 to +0.778 |
| department purge (3,702) | parent ceased | +1.8778 | -3.124 to +6.688 | +0.733 to +2.995 |

The maximum upper endpoint over the twelve intervals is +6.6877 per 1,000, at the
department-purge parent-ceased cell under the commune-cluster scheme. The
SIREN-cluster intervals are narrower than the commune-cluster ones on this margin,
the opposite of what firm-level clustering usually implies, so closure risk here is
more strongly clustered by commune than by firm.

## Finding 5 (new) - the envelope, and why the six cells are not a bound

Six cells are not a specification space. `code/v2/envelope_check.py` derives the
space from the pipeline's own source with `_shared-tools/candidate_space.py`: seven
dimensions (window, join, cohort, clean rule, control set, outcome, matching rung),
1,440 product cells, 672 inadmissible under two written rules, 768 admissible and
all 768 evaluated. Before enumerating anything it reproduces A9's base cell through
its own statistic: the point estimate -2.454716422322284 and the interval
-7.172030426825327 to +1.8723024307615839, both to an absolute difference of
0.000e+00.

| quantity | value per 1,000 | 95 per cent commune-cluster | winning cell |
|---|---:|---|---|
| minimum over the full derived space | -24.9817 | -44.0932 to -7.0673 | D_window=post_ext, D_join=commune, D_cohort=flood2023, D_clean=True, D_control=purgedept, D_outcome=any, D_rung=S0_raw |
| maximum over the full derived space | +25.3755 | +13.0589 to +34.4397 | D_window=post_ext, D_join=commune, D_cohort=flood2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S0_raw |
| minimum inside the fully matched sub-space, 192 cells | -6.5948 | -11.3452 to -1.9293 | D_window=post, D_join=commune, D_cohort=flood2022, D_clean=True, D_control=primary, D_outcome=any, D_rung=S3_full |
| maximum inside the fully matched sub-space, 192 cells | +8.5570 | +4.6775 to +12.1088 | D_window=post_ext, D_join=siege_commune, D_cohort=drought2022, D_clean=False, D_control=purge1620, D_outcome=any, D_rung=S3_full |

A one-at-a-time star through A9's base cell touches 13 of the 768 cells, 1.69 per
cent of the space, and spans -10.1982 to +0.8316. The true minimum sits outside it,
lower by 14.7835; the true maximum sits outside it, higher by 24.5439. Against
A9's own six-cell grid, which spans -2.4547 to +2.1838, the true minimum is 22.5270
lower and the true maximum 23.1917 higher. Over the 768 cells, 68 exceed the +7.35
reference and 34 fall below -7.35.

A9's verdict stands where A9 made it, on the six cells and two schemes it
registered; this envelope computes point estimates over the product and does not
re-adjudicate it. What the envelope settles is scope. The closure margin is bounded
near zero on the cells that were looked at, and it is not bounded near zero over the
space, so no sentence in this paper attaches the six-cell result to the family.
Both full-space extremes sit at the unmatched rung S0_raw and at the three-year
window; the fully matched sub-space of 192 cells is four times tighter, which is a
defence of the matching rather than of the bound.

## Finding 6 (new) - vintage displacement on the closure outcome

Every window in this design is dated from one SIRENE stock, the vintage of
2026-07-01, so a period label is also a label on that vintage's recording state.
`code/v2/vintage_check.py` measures two things that make the confound concrete.

Recorded closures in the frozen panel run 1,096,324 in 2021, 1,047,521 in 2022,
1,288,601 in 2023, 1,511,641 in 2024 and 1,305,314 in 2025, with a truncated
412,483 in the 2026 stub that ends at the vintage. And SIRENE dates a large and
highly variable share of closures onto 31 December: 227,303 in 2021, 83,620 in
2022, 335,802 in 2023, 507,391 in 2024 and 232,738 in 2025, which is 7.98 to 33.57
per cent of that year's closures. The single largest day in the panel carries
507,391 closures.

Neither figure is a verdict, and no cell is deleted because of them. They are the
most plausible mechanism behind the envelope's width at the three-year window, and
they mean that a window boundary in this design is an out-of-time displacement as
well as a date.

---

## What is no longer claimed, and the three different reasons

These are different findings and are not interchangeable.

Overturned by an admissible attack. K1, the misassignment share stated with a floor
under both m and x. A7 passed both its controls and the x half failed on the
flood-2022 cohort. The band in Finding 2 replaces it.

Dropped for want of an admissible test. K2, the insolvency null and its bound. A8
failed its own claim-true control, returning WEAKENED where SURVIVES was required,
because the boundary had been frozen from an observed interval endpoint that a
deliberately widening procedure cannot clear. Under Part 3R the attack is deleted
and the claim goes with it; there is no third round. The insolvency arm is
therefore retired, dated 6 August 2026, naming A8 as the attack that ended it. Real
numbers from that run are archived in `results/v2/a8.json` marked as carrying no
verdict, and they are not quoted anywhere in the paper.

Not sourceable, which is not a withdrawal. The refusal margin. Certification
requires a commune request and a severity finding, so exposure is selected on
damage, and the refusal record that would break the selection is not in the open
register: the eight GASPAR member files carry grants only, with no decision,
refusal or non-recognition field, re-pinned twice against the frozen vintage. That
is a statement about what the register publishes, not a claim this paper retracted.

Withdrawn with the arms they belonged to, and swept for repository-wide: the
address wedge as a magnitude result and as a signed result, the least-favourable
cut and its grid, every sentence resting on a minimum detectable effect as a bound,
also withdrawn, the never-ever-certified control cut, and with it the drought
difference-in-differences carried as marginal, the administrative-lag audit in full,
and the reported no-seat share of zero. The strings are in `attacks/WITHDRAWN.txt`.

## Provenance, caveats and known limits

- Data. GASPAR CatNat acts (Georisques, gaspar.zip vintage 2026-07-08, Licence
  Ouverte); SIRENE StockEtablissement and StockUniteLegale (INSEE via data.gouv.fr,
  stock of 2026-07-01, read by HTTP range requests, Etalab licence); BODACC
  procedures collectives 2021-2025 (DILA OpenDataSoft, Licence Ouverte 2.0). Bytes,
  sha256, vintages and the French-to-English field mapping in
  `data/raw/MANIFEST.md`.
- One vintage. There is one SIRENE stock, one GASPAR export and one BODACC window
  on disk, so no cell of any space here varies the vintage. Finding 6 measures what
  that costs; it cannot be removed without a second download.
- Coarseness. Commune-level certification against establishment-level outcomes
  cannot resolve within-commune exposure, and near-universal ever-certification
  forbids any treated-versus-never framing.
- Depth. BODACC portal depth begins in 2008, so the register's forty-four-year span
  supports the certification descriptives and the closure margin but not a
  multi-decade insolvency census. The insolvency arm is retired in any case.
- Determinism. SEED=0 throughout. The envelope reproduces A9's base cell point and
  interval exactly, and A7 under one handling reproduces round 1's corrected shares
  exactly, which is how the two rounds are tied to the same estimand.

## What the abstract can carry

France certifies natural catastrophes by legal act, and this paper releases the
first open three-register join of that system to the establishment census and the
insolvency record: 247,701 GASPAR acts, a 22,294,044-row establishment universe
carrying both the physical and the legal-seat address, and 242,120 deduplicated
BODACC opening judgments, from 1.31 GB of open data requiring no account anywhere.
What the linkage can measure is register geometry: the seat commune differs from
the establishment commune for 0.10469 to 0.11336 of exposed rows and lies inside the
control set for 0.02730 to 0.04077 of them, and 0.19512 of exposed rows belong to
firms spanning several communes, which contribute 0.32342 of the events. What it
cannot measure is anything the seat address adds: permuting destinations at random
across the same 45,530 misassigned rows reproduces 89.5 per cent of the seat-versus
establishment discrepancy, and the discrepancy itself covers zero in three cohorts
of three. And what it can only bound is the closure margin, which over the derived
768-cell specification space runs from -24.9817 to +25.3755 per 1,000, against a
range of -2.4547 to +2.1838 on the six cells the paper's own attack looked at. The
specification, not the disaster, sets the answer.
