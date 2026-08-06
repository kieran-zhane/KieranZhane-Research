# UK-42 ANALYST run under adversarial protocol v2

Run 2026-08-06. Register: attacks/ATTACK-REGISTER-V2.md, unmodified. Scripts:
code/v2/{v2_lib,a1_recording,a2_footprint,a3_grid,a4_crosswalk,a5_snapshot,run_all}.py.
Shared venv, SEED=0, deterministic, public data only, no pip installs.
Machine-readable output: results/v2_results.json and results/v2/a1..a5.json.

Cohort gate, register Part 2 note 1: the US 2000 to 2020 Generation cohort is
n = 22,279, which equals the registered value. Printed by A1, A2 and A3 before
any attack number.

## Summary

| attack | claim | control claim-false | control claim-true | admissible | result |
|---|---|---|---|---|---|
| A1 | C1 | OVERTURNED (required) | SURVIVES (required) | yes | OVERTURNED |
| A2 | C2 | OVERTURNED (required) | SURVIVES (required) | yes | SURVIVES |
| A3 | C3 | OVERTURNED (required) | SURVIVES (required) | yes | OVERTURNED |
| A4 | C4 | OVERTURNED (required) | SURVIVES (required) | yes | SURVIVES |
| A5 | C5 | OVERTURNED (required) | WEAKENED (required SURVIVES) | NO | withheld |

Four of five attacks passed the two-sided gate. A5 failed it and its computed
result is not reported. C5 is therefore untested, not confirmed and not denied.

## A1. C1 stage composition, is the never-committed stratum a recording artefact

Controls, run before the real data.
- Claim false, ia_date blanked on a SEED=0 random 40 per cent of rows carrying
  it: fn = 0.7516, pi_corr = 0.2026, A_never_corr = 0.7647, OVERTURNED. Required
  OVERTURNED.
- Claim true, ia_date filled to q_date plus one day on every operational row
  lacking it: fn = 0.0000, pi_corr = 0.7164, A_never_corr = 0.9058, SURVIVES.
  Required SURVIVES.

Real result. fn = 0.5691. Of the 4,191 cohort rows in commercial operation,
which must have executed an interconnection agreement, 56.9 per cent carry no
ia_date. Correcting the flag per region at SEED=0 gives pi_corr = 0.2959,
A_never_corr = 0.8404, A_comm_corr = 0.6533, against the uncorrected 0.716,
0.906 and 0.211. Registered threshold: OVERTURNED if fn > 0.20 or A_never_corr
< 0.75 or pi_corr < 0.60. Two of the three conditions fire.

VERDICT OVERTURNED. The commitment flag is substantially a recording artefact
and the 71.6 per cent mixture weight does not survive correction for the
under-recording rate the register itself exhibits on its known-positive class.

Registered-flag note, not a substitution. The register defines commit_flag as
ia_date not null. The 0.716, 0.906 and 0.211 in RESULTS.md were computed from
ia_date not null OR q_status equal to operational, in code/05_headline_attacks.py
line 158. Under the registered flag the uncorrected pi is 0.8234, not 0.716.
The paper's flag is thus the operational rows already corrected by hand, and
A1's finding is that the same correction applied to the other three status
classes moves pi from 0.716 to 0.296. The attack was run as registered; the
paper-flag figures are recorded in results/v2/a1.json under
supplementary_paper_flag and carry no verdict.

## A2. C2 is the date-complete footprint a selected subpopulation

Controls.
- Claim false, mask derived as the four regions with the highest lifetime
  withdrawn share, CAISO, Southeast, West and SPP, computed from the data:
  delta = 0.0703, OVERTURNED. Required OVERTURNED.
- Claim true, mask a SEED=0 uniform random 11,079 cohort rows: delta = 0.0065,
  SURVIVES. Required SURVIVES.

Real result. w_in = 0.7125 on n = 11,079 inside CAISO, PJM, ISO-NE and MISO;
w_out = 0.7049 on n = 11,200 outside; delta = 0.0076 against a registered
SURVIVES band of |delta| <= 0.02. Capacity basis alongside: 0.7645 inside,
0.7409 outside, delta 0.0236, reported and not adjudicated.

VERDICT SURVIVES. The date-complete footprint is not a selection on withdrawal
propensity on the complete lifetime status instrument.

## A3. C3 non-identification of the cross-design ratio, on a derived grid

Grid enumeration. Dimensions are read from the pipeline rather than listed:
ISO_COMPLETE and HORIZONS are parsed out of code/01_us_panel.py, the footprint
levels are the two pipeline masks plus each of the nine regions present, the
technology levels are pooled plus the sixteen type_clean values with at least
30 cohort rows, and the horizon set is the union of the pipeline's
[1.0, 2.0, 3.0, 3.1, 4.0, 5.0] with the registered minimum
[2.0, 2.5, 3.0, 3.1, 3.5, 4.0]. With basis in {project, capacity}, stage in
{from request, from signed agreement} and the Irish exit definition in
{strict, loose}, the retained grid is 5,216 cells, of which 1,760 are
stage-matched.

Controls.
- Claim false, synthetic Irish cohort of 0 exits in 28: 614 of 1,760
  stage-matched cells have an interval lower bound above 1.00, OVERTURNED.
  Required OVERTURNED.
- Claim true, synthetic Irish cohort of 6 exits in 28 with each US cell drawn at
  SEED=0 from Binomial(n, 6/28): 0 cells breach the lower bound and 0 cells
  reach a point ratio above 2.00, SURVIVES. Required SURVIVES.

Real result. 402 of 1,760 stage-matched cells have a 95 per cent interval lower
bound strictly above 1.00. Registered threshold: OVERTURNED if any does.

Winning cut, printed in full: footprint MISO, stage from signed agreement,
technology Other, h = 1.0, capacity basis, Irish exit strict; US n = 90,
US rate 0.9805, Irish rate 0.0617, ratio 15.89, interval 4.07 to 50.17.

Deviation-independent read. Restricting to the project basis, which carries no
capacity-interval deviation, 184 of 880 stage-matched cells still breach, the
winner being footprint Southeast, technology Solar, h = 5.0, strict Irish exit:
US 64 of 75 = 0.8533 against Irish 0.0714, ratio 11.95, interval 3.34 to 46.24.
The cell the ADVERSARY named in advance, ISO-complete, pooled, h = 3.1, project
basis, strict Irish exit, returns US 853 of 2,416 = 0.3531 against 0.0714,
ratio 4.94, interval 1.476 to 18.79, against the predicted lower bound of 1.57.

VERDICT OVERTURNED. C3 is withdrawn. The pre-run expectation recorded in the
register was correct and the withdrawal sweep below is triggered.

## A4. C4 crosswalk fidelity against the registers as delivered

Controls.
- Claim false, the US panel substituted into the GB slot: g = 0.6352,
  OVERTURNED. Required OVERTURNED.
- Claim true, every GB string cell replaced by alpha, beta or gamma at SEED=0
  with the Irish and US assertions left on the real files: g = 0.0000,
  SURVIVES. Required SURVIVES.

Real result. g = 0.0000. Zero of 11,801 GB project-snapshot rows match the
fixed lexicon in any of the ten string columns of the TEC panel. The Irish
restatement carries exactly five statuses: Contracted, Energised, Lapsed, Live,
Removed. The US register carries exactly the four documented q_status values
after the unknown residual is dropped: active, operational, suspended,
withdrawn. Registered threshold: OVERTURNED if g > 0.005 or either set differs.

VERDICT SURVIVES. Great Britain has no explicit exit status, so the GB
disappearance measure is necessary rather than a choice, and the crosswalk's
decisive rows are true of the files as delivered.

## A5. C5 is the GB exit rate a snapshot artefact. INADMISSIBLE

Controls.
- Claim false, a SEED=0 random 25 per cent of one intermediate snapshot deleted:
  rho = 0.3085 with the median intermediate snapshot 2024-10-02, OVERTURNED, and
  OVERTURNED for all five intermediate snapshots individually, rho from 0.1773
  to 0.3230. Required OVERTURNED, passed.
- Claim true, a synthetic seven-snapshot panel of 1,000 projects with entry
  snapshot uniform at SEED=0, no reappearance and exit probability 0.086
  independent of entry snapshot: rho = 0.0356, tau = 0.0000, WEAKENED. Required
  SURVIVES, FAILED.

Diagnosis. Uniform entry over seven snapshots gives cohorts of about 143
projects. At p = 0.086 the standard error of a cohort rate is about 0.0235, so
the expected range of six such cohorts is about 0.059, which sits above the
registered WEAKENED boundary of 0.03 and close to the OVERTURNED boundary of
0.05. The rho thresholds are not calibrated to the sampling noise the control
itself generates, so the attack cannot return SURVIVES on a panel where the
claim is true by construction. The exit construction chosen here is the one most
favourable to the control passing, exiters being absent from the snapshot
immediately after entry so that no exit is lost to the two-year read, and the
control still fails. No control was adjusted.

Consequence, register Part 3. The computed real result is withheld and is
stored in results/v2/a5.json under real_withheld_inadmissible for the
ADJUDICATOR's audit trail only. C5 is untested. Whether the GB 8.6 per cent is
stable to the choice of entry snapshot is an open confound and must be written
up as a limitation, not as a checked claim.

Implementation record for a possible amended A5. Exit is taken as first absence
after entry rather than last appearance, because the register asks for the count
of projects that disappear and later reappear, which only a first-absence rule
defines. On the real panel exactly 1 of 2,198 projects reappears, a share of
0.0005. Cohorts below 50 projects are excluded as registered; none were, the six
retained cohorts running from 88 to 953 projects. The leave-one-out arm is
computable for four of the five intermediate snapshots; dropping 2023-12-08
itself destroys the December 2023 cohort under a rebuilt first-seen assignment
and is recorded as undefined rather than as a value.

## Deviations from the register

1. A3, capacity-basis intervals. The register requires Wilson intervals on both
   bases, but a capacity share is not a binomial proportion. Implemented as a
   Wilson interval on (round(share x n), n) with n the project count of the
   cell. This narrows capacity intervals relative to a correct capacity-weighted
   variance, which raises lower bounds and therefore makes OVERTURNED easier,
   so it cannot manufacture a SURVIVES. The project-basis subgrid, which is free
   of this deviation, overturns on its own at 184 of 880 cells.
2. A3, horizon levels. The registered minimum set is six horizons; the pipeline
   varies eight. The union of the two was used, per the register's own rule that
   candidate sets are derived from what the pipeline varies rather than listed.
   Both extra levels, 1.0 and 5.0, appear among the breaching cells.
3. A5, choice of damaged snapshot in the claim-false control. The register says
   one intermediate snapshot without naming it. The median intermediate snapshot
   was used as the primary, and all five were run and reported.
4. A5, leave-one-out when the dropped snapshot is 2023-12-08. The December 2023
   cohort does not exist under the rebuilt first-seen assignment, so that leg is
   reported as undefined and excluded from tau rather than being assigned a
   value.
5. A1, regions with no operational rows would take the overall fn in the
   correction step. No region required this fallback; all nine carry operational
   rows.

## Part 4 withdrawal sweep

Triggered by C3 (registered term list) and by C1 (overturned in this run).

C3 terms 3.31, 3.51, 8.20, 2.35, 1.66, 1.18, 0.56, 0.98, 3.36, least
favourable, not identified, overturn, design gap: 9 files carry surviving
instances. manuscript/MANUSCRIPT.md carries 93 instances across 14 terms,
RESULTS.md carries 28 across 10. The remaining seven files are pipeline
outputs and code.

C1 terms 71.6, 0.716, 90.6, 0.906, 21.1, 0.211, never committed,
pre-commitment: 7 files carry surviving instances, manuscript/MANUSCRIPT.md
with 26 and RESULTS.md with 9.

Full file-by-file counts are in results/v2_results.json under withdrawal_sweep.
Nothing in the manuscript or RESULTS.md has been edited by this run; the sweep
is a report, and the rewrite is the next role's work.

## Where this leaves the paper

Of the five claims the ADVERSARY kept, two survive, two are overturned and one
is untested. The two survivors are C2, that the four-region date-complete
footprint is not a selection on withdrawal propensity, and C4, that the released
crosswalk describes the three registers as delivered. Both are properties of the
artefacts rather than findings about queue attrition. C1, the stage composition
that the abstract is built on, is overturned by a 56.9 per cent
false-negative rate on the commitment flag's own known-positive class. C3, the
non-identification statement, is overturned in the direction the register
predicted: many stage-matched cuts exclude parity, so the cross-design
comparison is not an honest null either.

What remains is an artefact and data-quality paper: a released three-register
crosswalk whose fidelity is checked, a clean footprint-selection null, and a
measured finding that the LBNL interconnection-agreement date is missing on
56.9 per cent of projects known to have executed one, which is a caution to
every study that has used ia_date as a commitment instrument. That is a data
note or an Energy Policy short paper. It is not Nature Energy and it is no
longer a cross-country attrition atlas.
