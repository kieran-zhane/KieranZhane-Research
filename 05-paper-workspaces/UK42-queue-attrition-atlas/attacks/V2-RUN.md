# UK-42 ANALYST run under adversarial protocol v2

Run 2026-08-06 against attacks/ATTACK-REGISTER-V2.md including Amendment 1,
unmodified. Scripts: code/v2/{v2_lib, a1_recording, a2_footprint, a3_grid,
a4_crosswalk, a5_snapshot, amend1_controls, run_all}.py. Shared venv, SEED=0,
deterministic, public data only, no pip installs. Machine-readable output:
results/v2_results.json and results/v2/{a1..a5, amend1}.json.

This run supersedes the earlier ANALYST pass kept as attacks/V2-RUN 2.md, which
was made against the register before Amendment 1 and which the ADVERSARY marked
inadmissible until the four added controls had run. All four have now been built
and run. Two attacks changed admissibility status as a result.

Cohort gate, register Part 2 note 1: the US 2000 to 2020 Generation cohort is
n = 22,279, equal to the registered value. Printed by A1, A2, A3 and by the
Amendment 1 control script before any attack number.

## Summary

| attack | claim | registered PC-false | registered PC-true | Amendment 1 PC-false-B | admissible | result |
|---|---|---|---|---|---|---|
| A1 | C1 | OVERTURNED | SURVIVES | OVERTURNED | yes | OVERTURNED |
| A2 | C2 | OVERTURNED | SURVIVES | n/a, B4 rule cleared | yes | SURVIVES |
| A3 | C3 | OVERTURNED | SURVIVES | n/a, B2 tightening | yes | OVERTURNED |
| A4 | C4 | OVERTURNED | SURVIVES | OVERTURNED | yes | SURVIVES |
| A5 | C5 | supplementary only | WEAKENED, required SURVIVES | OVERTURNED | NO | withheld |

Four attacks passed the two-sided gate. A5 failed the claim-true side and its
computed result is not reported in this document or in the merged JSON. C5 is
untested: neither confirmed nor denied.

Claim outcome: C1 OVERTURNED, C3 OVERTURNED, C2 and C4 SURVIVE, C5 untested.

## A1. C1, is the never-committed stratum a recording artefact

Controls, run before the real data.

- Registered claim-false, ia_date blanked on a SEED=0 random 40 per cent of all
  rows carrying it: fn = 0.7516, pi_corr = 0.2026, A_never_corr = 0.7647,
  OVERTURNED. Required OVERTURNED.
- Registered claim-true, ia_date set to q_date plus one day on every operational
  row lacking it: fn = 0.0000, pi_corr = 0.7164, A_never_corr = 0.9058,
  SURVIVES. Required SURVIVES.
- Amendment 1 B3, A1-PC-FALSE-B, the differential form: ia_date blanked on a
  SEED=0 random 25 per cent of the 2,602 cohort rows that carry it and whose
  q_status is not withdrawn, so recording failure is concentrated among
  non-withdrawers. 650 rows blanked. fn = 0.6762, pi_corr = 0.2380,
  A_never_corr = 0.7871, OVERTURNED. Required OVERTURNED with fn above 0.20.

All three gates pass. A1 is admissible.

Real result. fn = 0.5691. Of the 4,191 cohort rows in commercial operation,
which necessarily executed an interconnection agreement, 56.9 per cent carry no
ia_date. Under-recording is severe and strongly regional: SPP 1.0000,
Southeast 0.9604, PJM 0.8395, NYISO 0.8259, ISO-NE 0.5856, West 0.5055,
CAISO 0.1638, ERCOT 0.1111, MISO 0.0688. Correcting the flag within region at
SEED=0 gives pi_corr = 0.2959, A_never_corr = 0.8404, A_comm_corr = 0.6533,
against the uncorrected 0.716, 0.906 and 0.211.

Registered threshold: OVERTURNED if fn above 0.20, or A_never_corr below 0.75,
or pi_corr below 0.60. Two of the three fire: fn = 0.5691 and pi_corr = 0.2959.

VERDICT OVERTURNED. Amendment 1 B3 records that the operative trigger is fn
alone, so this is one test clearing its threshold by a wide margin and not three
independent tests. The mixture weight of 71.6 per cent does not survive
correction for the under-recording rate the register exhibits on its own
known-positive class.

Registered-flag note, recorded and not a substitution. The register defines
commit_flag as ia_date not null. The 0.716, 0.906 and 0.211 in RESULTS.md were
computed from ia_date not null OR q_status equal to operational, at
code/05_headline_attacks.py line 158. Under the registered flag the uncorrected
pi is 0.8234, A_never 0.7881 and A_comm 0.3386. The paper's flag is therefore
the operational rows already hand-corrected, and A1's finding is that applying
the same correction to the other three status classes moves pi from 0.716 to
0.296. The attack ran as registered; the paper-flag figures sit in
results/v2/a1.json under supplementary_paper_flag and carry no verdict.

## A2. C2, is the date-complete footprint a selected subpopulation

Controls.

- Registered claim-false, mask derived from the data as the four regions with
  the highest lifetime withdrawn share, CAISO, Southeast, West and SPP:
  delta = 0.0703, OVERTURNED. Required OVERTURNED.
- Registered claim-true, mask a SEED=0 uniform random 11,079 cohort rows:
  delta = 0.0065, SURVIVES. Required SURVIVES.
- Amendment 1 B4, pre-committed consequence: the claim-false delta of 0.0703
  exceeds 0.05, so the deletion rule does not trigger and A2 stands. The
  threshold was not moved.

Real result. w_in = 0.7125 on n = 11,079 inside CAISO, PJM, ISO-NE and MISO;
w_out = 0.7049 on n = 11,200 outside; delta = 0.0076 against a registered
SURVIVES band of absolute delta at most 0.02. Capacity basis alongside, reported
and not adjudicated: 0.7645 inside, 0.7409 outside, delta 0.0236.

VERDICT SURVIVES. On the project basis the date-complete footprint is not a
selection on lifetime withdrawal propensity. The capacity-basis delta of 0.0236
would sit in the WEAKENED band had the register adjudicated on it; the register
adjudicates on the project basis and that is what is reported.

## A3. C3, the derived cut grid

Grid dimensions, discovered from the panel builder and the data rather than
listed by hand: basis 2, US footprint 11 (ISO-complete, all regions, and each of
the 9 regions present), US stage 2, technology 17 (pooled plus each type_clean
value with at least 30 cohort rows), horizon 8 (the union of the pipeline
constant HORIZONS in code/01_us_panel.py and the registered minimum set, giving
1.0, 2.0, 2.5, 3.0, 3.1, 3.5, 4.0 and 5.0), Irish exit definition 2. After the
registered retention rule of US n at least 30 and Irish denominator 28, the grid
has 5,216 cells, of which 1,760 are stage-matched.

Irish cells as delivered, n = 28 throughout: strict 2 exits, p = 0.0714, Wilson
0.0198 to 0.2265; loose 6 exits, p = 0.2143, Wilson 0.1021 to 0.3954.

Controls.

- Registered claim-false, synthetic Irish cohort of 28 with 0 exits: 614 of the
  1,760 stage-matched cells breach, all in the lower-bound-above-one direction,
  OVERTURNED. Required OVERTURNED.
- Registered claim-true, synthetic Irish cohort of 28 with 6 exits and, for each
  cell, a synthetic US cohort of the same n drawn at SEED=0 from a binomial with
  probability 6 over 28: 0 cells breach in either direction and 0 cells have a
  point ratio above 2.00, SURVIVES. Required SURVIVES.

Both gates pass under the Amendment 1 B2 two-sided condition. A3 is admissible.

Real result. Of the 1,760 stage-matched cells, 710 breach: 402 have an interval
lower bound strictly above 1.00 and 308 have an interval upper bound strictly
below 1.00. The claim that every stage-matched interval contains one is false in
both directions. Stage-matched point ratios run from 0.0000 to 15.8868.

Winning cut, printed by the script and not selected by hand: footprint MISO,
stage from signed agreement, technology Other, horizon 1.0 years, capacity
basis, Irish strict exit definition, US n = 90, US rate 0.9805, Irish rate
0.0617, ratio 15.8868, interval 4.0739 to 50.1656, breach direction lower bound
above 1.00, margin from parity 3.0739.

Project basis alone, so the verdict cannot be an artefact of the capacity
approximation: 323 of 880 stage-matched cells breach; the highest lower bound is
footprint Southeast, technology Solar, horizon 5.0 years, strict, US n = 75, US
rate 0.8533, Irish rate 0.0714, ratio 11.9467, interval 3.3391 to 46.2386. The
opposite-direction extreme is footprint ISO-complete, technology Solar+Battery,
horizon 1.0 years, project basis, strict, US n = 144, US rate 0.0000, ratio
0.0000, interval 0.0000 to 1.3115.

The ADVERSARY registered a pre-run expectation that this attack would overturn,
naming the ISO-complete, pooled, h = 3.1, strict cell and predicting a lower
bound of about 1.57. That cell computes to US n = 2,416, US rate 0.3531, Irish
rate 0.0714, ratio 4.9429, interval 1.4760 to 18.7936. The prediction was
directionally correct and the computed bound is 1.4760.

VERDICT OVERTURNED. C3 is withdrawn. The comparison is not non-identified in the
sense the claim asserted. It is identified in whichever direction the choice of
Irish exit definition, footprint, technology and horizon selects, which is the
same as saying the cross-design contrast is a property of the cut and cannot
carry a claim in either direction.

## A4. C4, crosswalk fidelity against the registers as delivered

Controls.

- Registered claim-false, US panel substituted into the GB slot: g = 0.6352,
  OVERTURNED. Required OVERTURNED.
- Registered claim-true, every GB string cell replaced by one of three neutral
  tokens at SEED=0: g = 0.0000, SURVIVES. Required SURVIVES.
- Amendment 1 B5, A4-PC-FALSE-B, sensitivity at the threshold rather than at 50
  per cent: one added string column carrying the token Terminated on a SEED=0
  random 1.0 per cent of GB project-snapshot rows, 118 of 11,801, and a neutral
  token elsewhere. g = 0.0100, OVERTURNED. Required OVERTURNED with g above
  0.005. The scanner does read every string column, including one it has never
  seen before.

All three gates pass. A4 is admissible.

Real result. g = 0.0000: 0 of 11,801 GB project-snapshot rows match any of the
nine lexicon terms in any of the 8 string columns of the consumed TEC panel. The
Irish restatement carries exactly 5 statuses: Contracted, Energised, Lapsed,
Live, Removed. The US register carries exactly the 4 documented q_status values
after the unknown residual is dropped: active, operational, suspended and
withdrawn.

VERDICT SURVIVES. The crosswalk's decisive row is true of the registers as
delivered.

## A5. C5, is the GB exit rate a snapshot artefact

Controls, in the order Amendment 1 B1 requires.

- Amendment 1 B1, A5-PC-FALSE-B, the licensing claim-false control: synthetic
  7-snapshot panel, 1,000 projects, entry snapshot uniform at SEED=0 over
  snapshots 1 to 6, exit probability a function of entry snapshot by
  construction at 0.02, 0.05, 0.08, 0.12, 0.16 and 0.20, exit realised at a
  SEED=0 uniform random later snapshot, no reappearance, no project reaching
  Built. Designed spread 0.18. Measured rho = 0.2109, tau = 0.0000, OVERTURNED.
  Required OVERTURNED with rho at least 0.10. PASS. Cohort rates recovered as
  0.0132, 0.0427, 0.0743, 0.1429, 0.1934 and 0.2241 against designed exit
  probabilities of 0.02 to 0.20, the early cohorts attenuated because part of
  their exit mass falls beyond the 2.0-year read.
- Registered claim-false, supplementary only per B1: deleting a SEED=0 random 25
  per cent of one intermediate snapshot's rows returns OVERTURNED at each of the
  five intermediate snapshots, rho from 0.1773 to 0.3230. Reported, not
  licensing.
- Registered claim-true: synthetic 7-snapshot panel of 1,000 projects, entry
  snapshot uniform at SEED=0, no reappearance, exit after entry at a fixed
  probability of 0.086 independent of entry snapshot. Six cohorts of 127 to 160
  projects return exit shares 0.0889, 0.0866, 0.0946, 0.0769, 0.1125 and 0.0946.
  rho = 0.0356, tau = 0.0000, verdict WEAKENED. Required SURVIVES. FAIL.

A5 IS INADMISSIBLE. Its real result was computed by the script and is withheld:
it does not appear in this document, and run_all.py moves it out of the
reporting slot of results/v2_results.json into real_withheld_inadmissible. C5 is
reported as an untested confound under protocol section 2. No control was
adjusted to make it pass.

Diagnosis, recorded so it is not rebuilt. rho is the range of six independent
binomial cohort estimates. The binomial standard error of a 0.086 rate is 0.0249
at n = 127 and 0.0222 at n = 160, the control's cohort sizes, and 0.0299 at
n = 88, the smallest real cohort. The registered SURVIVES band caps rho at 0.03,
which is about one such standard error, while rho is the range of six of them.
The band therefore sits inside the noise floor of its own statistic and the
attack cannot separate a real entry-snapshot dependence from sampling variation.
Note also that the implementation realises each exit at the snapshot immediately
following entry, which is the reading most favourable to SURVIVES: realising it
at a uniform later snapshot, as A5-PC-FALSE-B does, attenuates the early cohorts
and widens rho further. The control failed on the favourable reading. Repairing
this needs a range statistic with a calibrated null, which is a new falsification
condition and therefore an ADVERSARY decision, not an ANALYST one.

## Withdrawal sweep, register Part 4

Run by run_all.py over the whole workspace, excluding the register, this file,
the v2 code and results directories, and binary artefacts. Two macOS duplicates,
attacks/ATTACK-REGISTER-V2 2.md and attacks/V2-RUN 2.md, are skipped as copies
of protocol documents rather than as content. The first is the pre-amendment
register text and the second the prior run log; both are stale and should be
removed by whoever owns the directory.

- C3 withdrawn, registered terms 3.31, 3.51, 8.20, 2.35, 1.66, 1.18, 0.56, 0.98,
  3.36, least favourable, least-favourable, not identified, overturn, design
  gap: 9 files carry them. manuscript/MANUSCRIPT.md carries all fourteen, with
  3.31 ten times, 1.66 eight times, 0.98 eight times, not identified seven times
  and overturn seventeen times. RESULTS.md carries ten of the fourteen. The
  other seven files are results JSON, the g2 run log and
  code/05_headline_attacks.py.
- C1 overturned, terms 71.6, 0.716, 90.6, 0.906, 21.1, 0.211, never committed,
  never-committed, pre-commitment, precommitment: 7 files carry them, including
  manuscript/MANUSCRIPT.md and RESULTS.md.
- C5 untested, informational scan on 8.6 per cent, 8.6 pc, 0.086, 8.64 and
  snapshot artefact: 9 files carry them, including manuscript/MANUSCRIPT.md and
  RESULTS.md.

The manuscript and RESULTS.md both still assert the withdrawn material verbatim.
Neither has been edited by this run; editing them is the writer's task and this
sweep is the input to it.

## What is left standing

C2 and C4 survive their attacks. C1 and C3 are overturned. C5 is untested.

What remains is two register facts, that the date-complete US footprint is not
selected on lifetime withdrawal propensity and that the released crosswalk
describes the three registers correctly, plus the three released artefacts, plus
a demonstration that the stage-matched cross-design ratio ranges from 0.0000 to
15.8868 over a programmatically enumerated grid of 1,760 cuts. Amendment 1
section C pre-committed the reading of this configuration: with C1 and C3 both
down, what is left is a data note rather than a paper. That verdict is recorded
here rather than repaired.
