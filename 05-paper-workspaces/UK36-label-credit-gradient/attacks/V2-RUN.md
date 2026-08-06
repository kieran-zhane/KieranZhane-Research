# UK-36 v2 attack run

ANALYST record, run 2026-08-06 under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`. Register:
`attacks/ATTACK-REGISTER-V2.md`, **including AMENDMENT 1**. Code: `code/v2/`.
Interpreter: the shared credit venv. SEED=0 throughout, `numpy.random.default_rng(0)`.
Machine results: `results/v2_results.json` and `attacks/v2_results.json`. Control
datasets: `attacks/controls/`.

Covers all eleven registered attacks. A1, A3, A4, A5, A6, A7 and A9 were run in the
first ANALYST pass and are carried forward unchanged, as AMENDMENT 1 directs. A2 and
A8 were re-run under the amended conditions; A10 and A11 are new.

## 0. Precondition (register section 3.4)

`share_efg` is stored on the 0 to 1 proportion scale in **all four** sample files, so
the units agree and `delta = 0.1`. The exposure enters every fit as `share_efg * 10`
and the statistic is `exp(beta)` per +10 percentage points.

| sample | min | mean | max | rows | areas |
|---|---:|---:|---:|---:|---:|
| E&W | 0.0467 | 0.1673 | 0.5949 | 3,424 | 312 |
| Scotland | 0.0561 | 0.1494 | 0.5051 | 320 | 32 |
| France | 0.0762 | 0.2810 | 0.5867 | 290 | 98 |
| Netherlands | 0.0007 | 0.1089 | 0.2423 | 1,388 | 286 |

Verdict: PASS. No units defect.

## 1. Headline of the run

Eleven attacks registered. **Both controls were built and run before the real data on
every one.** Four passed the two-sided gate. Seven failed it.

| attack | claim | CONTROL-FALSE | CONTROL-TRUE | admissible | real verdict |
|---|---|---|---|---|---|
| A1 coverage selection | C1 | WEAKENED | OVERTURNED | NO | not reported |
| A2 fuel specificity (amended) | C2 | SURVIVES | SURVIVES | NO | not reported |
| A3 equal-precision resample | C3 | OVERTURNED | SURVIVES | YES | **OVERTURNED** |
| A4 influential clusters | C4 | not constructible | SURVIVES | NO | not reported |
| A5 court throughput | C5 | OVERTURNED | OVERTURNED | NO | not reported |
| A6 wild cluster bootstrap | C6 | SURVIVES | SURVIVES | NO | not reported |
| A7 Dutch construction | C7 | SURVIVES | SURVIVES | NO | not reported |
| A8 Irish absence audit (amended) | C8 | OVERTURNED | SURVIVES | YES | **OVERTURNED** |
| A9 mechanical minimum cut | C9 | OVERTURNED | OVERTURNED | NO | not reported |
| A10 area fixed effects | C3 | OVERTURNED | SURVIVES | YES | **SURVIVES** |
| A11 share of cut space | C10 | OVERTURNED | SURVIVES | YES | **OVERTURNED** |

Claim status, applied mechanically (register section 5). **Overturned:** C3 (A3), C8
(A8), C10 (A11). **Dropped for want of an admissible attack:** C1, C2, C4, C5, C6, C7,
C9. **Surviving:** none.

C3 carries two admissible attacks pointing different ways. A3 overturns it as a
cross-country count; A10 finds the England and Wales gradient itself intact under area
fixed effects. Both are recorded. Under the register's mechanical rule one OVERTURNED
is decisive for the claim as written.

## 2. The four admissible attacks

### A3 on C3, equal-precision resampling. OVERTURNED.

1,000 draws, SEED=0, of k local authorities without replacement from the 312 in
`sample_ew.csv`; the S3 rung refitted on each draw; `pi` is the share of draws whose
95 per cent cluster-robust interval lies entirely above 1.

| clusters | pi (real) | pi (CONTROL-FALSE, no gradient) | pi (CONTROL-TRUE, RR 1.60) |
|---:|---:|---:|---:|
| 32 (Scottish count) | **0.192** | 0.134 | 0.942 |
| 98 (French count) | 0.400 | 0.234 | 1.000 |
| 286 (Dutch count) | 0.995 | 0.690 | 1.000 |

Registered threshold: OVERTURNED below 0.50. Observed 0.192. The full-sample E&W S3
estimate is 1.1123 (1.0401 to 1.1895) on 312 clusters. At the Scottish cluster count
the same panel with the same gradient resolves an interval above 1 in fewer than one
draw in five, at the French count in two in five. "Replicates in one of four
countries" is a statement about cluster counts, not about effect sizes. Controls
behaved as registered. CONTROL-FALSE returned 0.134 at 32 clusters against the 0.05
the ADVERSARY expected, itself evidence of cluster-robust over-rejection at that
cluster count.

### A8 on C8, Irish absence audit, amended. OVERTURNED.

Programmatic enumeration of 12,926 real objects plus the two decoys AMENDMENT 1 A1.4
requires: 18 machine-readable files behind the 9 datasets at
`data.courts.ie/en/datasets`, and all 12,908 cubes in the CSO PxStat `ReadCollection`
catalogue. Flagged where a dimension or label matched `county|local
authority|administrative area|court office|region` **and** a label matched
`arrear|possession|repossession|insolven|bankrupt|judgment|debt`.

**Decoy test passed. Neither decoy was flagged**, so the conjunction is intact:
`["County","Year"] x "Average dwelling floor area"` (geography only) and
`["State","Quarter"] x "Mortgage arrears over 90 days"` (concept only) returned no
hit. Five real hits. The decisive one is **HSQ13, "Local Authority Loan Arrears",
dimension "Local Authority"**, a sub-national machine-readable Irish arrears series in
the audited open catalogue. The others are HFC15, HFC29, HFC2015 and HFC2029,
Household Finance and Consumption Survey debt cubes carrying a Region dimension.
Registered threshold: OVERTURNED on one or more hit. C8 falls; the audited absence was
a property of the search, not of the world. Controls behaved as registered: the
concept pattern replaced by `BER|building energy rating|income` returned 216 hits
including both EBA02 and CIA02 (OVERTURNED, enumerator not broken, neither decoy among
them); restricted to the CBI mortgage arrears resource the enumeration returned no hit
(SURVIVES).

### A10 on C3, area fixed effects on a cumulative exposure. SURVIVES.

**Precondition passed.** `share_efg_cum(a,t)` built from
`ew_epc_la_year_band_fuel.csv` and joined to `sample_ew.csv` at a join rate of
1.000000 with 0 unmatched areas. Between-area SD of the area mean 0.063133, mean
within-area SD 0.023158, ratio **0.3668** against the registered 0.20 floor, so the
design has within-area identification and the NOT IDENTIFIED outcome does not apply.
Every S3 conditioner is time-invariant within area in `sample_ew.csv`, each taking one
value per local authority, so all four are absorbed by the area dummies; that is
recorded in the results object.

| fit | exposure | fixed effects | RR per +10pp | 95 per cent interval |
|---|---|---|---:|---|
| (i) | `share_efg_cum` | year | 1.1212 | 1.0639 to 1.1816 |
| (ii) | `share_efg_cum` | year + local authority | **1.2999** | 1.1607 to 1.4558 |
| (iii) | `share_efg` published | year | 1.1123 | 1.0401 to 1.1895 |

Registered condition: OVERTURNED if fit (ii) falls below 1.000, or if it covers 1.000
while fit (i) excludes it. Fit (ii) is 1.2999, excludes 1.000, and is above fit (i)
rather than 0.050 or more below it. SURVIVES. The England and Wales gradient is not an
artefact of time-invariant between-area composition: removing every between-area
comparison leaves it larger, not smaller.

Controls behaved as registered. CONTROL-FALSE, a purely between-area process tuned to
fit (i) = 1.1998, returned fit (ii) = 1.0266 (0.9905 to 1.0640), covering 1.000, so
the area dummies absorbed the between-area gradient and the attack returned
OVERTURNED. CONTROL-TRUE, with a real within-area gradient, returned fit (ii) = 1.2044
and SURVIVES. Deviation 12 records the CONTROL-FALSE auxiliary tolerance.

### A11 on C10, share of the enumerated cut space. OVERTURNED.

A9's enumerator was re-used with no change. Cell counts reproduce A9's exactly (168,
128, 120, 156), the mechanical check that the space is the same.

| country | cells | cells excluding 1 | f |
|---|---:|---:|---:|
| England and Wales | 168 | 105 | **0.625** |
| Scotland | 128 | 0 | 0.000 |
| France | 120 | 42 | 0.350 |
| Netherlands | 156 | 2 | 0.013 |

Registered threshold: OVERTURNED if f is 0.50 or above in England and Wales. Observed
0.625. The English conditional gradient excludes 1 in five cells of every eight in the
space over which the least-favourable cut was minimised, so reporting only the minimum
is a selective summary of that space. C10 falls in the direction that favours the
English result, not against it. Controls behaved as registered: a uniform RR 1.40
panel gave f = 1.000 (OVERTURNED, above the required 0.90) and an RR 1.00 null panel
gave f = 0.0952 (SURVIVES, below the required 0.10). That 0.0952 against a nominal
0.05 is the same over-rejection A3's control found.

## 3. The seven inadmissible attacks, with the control that failed

**A1, C1. CONTROL-FALSE returned WEAKENED, CONTROL-TRUE returned OVERTURNED.** The
registered condition and the registered controls are mutually inconsistent.
CONTROL-FALSE, bisected to an uncontrolled S0 of 1.1997, gives a coverage-controlled
1.0029 (0.9966 to 1.0092), a downward move of 0.197, so the OVERTURNED clauses ("above
1.000 by more than 0.02", "upper bound above 1.15") cannot fire and the WEAKENED
clause does. CONTROL-TRUE, a genuine 1.20 gradient with no coverage term, gives 1.2039
uncontrolled and 1.2032 controlled, tripping a level clause although coverage moved
nothing. The one reading passing both controls deletes two of three registered
clauses, so it was not adopted.

**A2, C2. CONTROL-FALSE returned SURVIVES, under the amended condition too.** Re-run
under AMENDMENT 1 A1.2. **The amendment's premise does not hold in the data.**
`corr(mains_gas share, offgas_share)` is **-0.916**, not -1, because `unknown` fuel
carries 1.63 per cent of certificates on average and breaks the affine identity. The
|corr| >= 0.95 rule therefore excluded nothing, the counted set S is the seven
categories other than `unknown`, and `len(S) = 7 >= 3` so A2 is not deleted for want
of members. CONTROL-FALSE still fails for the reason the first pass found: where the
synthetic fuel shares are rescaled proxies of standardised deprivation and the outcome
is deprivation-driven, none reverses, all seven landing between 0.9619 and 0.9907
against an S0 of 0.9474, because conditioning on such a proxy moves the estimate down
while reversal is an upward move to 1.150 or above. CONTROL-TRUE behaved as registered
(SURVIVES; only the real off-gas share reverses, to 1.1976 from an S0 of 0.5698). C2
is dropped; the real statistic is in the results object and is not adjudicable.

**A4, C4. CONTROL-FALSE not constructible.** The register plants the Scottish negative
in Aberdeen City and Aberdeenshire. On the within-gas E-or-worse share those two rank
12th and 13th of 30, the peak being Na h-Eileanan Siar at 0.266 against Aberdeen
City's 0.058, so suppressing their counts manufactures a positive gradient. Bisection
saturated at `c = 6.0` with a full-sample estimate of 1.3265, never approaching the
registered 0.70. CONTROL-TRUE behaved as registered (maximum pair-drop 0.7008).

**A5, C5. CONTROL-TRUE returned OVERTURNED.** In a world with RR 1.175 in every year
and the 0.15 moratorium multiplier, so the window contrast is null by construction, no
post window exceeds the pre window (1.1868, 1.1468, 1.1808) but the clause "a 95 per
cent lower bound above 1.10" fires on the post-late window. A condition firing
whenever the gradient exceeds about 1.13 cannot distinguish a steepening from a level.

**A6, C6. CONTROL-FALSE returned SURVIVES.** Both control panels are pure Poisson
draws about year effects, removing the cluster-level overdispersion the MDE measures.
The 12-departement panel meant to be badly imprecise returned a bootstrap standard
error of 0.0082 and an MDE of 1.023, against 0.0288 and 1.088 for the real
98-departement French leg: more precise than the thing it degrades. The register does
not specify the error structure and none was substituted after the fact.

**A7, C7. CONTROL-FALSE returned SURVIVES.** Uniform random reassignment of the
483,851 defunct-prefix dwelling certificates spreads a nationally representative
admixture over 342 live municipalities, so each share barely moves: baseline 1.1562
against live-prefix-only 1.1309, a maximum absolute log difference of 0.0332 against a
threshold of log(1.10) = 0.0953. That is operationally the same construction as
CONTROL-TRUE, which gave 0.0300.

**A9, C9. CONTROL-TRUE returned OVERTURNED.** The enumerator is sound: it discovered
the dimensions from the pipeline modules, fitted 168, 128, 120 and 156 cells, and on
CONTROL-FALSE found the cell injected in the deprivation-measure dimension (argmin `S3
x year_eq_2024 x gas_off x only_depriv_injected`, 0.7956), the UK-35 truncation defect
the control was built to detect. CONTROL-TRUE fails: on a homogeneous synthetic
pipeline the enumerated minimum still lands far below the printed value (Scotland
0.3029 against 0.6744, Netherlands 0.7737 against 0.9413, England and Wales 0.9491
against 1.0236). A minimum over 120 to 224 noisy cells has a large downward bias and a
random argmin, so "match within 0.02 on value and identity" cannot be met even on a
homogeneous pipeline.

## 4. Deviations from the register

1. **Scope.** AMENDMENT 1 forces a re-run of A2, A8, A10 and A11 only and states the
   other seven are untouched. Those seven are carried forward from the first pass
   verbatim and were not re-executed.
2. **Estimator.** Register sections 3.2 and 3.3 were followed rather than
   `code/g2_common.py`. E&W S0 therefore excludes `nation` (0.9672 against the
   published 0.9494) and E&W deprivation enters as the registered interaction, giving
   S3 1.1123 against the published 1.1140. Scotland, France and the Netherlands
   reproduce the published rungs exactly.
3. **A1 bisection interval.** The registered `[0, 4]` cannot reach an S0 of 1.200
   because `corr(share_efg, log cov)` is negative in E&W (-0.1046), so it was mirrored
   and widened to `[-20, 0]`; `b* = -14.06` gives 1.1997. The falsification condition
   was implemented literally and the alternative move-only reading, recorded under
   `detail.alternative_move_only_reading`, was not adopted.
4. **A2 counted set.** Under AMENDMENT 1 A1.2 the |corr| >= 0.95 rule excluded no
   category, so `mains_gas` remains in S. Nothing was adjusted; the correlation table
   is in the results object and in `attacks/controls/a2_fuel_shares_ew.csv`.
5. **A4 sweep size.** The Scottish within-gas subsample has 30 councils, not 32
   (Orkney and Shetland fall below the 100 gas-certificate floor), so the sweep is 30
   single drops and 435 pair drops, not 496.
6. **A6 bootstrap form.** A wild resample of a count can be negative, so the
   null-imposed wild cluster bootstrap runs on the cluster score with a one-step
   Newton update, Rademacher weights, 999 replications, SEED=0.
7. **A7 control outcome magnitude.** The register does not state the gradient at which
   the control outcomes are generated. RR 1.20 per 10pp was used, the register's own
   default elsewhere.
8. **A8 statistic labels.** `ReadCollection` carries no per-cube statistic labels and
   12,908 `ReadMetadata` calls were not made; matching used cube titles and dimension
   labels, a subset of the registered search. Hits were found regardless and both
   control requirements were met. The audit runs from the cached copies in
   `attacks/controls/ie_audit/` fetched in the first pass.
9. **A9 dimension discovery.** Dimensions were discovered by `ast` inspection of
   `code/07_g2_attack.py` and `code/11_nl_g2_leg.py` rather than by executing them, so
   the published `results/*.json` were not overwritten.
10. **A10 collinearity handling.** The register does not say how to treat conditioners
    absorbed by area dummies. Columns run constant, area dummies, year dummies, S3
    conditioners, exposure last, and a Gram-Schmidt rank filter drops linearly
    dependent columns left to right. The exposure is last so a rank-deficient exposure
    would be dropped and detected, not silently retained.
11. **A10 bisection.** The realised estimate is a step function of the generating
    coefficient (integer Poisson draws), so bisection can straddle the registered band
    without entering it. Bisection is followed by a local grid of 201 points around
    its best value, searching the same registered target harder. No pass criterion was
    changed and no seed was varied.
12. **A10 CONTROL-FALSE auxiliary tolerance.** The control returned the required
    OVERTURNED and its bisection target (fit (i) = 1.200 +/- 0.005) was met at 1.1998.
    The further requirement that fit (ii) "land within 0.02 of 1.000" missed by 0.0066
    (1.0266, interval 0.9905 to 1.0640, covering 1.000). The control was **not**
    adjusted to close that gap, which would have meant tuning a control until it
    passed. The results object records both readings: `admissible` true on the
    protocol's two-sided verdict gate, `admissible_strict_construction_tolerances`
    false. Under the strict reading A10 is inadmissible and C3 loses one of two
    attacks; C3's status is unchanged either way, because A3 overturns it.
13. **A11 residual verdict.** The registered conditions leave one case unspecified,
    England and Wales below 0.35 while another country is at or above it. That case is
    recorded as WEAKENED. It did not arise.

## 5. What this leaves

Nothing in the kept set survives as written. Three claims are overturned on admissible
attacks and seven are dropped because their attacks cannot be shown capable of
failing. The register anticipated the outcome and named it: a paper that does not
survive is a finding. Four results are worth carrying forward, all measured.

1. **A3.** The "one of four countries" count is a cluster-count artefact. The English
   panel resolves its own gradient in 19.2 per cent of 32-cluster subsamples and 40.0
   per cent of 98-cluster subsamples.
2. **A8.** A sub-national machine-readable Irish arrears series does exist, CSO HSQ13
   at Local Authority grain, so the Irish leg is not absent and can be built.
3. **A10.** The England and Wales gradient is not a between-area artefact. Area fixed
   effects on a cumulative time-varying exposure return 1.2999 (1.1607 to 1.4558)
   against 1.1212 between areas. This is the first estimate in the paper that is not
   cross-sectional.
4. **A11.** The English gradient excludes 1 in 62.5 per cent of the enumerated cut
   space, against 0.0 in Scotland, 35.0 in France and 1.3 in the Netherlands.

Points 3 and 4 agree with each other and disagree with the paper's own framing: the
England and Wales result is more robust than the least-favourable cut device made it
look, while the cross-country comparison it was embedded in is not identified at the
cluster counts available. Two of the register's diagnoses are also confirmed: A9's
CONTROL-FALSE shows the published four-cell list does not span the deprivation-measure
dimension, and its CONTROL-TRUE shows no enumerated minimum can be compared with a
printed value at a 0.02 tolerance. The least-favourable-cut device should be removed
rather than repaired.
