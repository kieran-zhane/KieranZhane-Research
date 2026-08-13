# UK-40 RESULTS - did Risk Rating 2.0 buy predictive accuracy? (G2)

All numbers below are computed by the pipeline in `code/` on real OpenFEMA
downloads: NfipPolicies v3 and NfipClaims v3 (the live successors of the
deprecated FimaNfip* v2 used at Stage 0), plus the v1 metadata entities for the
data dictionary. Nothing is estimated, assumed or carried over from Stage 0; the
Stage-0 SC panel was on v2 and is superseded here by a v3 multi-state build.

Scripts, all SEED=0 and deterministic, run in order: `00_stage0.py` (the gate,
v2), `01_g1_v3_semantics.py` (v3 endpoint and field-semantics pin, national
regime and claims tables), `02_g1_pull.py` (seeded multi-state pull, phased and
resumable), `03_g1_panel.py` (tract-by-regime cell panels), `04_g2_headline.py`
(the named statistic, before any attack), `05_g2_attack.py` (the two
pre-specified attacks), `06_g2_support.py` (supporting findings). Shared
estimation helpers in `code/g2lib.py`. Machine-readable outputs:
`results/g1_semantics.json`, `results/g1_pull.json`, `results/g1_sample.json`,
`results/g1_panel.json`, `results/headline.json`, `results/attack.json`,
`results/support.json`. The headline and attack scripts were re-run after the
calibration-leg pull completed and every delta-AUC reproduced to four decimals;
raw-page sha256 values are recorded in `data/raw/MANIFEST.md`. The only stochastic
element is the seeded tract-cluster bootstrap (B=500, numpy default_rng(0)).

Analysis panel: six states pulled from the v3 register. Core states forced by the
brief are FL (Ian, Milton), NC (Helene) and SC; the three seeded extras, drawn one
per rank stratum of a pinned candidate frame with numpy default_rng(0), are TX, MS
and PR. The head-to-head window W1 is calendar-2022 losses scored on the
effective-2021 and effective-2022 book (the overlap in which the RR2.0 and legacy
regimes coexist at scale); the five-year calibration leg is loss years 2022-2025
on the core-state RR2.0 book. Total raw payload 1,062 MB (116 MB gzipped on disk),
under the 2 GB cap; all nine state-phase pulls completed with no shed windows.

---

## What was pinned at G1

The v3 endpoints are live (NfipPolicies v3 recordCount 74,163,589; NfipClaims v3
2,724,014; both lastRefresh 2026-07-21, no deprecation date), where the v2
datasets Stage 0 ran on are frozen at 2026-06-01 and removed by 2026-10-15. The
RR2.0 marker VALUE in v3 rows is `RE`, not the dictionary's literal `RatingEngine`
(which returns zero rows); this was confirmed empirically (719,119 RR2.0 policies
in 2023Q1, 524,882 RR2.0 claims all years). Geography is `censusGeoid` at
12-character block-group resolution on both datasets; the tract is its first 11
characters, and this holds for every pulled row. The national v3 regime table
reproduces Stage 0's v2 counts (2022 effective cohort: 3,202,968 RR2.0 against
655,106 legacy, an 83.0 per cent RR2.0 share). Claims-side rateMethod attribution
is 95.7 per cent RR2.0 for 2022 losses. The residual v3 code `I` (Incomplete Data
Provisional) is negligible (494 policies in 2022, 40 in 2023) and is dropped with
nulls. The OpenFEMA inlinecount and conjunctive-count queries load-shed under
congestion on 2026-07-24; the pull is built entirely on plain data pages (which
serve) and the national tables that shed are recorded as such and are confirmatory
only.

The built W1 book is 4,354,686 contracts (RR2.0 1,836,400, legacy 2,518,286: the
legacy mass comes from the 2021-effective cohort still on risk in 2022) carrying
52,986 regime-attributed 2022-loss claims. Claim keys land in an existing
tract-by-regime cell 99.8 per cent of the time (RR2.0 99.8, legacy 99.5). The
headline panel holds 38,530 tract-by-regime cells with at least 20 contracts
(19,338 legacy).

## The statistic named before the attack

The abstract-carrying statistic, named in `04_g2_headline.py` before any attack
was run:

  delta_AUC = AUC(RR2.0) - AUC(legacy)

the difference in the exposure-weighted, cell-level, claim-class AUC of the premium
rate (premium per dollar of combined building and contents coverage) as a risk
score, in the W1 overlap window, on tract-by-regime cells of at least 20 contracts.
A positive delta_AUC means the RR2.0 price ranks realised 2022 claim incidence
better than the legacy price it replaced. The two attacks were pre-specified with
it: (1) selection into rating regime (legacy status in 2022 is a renewal-timing
artefact, not random), characterised on observables and removed by reweighting and
by a within-tract comparison; (2) event concentration (Hurricane Ian dominates the
window), removed by leave-one-event-out and leave-all-named-out. The companion
calibration statistic is the realised loss ratio by premium quintile per regime.

## Finding 1 (headline) - the discrimination gain is absent and reverses under the attack

The baseline first cut. On the pooled six-state W1 panel:

| regime | cells | claims | exposure (pol-yr) | freq /1000 | earned | paid | loss ratio | AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RR2.0 | 9,867 | 50,462 | 751,989 | 67.1 | $671.7m | $4,875.0m | 7.26 | 0.8046 |
| legacy | 10,802 | 1,852 | 1,337,170 | 1.39 | $1,090.0m | $134.0m | 0.12 | 0.7884 |

delta_AUC = +0.0161, tract-cluster bootstrap 95 per cent interval
[-0.0066, +0.0392], se 0.0117. The interval includes zero: the RR2.0 premium does
not rank realised 2022 claims measurably better than the legacy premium it
replaced. The minimum detectable delta_AUC at 80 per cent power is 0.033, against
regime AUCs near 0.80, so the design can see a discrimination gain of that size and
there is none.

The two pre-specified attacks, each recomputing the named statistic:

| cut | delta_AUC | 95% interval | AUC RR2.0 / legacy | claims RR2.0 / legacy |
|---|---:|---:|---:|---:|
| baseline (tract cells) | +0.0161 | [-0.0066, +0.0392] | 0.805 / 0.788 | 50,462 / 1,852 |
| attack 1: reweight to pooled state x zone x era | +0.0166 | [-0.0061, +0.0450] | 0.826 / 0.810 | 46,878 / 1,712 |
| attack 1: within-tract, both regimes present | +0.0146 | [-0.0059, +0.0420] | 0.805 / 0.790 | 50,413 / 1,832 |
| attack 2: leave Hurricane Ian out | +0.0108 | [-0.0486, +0.0790] | 0.650 / 0.639 | 3,548 / 251 |
| attack 2: leave all named events out | -0.0134 | [-0.0599, +0.0396] | 0.643 / 0.657 | 1,678 / 172 |
| attacks 1 and 2: reweight and leave Ian out | +0.0460 | [-0.0198, +0.1079] | 0.706 / 0.660 | 2,836 / 206 |
| attacks 1 and 2: within-tract, leave Ian out | +0.0118 | [-0.0479, +0.0805] | 0.650 / 0.638 | 3,538 / 238 |
| block-group granularity | +0.0054 | (point) | 0.811 / 0.806 | 49,409 / 1,794 |
| minimum 10 / 50 contracts per cell | +0.0158 / +0.0174 | (point) | 0.803 / 0.810 | - |

Every interval spans zero. No cut in this table produces a significant RR2.0
advantage.

SUPERSEDED, do not reinstate. The v1 selection rule that read the smallest number
in this table as the abstract's figure is withdrawn on two counts recorded in
`attacks/ENVELOPE-CHECK.md`: the ten rows above are a hand-written candidate set
rather than a derived space, and for a claim of no discrimination gain the hostile
direction is the maximum, not the minimum. The bound the paper now carries is
Finding 6, the envelope over the 156 admissible cells of the derived product space.

Attack outcome: OVERTURNED. The presumed RR2.0 discrimination gain does not exist
at baseline and is not distinguishable from zero anywhere in the derived space that
has the power to see it. Selection reweighting does not move it (Finding 2); event
concentration removes the shared skill (Finding 3); and the small pooled positive
is a cross-state aggregation effect rather than a within-geography one (Finding 2).
This is the honest null the scout file flagged as the live risk: the largest public
climate-risk repricing did not, in the one loss year in which the two prices can be
scored on the same books, rank risk better than the fifty-year-old tariff it
replaced.

## Finding 2 - the pooled positive is a cross-state artefact, and selection is not on observables

The two regime books are almost identical on the observables the selection story
names. Exposure-weighted, the largest standardised difference across states is
0.023 (all six states within 0.023), across flood-zone groups 0.040 (V zones), and
across construction era 0.072 (unknown-era, a 0.3 per cent cell). The
exposure-weighted mean premium rate is 0.00308 for RR2.0 against 0.00304 for
legacy. Reweighting to a common state-by-zone-by-era composition therefore changes
the statistic by less than 0.001 (Finding 1). The selection that matters is on the
renewal margin and is not captured by these covariates.

Disaggregated by state, the within-state contrasts are:

| state | delta_AUC | claims RR2.0 / legacy |
|---|---:|---:|
| FL | -0.0082 | 48,338 / 1,682 |
| NC | -0.0331 | 320 / 30 |
| SC | -0.0003 | 1,171 / 56 |
| extras pooled (TX, MS, PR) | -0.0593 | 633 / 84 |

SUPERSEDED, do not reinstate. The v1 reading of this table as a per-state sign
result is withdrawn: three of the four rows rest on 30, 56 and 84 legacy claims,
and sign consistency on arms that thin is not evidence. What replaces it is the
decomposition, which pass 2 registered as C5 and tested as A5. The aggregation gap
D = delta_AUC(pooled) minus the exposure-weighted mean of the within-state
contrasts is +0.0498, tract-clustered bootstrap interval [+0.0232, +0.0775],
excluding zero; weighting states by legacy claim count gives +0.0285 and dropping
states with fewer than 100 legacy claims gives +0.0243. The exposure-weighted mean
of the within-state contrasts is -0.0337. The pooled +0.016 is therefore an
aggregation effect and not a within-geography phenomenon, which is the claim the
design can support. The within-tract-both cut in Finding 1 (+0.0146, interval
spanning zero) says the same holding geography fixed to the finest level.

## Finding 3 - the shared discrimination is Hurricane Ian, and neither price ranks attritional risk

Hurricane Ian is 92.97 per cent of RR2.0 W1 claims (97.89 per cent of RR2.0 paid)
and 86.45 per cent of legacy claims (97.50 per cent of legacy paid). Removing Ian
collapses both regime AUCs from about 0.80 to about 0.64-0.65; removing all named
events leaves both near 0.64-0.66 with legacy marginally ahead. The premium rate,
in either regime, ranks catastrophe exposure (which loads directly on coastal flood
zone) but barely ranks the attritional and pluvial claims that RR2.0 was expressly
built to price. The five-year core-state calibration leg makes the same point year
by year:

| loss year | RR2.0 AUC (all) | RR2.0 loss ratio (all) | RR2.0 AUC (attritional) | RR2.0 loss ratio (attritional) | claims (all) |
|---|---:|---:|---:|---:|---:|
| 2022 (Ian) | 0.783 | 10.22 | 0.639 | 0.038 | 49,829 |
| 2023 | 0.771 | 0.51 | 0.566 | 0.025 | 11,015 |
| 2024 (Helene, Milton) | 0.853 | 5.15 | 0.622 | 0.024 | 82,803 |
| 2025 (partial) | 0.570 | 0.037 | 0.538 | 0.019 | 1,420 |

Leave-one-event-out on the core-state RR2.0 book: 2022 without Ian falls to AUC
0.619; 2024 without Helene falls to 0.722 (Helene is the discriminating 2024
event), without Milton rises to 0.892 and without Debby is 0.866. The RR2.0 price
tracks the hurricane that loads on the coast; it does not, on realised claims, add
the inland and outside-SFHA discrimination that was its stated rationale. Loss
ratios are event-driven (10.2 in the Ian year, 5.2 in the Helene-Milton year, near
0.04 in quiet years), as flood catastrophe pricing must be; this is a statement
about the window, not about solvency.

## Finding 4 (RQ4) - a measurement-validity warning for the mortgage-credit designs

The regime a policy carries at loss time is severely confounded with realised risk.
Across calendar 2022 the in-force RR2.0 exposure share rises from 3 per cent
(January) to 82 per cent (December) as renewals convert, but the claims-side RR2.0
share is far higher in every month (79 per cent in January, 97 per cent in the Ian
month) and tracks the exposure share only in the ordinal sense (correlation 0.946,
mean absolute gap 0.51, claim-weighted 0.37). These monthly gaps are a description
and carry no attack verdict: pass 2's A1 was ruled INADMISSIBLE because its
claim-true control failed, so no adversarial warrant attaches to them.

The consequence in the panel is a RR2.0 claim frequency of 67.1 per 1,000
exposure-years (Poisson interval [66.5, 67.7]) against a legacy 1.39 per 1,000
[1.32, 1.45]. SUPERSEDED, do not reinstate: the v1 reading of that 48-fold ratio as
mostly a composition artefact is OVERTURNED by pass 2's A2. Direct standardisation
on tract by loss month by flood-zone group strata holding at least 20 contracts of
each regime leaves R_std = 20.618, tract-clustered interval [17.877, 24.236], on
retained strata carrying 80.4 per cent of RR2.0 exposure-days. The decomposition
runs 47.31 crude over all strata, 36.14 within retained strata, 20.62 after
standardisation; inside comparable tract-month-zone cells RR2.0 policies still claim
at 75.05 per 1,000 exposure-years against legacy 2.08. Composition on the
observables this design can see removes less than half of the gap, so what remains
is a large unexplained residual and the selection story is a description of that
residual rather than an explanation of it. Any design that treats RR2.0-versus-legacy status as
a risk or price shock (the Keys-Mulder class) is therefore reading a renewal-timing
selection margin, not an exogenous repricing; this is the input-validity result the
paper offers those designs, and it holds independently of the null in Finding 1.

## Finding 5 - both tariffs rank within regime, and the tilt ratio is retired

Within each regime the premium does order realised loss, monotonically across
exposure-weighted quintiles:

| quintile of premium rate | RR2.0 loss ratio | legacy loss ratio |
|---|---:|---:|
| Q1 (lowest) | 0.518 | 0.007 |
| Q2 | 1.277 | 0.009 |
| Q3 | 2.234 | 0.023 |
| Q4 | 5.316 | 0.123 |
| Q5 (highest) | 13.845 | 0.229 |

RETIRED, do not reinstate. The pre-registered top-to-bottom tilt ratio is withdrawn
as a reported statistic: the bottom-quintile legacy loss ratio is near zero, so the
ratio is numerically unstable and its bootstrap interval runs into the hundreds. The
quintile vectors above, and the AUCs, are the stable calibration evidence and
neither favours RR2.0. These vectors are a description and carry no attack verdict
either: pass 2's A4 was ruled INADMISSIBLE because its claim-true control returned
M_min = 0.013 on a panel built strictly monotone by construction, and the failure
is structural rather than a noise-calibration artefact. Over the derived
specification space the top-bin RR2.0 loss ratio itself ranges from 0.0410 to
18.6213 (Finding 6), which is why it is context and not a calibration verdict. Both
tariffs put more realised loss in their higher-premium cells; RR2.0 is not the
better-calibrated of the two on the 2022 overlap.

## Finding 6 - the envelope: the headline over the derived product space

The v1 robustness table was a star: ten named cuts, each one step from a base cell.
`code/v2/envelope_check.py` derives the specification space from the pipeline's own
source with `_shared-tools/candidate_space.py` and evaluates the named statistic on
every admissible cell. Seven dimensions are discovered (cell geometry, scoring
window, contract minimum, event exclusion, composition reweighting, tract regime
depth, bin count), giving 432 product cells of which 156 are admissible; 276 are
excluded as undefined combinations, each with a written rule. The base cell
reproduces the published pipeline exactly: delta_AUC +0.0161245253 against
+0.0161245253, and the top-bin RR2.0 loss ratio 13.8445473166 against
13.8445473166.

| quantity | minimum | winning cell | maximum | winning cell |
|---|---:|---|---:|---|
| delta_AUC | -0.0235 | tract, min 10, all named events out, both-regime tracts | +0.0758 | subcell (tract x zone x era), min 50, Ian out, pooled composition, both-regime tracts |
| RR2.0 top-bin loss ratio | 0.0410 | tract, min 50, all named events out, quintiles | 18.6213 | block group, min 50, all claims, both-regime tracts, deciles |

A one-at-a-time star through the base cell reaches 10 of the 156 evaluated cells
(6.41 per cent) and would have published [-0.0134, +0.0194] for delta_AUC. The true
minimum sits 0.0101 below it and the true maximum 0.0564 above it.

Every admissible cell also carries its own tract-cluster bootstrap (B = 1000,
rng(0)) and its own MDE at 2.8 standard errors, against the pipeline's base-panel
MDE of 0.0328 used as a power gate. Thirty-six of the 156 cells clear that gate.
Among them the largest delta_AUC is +0.0181 with interval [-0.0056, +0.0397]: none
is significantly positive and none is significantly negative. Eight cells carry an
interval excluding zero on the positive side and none of the eight is powered; they
are one underpowered corner, the subcell panel at a 50-contract minimum with Ian
removed, whose own MDEs run 0.0988 to 0.1022, three times the gate.

## Provenance, caveats and known limits

- Data. OpenFEMA NfipPolicies v3 and NfipClaims v3 via the documented `api/open/v3`
  endpoints, plus v1 `OpenFemaDataSets` and `OpenFemaDataSetFields` for the
  dictionary. All public, no registration, US Government public domain under the
  OpenFEMA Terms and Conditions; English-language source, no translation mapping.
  Raw CSV pages (monthly policy windows, yearly claim windows) are cached gzipped
  under `data/raw/api_cache_g1/` with per-page sha256 in `data/raw/MANIFEST.md`;
  1,062 MB raw across the six states, under the 2 GB cap.
- Seeded extras. The 53-state 2022-cohort inlinecount frame the original design
  ranked on load-shed persistently on 2026-07-24, so the three extras were drawn by
  seeded stratified sampling from a pinned candidate ranking of flood-exposed
  non-core states (numpy default_rng(0), one per stratum), giving TX, MS, PR;
  recorded in `results/g1_sample.json`. This is a documented substitution for a
  live count that would not serve, not a discretionary choice.
- The legacy arm is thin. The whole design turns on 1,852 legacy claims in the
  headline panel (against 50,462 RR2.0), of which 1,601 are Ian; leave-all-named
  leaves 172 legacy claims. Every legacy statistic carries wide intervals, which is
  why the bootstrap and the MDE are front and centre and the abstract is scoped to
  an absence, not a reversed positive.
- Cell-level, not property-level. The redacted register has no stable property key
  (censusGeoid rounds to block group), so the estimand is a tract-by-regime cell
  contrast, exactly as pre-committed; 99.8 per cent of claims join. The premium
  rate uses combined building and contents coverage as the denominator; contract
  exposure is a day-count of the term inside the scoring window net of any
  cancellation date.
- Regime attribution is claims-side. A claim counts to the regime its own
  rateMethod records (the policy in force at loss); this is the correct in-force
  construction and is the mechanism behind Finding 4, but it means the head-to-head
  compares books whose composition is itself a function of the renewal margin.
- Window. The RR2.0-versus-legacy overlap is one deep loss year (2022) plus terms
  into early 2023; from 2023 the legacy book is extinct (0.1 per cent). The
  five-year leg (Finding 3) is RR2.0-only and has no legacy comparator in
  2023-2025, so the head-to-head is Ian-conditional by construction and is reported
  as such. The 2025 loss year is partial.
- Framing. Regime status is selected, not assigned; every statement is measurement
  and validation of a deployed price against realised claims, with no causal claim
  about the repricing. The top-to-bottom tilt ratio is retired rather than reported.
- Attack status. `attacks/ATTACK-REGISTER-V2.md` (pass 2) is binding and pass 1 is
  archived. Of six registered attacks, four are admissible: C3, C5 and C6 survive
  and C2 is OVERTURNED. A1 and A4 are INADMISSIBLE because their claim-true controls
  failed, so C1 (the monthly share gap) and C4 (quintile monotonicity) carry no
  attack verdict and are reported as descriptions with no adversarial warrant. That
  is not evidence against either.
- Novelty. The actuarial-venue sweep that SPEC.md requires is outstanding, so no
  completed sweep and no first-ever claim is asserted anywhere in the submission
  set. This is a sourcing gap, not an overturned claim.
- The API national conjunction tables (first-appearance census, national
  regime-by-year on v3) partly load-shed on the retrieval day and are recorded as
  shed where so; they are confirmatory context, and the v2 counterparts are pinned
  in `results/stage0.json`. Nothing the paper claims depends on them.
- Determinism. SEED=0 throughout; the headline and attack scripts reproduced every
  delta-AUC to four decimals on a re-run after the calibration pull.
- Historical record. `code/05_g2_attack.py` and its output `results/attack.json`
  still compute and store the v1 selection key that picked the smallest cut in the
  star. That key is SUPERSEDED by Finding 6 and no live document reads it. The
  pipeline source is deliberately left unedited because `attacks/ENVELOPE-CHECK.md`
  records its sha256, and an envelope derived from a file that has since been
  rewritten would bound nothing.
- Figures. `figures/visual_abstract.png` is regenerated by
  `code/9v_visual_abstract.py` from the released JSON objects; it carries the
  envelope, the power gate, the event decomposition and the standardised frequency
  ratio, and no withdrawn label.

## What the abstract can carry

In the one loss year in which the two prices can be scored on the same books, the
Risk Rating 2.0 premium does not rank realised flood-claim incidence better than the
fifty-year-old zone-based tariff it replaced. In the 2022 phase-in overlap, where
3.2 million RR2.0 and 0.66 million legacy policies coexist, the discrimination
contrast is delta_AUC = +0.016 (bootstrap 95 per cent interval [-0.007, +0.039],
MDE 0.033). Over the derived specification space of 156 admissible cells the point
estimate runs from -0.0235 to +0.0758, and among the 36 cells that clear the power
gate the largest is +0.0181 with interval [-0.0056, +0.0397]: no powered
specification shows a significant RR2.0 advantage, and none shows a significant
legacy advantage either. The pooled positive is an aggregation effect, with an
aggregation gap of +0.0498 [+0.0232, +0.0775] against an exposure-weighted mean
within-state contrast of -0.0337. Both prices rank the same thing, Hurricane Ian:
their AUCs fall together from about 0.80 to about 0.64 without it, and on the
attritional layer RR2.0 was built to price, a 128-cell factorial reaches at most
0.6555 in 2022, 0.5719 in 2023, 0.6408 in 2024 and 0.5524 in 2025, so no
specification reaches 0.70 and only one loss year reaches 0.65. The measurement
warning is that RR2.0-coded policies bear 93 per cent of the Ian claims and claim at
roughly 48 times the legacy frequency, and that standardising on tract, loss month
and flood-zone group leaves R_std = 20.618 [17.877, 24.236]: the gap is not mostly
composition, so RR2.0-versus-legacy status at loss time is neither exchangeable nor
the exogenous risk shock the mortgage-credit literature has read it as.
