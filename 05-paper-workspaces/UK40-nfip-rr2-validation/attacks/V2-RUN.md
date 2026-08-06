# UK-40 v2 attack run, pass 2 (ANALYST)

Binding register: `attacks/ATTACK-REGISTER-V2.md` (pass 2), as directed by the
orchestrator. Pass 1's register and run log are preserved unmodified at
`attacks/ATTACK-REGISTER-V2-PASS1-ARCHIVED.md` and
`attacks/V2-RUN-PASS1-ARCHIVED.md`; pass 1's machine-readable output is
preserved at `results/v2_results_PASS1_ARCHIVED.json`. Nothing was deleted.

Code: `code/v2/p2lib.py` (prep, panel builders, weighted AUC, cluster
bootstrap), `code/v2/p2_att1.py` to `p2_att6.py`, `code/v2/p2_run_all.py`.
Output: `results/v2p2_att1.json` to `att6.json`, assembled into
`results/v2_results.json`. SEED 0, `numpy.default_rng(0)`, B = 1000 for every
interval, deterministic, no network. numpy 2.4.6, pandas 3.0.3.

Reproduction check before any attack: the rebuilt W1 tract panel returns
delta_AUC = +0.01612 against the published +0.0161, and the calibration leg at
tract / min 20 / premium rate returns every published RR2.0 AUC to four
decimals (all-claims 0.7833, 0.7711, 0.8534, 0.5704; attritional 0.6394,
0.5660, 0.6219, 0.5378). The attacks run on the paper's panels.

## The gate

Every attack carries two positive controls, both built and run BEFORE the real
data was touched. Where a control failed, the real statistic was not computed
at all and the attack is reported as INADMISSIBLE rather than as a result. No
falsification threshold was altered to rescue an attack.

| attack | claim | claim-false control (must OVERTURN) | claim-true control (must SURVIVE) | admissible | verdict |
|---|---|---|---|---|---|
| A1 | C1 monthly share gap | OVERTURNED (G_min 0.1771) | FAILED: OVERTURNED (G_min 0.0719) | NO | INADMISSIBLE |
| A2 | C2 gap is composition | OVERTURNED (R_std 47.79) | SURVIVES (R_std 0.90, S 0.724) | yes | OVERTURNED |
| A3 | C3 no attritional ranking | OVERTURNED (0.775 to 0.872) | SURVIVES (noise max 0.559) | yes | SURVIVES |
| A4 | C4 quintile monotonicity | OVERTURNED (M_min 0.000) | FAILED: OVERTURNED (M_min 0.013) | NO | INADMISSIBLE |
| A5 | C5 aggregation artefact | OVERTURNED (D +0.0002, spans zero) | SURVIVES (D +0.2821) | yes | SURVIVES |
| A6 | C6 no significant advantage | OVERTURNED (5 powered-positive cells) | SURVIVES after the registered multiplicity repair | yes | SURVIVES (WEAKENED at the unrepaired threshold) |

## A1 on C1: INADMISSIBLE

Registered: claim-weighted mean absolute monthly gap G between the RR2.0 share
of regime-attributed claims and the RR2.0 share of in-force exposure, in four
variants; OVERTURNED if G_min < 0.10 or any variant has three or more negative
months; SURVIVES only if G_min >= 0.20.

The claim-false control (rateMethod permuted across contracts within tract by
month, each claim then taking the permuted label of a random in-force contract
in its own tract-month) returns OVERTURNED, but on the negative-month limb
(11 of 12 months negative) and not on the registered G_min < 0.10 limb: it
returns G_min = 0.1771. With the regime-to-risk link destroyed the statistic
still reports a gap of 0.18, because the claims-side numerator counts contracts
and the exposure denominator counts exposure-days.

The claim-true control fails outright. On a synthetic book on the real tract
frame, with the highest-hazard 20 per cent of tracts renewing in the first
quarter, hazard 10 times higher in those tracts and a single September
catastrophe, the attack returns G_min = 0.0719, that is OVERTURNED, on a world
where C1 is true by construction. The failure does not depend on the two
parameters the register leaves free:

| construction | V0 | V1 | V2 | V3 | G_min | verdict |
|---|---:|---:|---:|---:|---:|---|
| as registered (catastrophe at the real Ian share, 4.3 per cent unattributed) | 0.113 | 0.178 | 0.105 | 0.072 | 0.0719 | OVERTURNED |
| no unattributed claims | 0.113 | 0.177 | 0.105 | 0.113 | 0.1051 | WEAKENED |
| no catastrophe, no unattributed | 0.168 | 0.177 | 0.156 | 0.168 | 0.1563 | WEAKENED |
| catastrophe at half of all claims | 0.138 | 0.177 | 0.129 | 0.138 | 0.1289 | WEAKENED |

Nothing reaches the registered SURVIVES threshold of 0.20. The threshold was
calibrated on the real reported gap (mean absolute 0.51) rather than on what
the attack's own claim-true world can generate, so A1 cannot certify a true C1.
Per protocol section 2 the confound is reported as untestable by this attack.
C1 carries no attack verdict; this is not evidence against C1.

## A2 on C2: OVERTURNED

Direct standardisation of the RR2.0 to legacy claim-frequency ratio on
tract x loss-month x flood-zone-group strata holding at least 20 contracts of
each regime, weights the pooled exposure-day distribution over retained strata.

Frame: 409,239 strata, 52,860 of 52,986 calendar-2022 claims joined. Retained
64,594 strata carrying 80.4 per cent of RR2.0 exposure-days (S = 0.804, clear
of the 0.30 floor), 47,046 RR2.0 and 1,665 legacy claims. R_std = 20.618,
tract-clustered bootstrap 95 per cent interval
[17.877, 24.236], against an OVERTURNED threshold of 10 and a SURVIVES
threshold of 3. The decomposition: crude ratio 47.31 over all strata, 36.14
within retained strata, 20.62 after direct standardisation. Inside comparable
tract-month-zone cells RR2.0 policies still claim at 75.05 per 1,000
exposure-years against legacy 2.08.

Controls. Claim-false (RR2.0 carrying 48 times the legacy hazard inside every
stratum, real exposure and real retention) returns R_std = 47.79, OVERTURNED.
Claim-true (hazard a function of the stratum only, identical across regimes,
RR2.0 exposure tilted into high-hazard strata until the crude ratio is 48.0)
returns R_std = 0.90 with S = 0.724, SURVIVES.

C2 as kept is overturned: stratification on geography, loss month and flood
zone removes less than half of the gap, so the 48-fold ratio is not mostly
composition on the observables this design can see.

## A3 on C3: SURVIVES

Programmatic factorial over geography (tract, block group) x cell minimum
(5, 10, 20, 50) x premium normalisation (rate on combined coverage, raw
premium, premium per 1,000 dollars of building coverage, premium residualised
on log combined coverage) x loss year (2022 to 2025): 128 cells on the
core-state calibration leg, attritional claims being those with a null or blank
`floodEvent`. The winning cell is printed beside every number.

| loss year | AUC_max | winning cell | attritional claims |
|---|---:|---|---:|
| 2022 | 0.6555 | block group / min 50 / premium rate | 963 |
| 2023 | 0.5719 | block group / min 50 / premium rate | 1,233 |
| 2024 | 0.6408 | block group / min 50 / premium rate | 1,387 |
| 2025 | 0.5524 | block group / min 10 / premium rate | 984 |

Zero loss years reach 0.70; one reaches 0.65. Registered verdict SURVIVES.

Controls. Claim-false (score replaced by the cell's realised attritional claim
rate plus Gaussian noise at signal-to-noise 1) clears 0.70 in every year
(0.775 to 0.872), OVERTURNED. Claim-true (independent uniform noise score) tops
out at 0.559, below 0.65 in every year, SURVIVES; the maximum over 32 cells per
year drifts only to about 0.55 by chance, so the threshold is not mis-set for
multiplicity.

One wording repair follows. The claim as written is "below 0.65 in every loss
year" and the 2022 factorial maximum is 0.6555, so the paper must say "no
specification reaches 0.70, and only one of four loss years reaches 0.65".

## A4 on C4: INADMISSIBLE

Registered: M, the fraction of tract-clustered bootstrap replicates whose
five-element exposure-weighted quintile loss-ratio vector is monotone
non-decreasing, in eight regime-by-cut combinations (all, ex all named, within
zone A, within zone X); SURVIVES only if M_min >= 0.80. The claim-false control
(within-regime permutation of the cell score) returns M_min = 0.000,
OVERTURNED, so the statistic does respond.

The claim-true control fails. On a panel whose quintile loss ratios are
strictly increasing (1, 2, 3, 4, 5) by construction, with multiplicative
lognormal cell noise calibrated to the bootstrap dispersion of the real
quintile vectors, the attack returns M_min = 0.013. The failure is structural,
not a noise-calibration artefact: at zero noise, with the ordering exact, five
of the eight arms still fall below 0.80.

| arm | M at sigma 0 | M at sigma 0.05 | M at sigma 0.4 | claims |
|---|---:|---:|---:|---:|
| all / RR2.0 | 1.000 | 1.000 | 1.000 | 50,462 |
| all / legacy | 0.990 | 0.993 | 0.960 | 1,852 |
| ex named / RR2.0 | 0.877 | 0.883 | 0.967 | 1,678 |
| ex named / legacy | 0.013 | 0.017 | 0.003 | 172 |
| zone A / RR2.0 | 0.737 | 0.727 | 0.793 | 42,997 |
| zone A / legacy | 0.717 | 0.733 | 0.680 | 1,477 |
| zone X / RR2.0 | 0.707 | 0.727 | 0.580 | 4,330 |
| zone X / legacy | 0.423 | 0.420 | 0.400 | 262 |

A five-bin monotonicity requirement at 80 per cent bootstrap agreement needs
far more than the register's 50-claim power floor, and the minimum over eight
arms compounds it. The confound (that monotonicity is a coastal Ian artefact)
is reported as untestable by this attack. C4 carries no attack verdict.

## A5 on C5: SURVIVES

D = delta_AUC(pooled) minus the exposure-weighted mean of the within-state
delta_AUCs, bootstrapped by resampling tract clusters within state. Pooled
delta_AUC = +0.01612 (the published +0.0161). All six states enter.

| weighting | D |
|---|---:|
| exposure-weighted (registered primary) | +0.0498 |
| legacy claim count | +0.0285 |
| states with fewer than 100 legacy claims dropped | +0.0243 |

The exposure-weighted interval is [+0.0232, +0.0775], excluding zero, and all
three weightings exceed the 0.010 floor. Verdict SURVIVES. The exposure-
weighted mean of the within-state contrasts is -0.0337, so the pooled positive
is not a within-geography phenomenon.

Controls. Claim-false (one score law and one base rate in every state, so
pooling can create nothing) returns D = +0.0002, [-0.0006, +0.0009],
OVERTURNED. Claim-true (state score levels and base rates rising sharply
together for RR2.0 while the legacy book's frequency is flat across states,
both regimes sharing one score law and one score-to-claim link inside every
state so the within-state contrast is exactly zero) returns D = +0.2821,
[+0.2728, +0.2910], SURVIVES.

## A6 on C6: SURVIVES

Power-increasing enumeration over geography (tract, block group) x cell minimum
(5, 10, 20, 50) x weighting (exposure-weighted, cells counting equally) x
discriminand (full AUC, partial AUC on the top score decile, top-decile lift on
the AUC scale) x window (full W1, January to June 2022): 96 cells, each with a
tract-clustered bootstrap (B = 1000) and its own MDE at 2.8 x se.

The register uses 0.033 in two roles, separated here because they behave
differently: a POWER GATE on limb 1 (only a cell whose own MDE is at or below
0.033 may carry a positive finding) and an EFFECT THRESHOLD tau on limb 2. The
registered multiplicity repair raises tau; raising the power gate would loosen
limb 1, which is not what "raise the threshold" can mean.

Controls. Claim-false (RR2.0 score replaced by the cell's realised claim rate
plus Gaussian noise at signal-to-noise 1, legacy untouched): T_max = +0.3034,
and five cells clear the MDE gate with a bootstrap lower bound above zero,
OVERTURNED on limb 1 exactly as required. Claim-true (both regimes' scores
drawn independently from one lognormal fitted to the pooled premium rate):
**zero** cells clear the MDE gate with a positive lower bound, so limb 1 needs
no multiplicity repair at all and is the discriminating limb. Limb 2 does fire
on noise, because T_max over 96 cells reaches +0.3178 on partial-AUC cells in
the thin January-to-June window; the registered repair raises tau to 0.318, at
which the claim-true control returns SURVIVES.

Real result. T_max = +0.0736 at tract / W1 / min 20 / cells-equal / partial
AUC, bootstrap lower bound -0.0067, that cell's own MDE 0.1047. Fifteen of the
96 cells clear the 0.033 MDE gate and none of them has a lower bound above
zero. Verdict SURVIVES at the repaired tau = 0.318; at the unrepaired
tau = 0.033 the same table reads WEAKENED, because T_max = 0.0736 exceeds 0.033
while its lower bound, -0.0067, sits just under the -0.005 line. Both are in
`results/v2p2_att6.json`; the register makes the repaired threshold binding
because the repair happens before the real result is read.

The best-powered cells, which are the ones any absence claim may rest on:

| cell | delta | 95 per cent interval | own MDE |
|---|---:|---|---:|
| tract / W1 / min 5 / exposure / AUC | +0.0160 | [-0.0079, +0.0373] | 0.0330 |
| block group / W1 / min 20 / exposure / AUC | +0.0054 | [-0.0150, +0.0271] | 0.0299 |
| tract / W1 / min 5 / cells-equal / top-decile lift | +0.0017 | [-0.0141, +0.0167] | 0.0219 |
| block group / W1 / min 50 / cells-equal / lift | -0.0396 | [-0.0625, -0.0188] | 0.0318 |
| block group / W1 / min 10 / cells-equal / AUC | -0.0922 | [-0.1151, -0.0691] | 0.0320 |

The smallest per-cell MDE anywhere in the space is 0.0219. Four powered cells
are significantly NEGATIVE (block group, cells-equal), that is legacy
discriminates better there; none is significantly positive. The per-cut MDE the
register demands is printed for every cell in `results/v2p2_att6.json`.

## Deviations

1. **A1 claim-false control.** The register's header requires OVERTURNED and
   its body requires `G_min < 0.10`. The control returns OVERTURNED on the
   three-negative-months limb with `G_min = 0.1771`. The verdict requirement is
   treated as binding, but the mechanism is not the one the register expected
   and is recorded here because it matters: the negative-month limb fires on a
   contract-count versus exposure-day convention difference, not on regime-risk
   dependence. Moot in the event, since the claim-true control fails.
2. **A1 free parameters and unattributed share.** The register sizes neither
   the September catastrophe nor the real unattributed share. Fixed before the
   run at the real Ian share of RR2.0 W1 claims (0.9297) and the register's
   stated 4.3 per cent; sensitivity to both is tabulated above and changes no
   verdict. The real 2022 unattributed share is 0.02 per cent (11 of 52,997),
   so V3's "force unattributed to legacy" rule is near-inert on real data.
3. **A1 implementation choices.** "The highest-hazard 20 per cent of tracts" is
   a rank selection, because 82 per cent of tracts carry no 2022 claim and an
   80th-percentile threshold on the claim rate would select every tract. V2's
   negative-month count, which the register does not define, is taken on the
   exposure-weighted mean of the per-state monthly gaps.
4. **A2 claim-true control.** The retention rule (20 or more contracts of each
   regime per stratum) bounds how far exposure can be tilted. A crude ratio of
   48.0 is reached with the RR2.0 exposure share clipped to [0.02, 0.98]; the
   control returns R_std between 0.90 and 1.05 at every clip tested
   (crude 7.0 to 49.0), so the pass does not depend on the clip.
5. **A3 regime scope and score definitions.** The register's four dimensions do
   not include regime, so the factorial runs on the RR2.0 book, which is what
   the four published attritional numbers are. "Raw total premium" is the
   exposure-weighted mean premium per contract in the cell; "residualised on
   log combined coverage" is the exposure-weighted regression residual of log
   mean premium on log mean combined coverage across cells.
6. **A4 noise matching.** "Matched to the observed bootstrap dispersion" is
   implemented as the bootstrap standard deviation of log quintile loss ratio,
   calibrated per arm over a sigma grid. This reads a dispersion off the real
   panel but never the monotone fraction. The verdict does not depend on it:
   the control fails at zero noise.
7. **A6 threshold roles and discriminands.** The register's single 0.033 is
   separated into a power gate (held fixed) and an effect threshold (raised by
   the registered multiplicity repair to 0.318); both readings are reported.
   "Unweighted" is cells counting equally with a cell positive if it carries at
   least one claim; "partial AUC over the top score decile" is the AUC computed
   within the top decile of the weighted score distribution; "lift at the top
   decile" is mapped to the AUC scale as the AUC of the binary top-decile
   indicator. MDE is 2.8 x bootstrap standard error, the rule in
   `code/04_g2_headline.py`. B = 1000 as registered, against 500 in the
   original pipeline.

## What this run supports

Four of six attacks are admissible. Of those, C3, C5 and C6 survive and C2 is
overturned. C1 and C4 are untested: their attacks could not certify a true
claim and are reported as such, not as support.

The measurement-validity core is not what the register assumed. C1, the monthly
share gap, has no admissible attack, so the phase-in gap stands as a
description with no adversarial warrant. C2, the interpretive move that made
the 48-fold frequency gap "composition, not risk", is overturned: standardising
on tract, loss month and flood zone leaves R_std = 20.6 [17.9, 24.2] on 80 per
cent of RR2.0 exposure. The selection story survives as a description of a very
large residual gap, but the paper may no longer say the gap is mostly
composition.

The negative results are in better shape than the positive ones. C6 survives a
96-cell power-increasing enumeration in which fifteen cells have MDE at or
below 0.033, none shows a significant RR2.0 advantage and four block-group
cells show a significant legacy advantage. C3 survives a 128-cell factorial
with no year reaching 0.70. C5 survives with D = +0.0498 [+0.0232, +0.0775].
