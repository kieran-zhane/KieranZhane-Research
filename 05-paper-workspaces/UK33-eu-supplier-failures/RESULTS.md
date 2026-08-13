# UK-33 RESULTS - the v2 certified claim set: a harmonised supplier-failure registry with measured recall, and the arithmetic limits of cross-regime incidence comparison

This file is the certified results record after the v2 adversarial round of
2026-08-06 (attacks/ATTACK-REGISTER-V2.md, attacks/V2-RUN.md, code/v2/,
results/v2_results.json). It supersedes the v1 results record of 2026-07-24 in
full. Six registered claims were tested, each against a two-sided positive
control gate (a claim-false world the attack must overturn and a claim-true
world it must let survive); all six attacks were admissible. Verdicts: K4 and
K6 SURVIVE (both on thin margins, stated below), K2 and K3 are WEAKENED and
stand only in reduced form, K1 and K5 are OVERTURNED. Everything the v1 record
asserted beyond this file is withdrawn; the target list is
attacks/WITHDRAWN.txt and the machine sweep record is
attacks/v2_withdrawal_sweep.json.

Pipeline: Python only, shared venv, SEED = 0, deterministic; no RNG call is
made anywhere and every permutation reference distribution is exhaustive over
the 720 assignments of six regime labels. Crisis window 2021-09-01 to
2022-06-30. The six census regimes are CZ, DE, ES, FR, GB, NL; the registry
additionally carries BE-VL (Flanders). Primary date basis is `undated_in`
(dated rows in the window, plus rows with no event date whose recorded date
semantics state the crisis window), because under the as-recorded basis DE has
zero dated events, ln(F) is undefined in A2 and the DE sensitivity ratio in A6
is 0/0; deviations and their reasons are logged in attacks/V2-RUN.md.

---

## R1 (from K1, OVERTURNED as a completeness claim; certified as a measurement) - the registry, published with its measured recall

The artefact is `data/processed/registry_g1.csv`: 191 supplier-failure and
exit events across seven jurisdictions (GB 56, ES 69, NL 28, CZ 21, DE 13,
FR 1, BE-VL 3), 178 dated, each row carrying a supplier name where the source
names one, a harmonised event type (eleven distinct types), a fuel, an
explicit date-semantics field (ten distinct conventions), a customer count
where a primary or regulator-quoted source gives one (56 rows), a per-event
source and a graded confidence field (owned_census 56, gazette 70, register
28, register_snapshot 21, press 13, regulator_news 2, official_list+press 1).
Crisis-window rows: 58 as recorded, 71 under `undated_in`.

Measured name-level recall against the only external name list on record, the
European Commission answer to parliamentary question E-000053/2022 (15 named
crisis-window suppliers across NL, CZ, BE and FR), under the registered
normalisation applied identically to both sides:

| jurisdiction | matched / EC-named | recall | registry crisis rows | unmatched EC names (normalised) |
|---|---|---:|---:|---|
| NL | 3 / 6 | 0.5000 | 9 | anode, bv fenor, energyxs |
| CZ | 3 / 5 | 0.6000 | 14 | aplus, bohemia energy company |
| BE-VL | 2 / 3 | 0.6667 | 3 | energiemaatschappij |
| FR | 1 / 1 | 1.0000 | 1 | none |
| pooled | 9 / 15 | **0.6000** | | |

The registered completeness bar was pooled recall >= 0.85 with recall >= 0.70
the OVERTURNED floor; 0.6000 is below the floor, so the completeness reading
of the census is withdrawn and the registry is published WITH its recall. Two
of the six misses are normalisation artefacts of the EC's own text ("B.V
Fenor Energie" with the legal form leading against the registry's "FENOR
B.V."; "Bohemia Energy Company" against "BOHEMIA ENERGY entity s.r.o", where
the registered normaliser strips legal forms only when final); crediting both
by hand gives 11/15 = 0.7333, which is still below the completeness bar. Four
EC-named suppliers are genuinely absent from the registry: Anode Energie and
EnergyXS (NL), A-Plus Energie (CZ), Energiemaatschappij (BE). A registry
carrying more crisis rows than the EC tally names (14 CZ rows against 5 EC
names) still misses names, which is why row counts are not coverage.

Press dependence, reported alongside: press_share is 0.0000 on the
as-recorded window (0 of 58 crisis rows graded press); counting DE's thirteen
undated press-grade rows into the window gives 13/71 = 0.1831. The DE named
list covers 13 of the BNetzA aggregate bound of 38, a named share of 0.3421.

## R2 (K6, SURVIVES) - ten date-semantics conventions, and an administrative-lag correction that cannot be estimated from within the data

The registry's ten distinct date-semantics conventions: failure date (56,
GB); BOE publication date (69, ES); ACM withdrawal date (28, NL); licence
cancellation date (14, CZ); DPI end minus 6 months (7, CZ); court judgment
date (1); access termination date (1); the FR liquidation-date convention
(1); a month-precision-only convention (1); and a no-per-event-date
convention bounded to the crisis window (13, DE).

Sensitivity of the crisis-window narrow count per jurisdiction, S_j =
(max - min) / as-recorded over the four registered treatments (as recorded;
administrative-lag corrected; window widened to 2021-06-01 to 2022-12-31;
window narrowed to 2021-10-01 to 2022-03-31):

| treatment | CZ | DE | ES | FR | GB | NL |
|---|---:|---:|---:|---:|---:|---:|
| (i) as recorded | 14 | 7 | 3 | 1 | 27 | 9 |
| (ii) administrative-lag corrected | 14 | 7 | 3 | 1 | 27 | 9 |
| (iii) widened window | 21 | 7 | 4 | 1 | 29 | 10 |
| (iv) narrowed window | 10 | 7 | 3 | 1 | 18 | 8 |

S_j: CZ 0.7857, GB 0.4074, ES 0.3333, NL 0.2222, DE 0.0000, FR 0.0000.
n_sensitive = 3 (jurisdictions with S_j >= 0.25), exactly the registered
floor. Rank stability: tau-b between the as-recorded incidence rank vector
and each treatment's is 1.0000 for (ii), 1.0000 for (iii), 0.8667 for (iv),
so min_tau_rank = 0.8667 against a WEAKENED threshold of 0.87; the verdict
SURVIVES by 0.0033 on that leg and with zero margin on the n_sensitive leg.

Treatment (ii) is inert, and that inertness is itself the finding: no
jurisdiction records both an administrative date and a non-administrative
date for the same supplier, so the registered correction (shift each
administrative-semantics jurisdiction by its own median administrative gap)
has no within-data estimator; CZ, ES and NL are recorded `unshifted` and (ii)
reproduces (i) exactly. The rank-order change rests on one treatment, the
narrowed window, which reorders CZ against NL. K6 is therefore real but it is
a window-width finding more than a semantics finding, and the manuscript says
so.

## R3 (K4, SURVIVES) - the exposure variable is nested in a three-level hand-coded reset lag

Kendall tau-b between the December 2021 backward-priced-rigidity exposure
(`momentum_gap_lag`: CZ 142.97, DE 139.16, ES 45.25, FR 184.52, GB 130.36,
NL 115.76 EUR/MWh) and the hand-coded revenue reset lag in
`regime_coding.csv` (CZ 12, DE 12, ES 0, FR 12, GB 6, NL 6 months):

tau_EL = **0.8563**, which is the maximum tau-b attainable against a
three-group tied variable with group sizes {0 months: 1 regime, 6 months: 2,
12 months: 3}. The exposure ordering is as close to a relabelling of the lag
code as the statistic permits. Consequences, both exact:

- the true attainable one-sided p-floor of a six-regime permutation test
  whose exposure carries this tie structure is prod(n_k!)/720 = 12/720 =
  **0.016667**, twelve times coarser than the 0.00139 the v1 record reported
  (that number is the floor for six distinct values, which this design does
  not have);
- the effective inferential unit is 3 lag groups, not 6 regimes.

Within-group ordering information beyond the lag code: 4 regime pairs share a
lag value (CZ/DE concordant, CZ/FR discordant, DE/FR concordant, GB/NL
concordant), tau_within = 0.5000, so the price data are not literally
redundant, but every cross-regime exposure result in this design is in
substance a result about `regime_coding.csv`. Thin margin, recorded: SURVIVES
required tau_EL >= 0.85 and the statistic cannot exceed 0.8563 against this
tie structure, so the SURVIVES band is 0.0063 wide.

## R4 (K2, WEAKENED) - the denominator dominates the exposure ordering, at reduced strength

With F the crisis-window narrow failure counts on the primary date basis
(CZ 14, DE 7, ES 3, FR 1, GB 27, NL 9) and N the active-supplier
denominators (CZ 102, DE 1411, ES 397, FR 25, GB 49, NL 19), define
L = ln F, P = ln N, R = L - P. Population moments: var(L) 1.138154, var(P)
2.347091, cov(L, P) 0.031078, var(R) 3.423088; the identity var(R) = var(L)
+ var(P) - 2 cov(L, P) holds to 8.9e-16. Shares: s_P = **0.6766**, s_L =
0.3234, sum exactly 1. Orderings: tau-b(R, P) = -0.6000 against
tau-b(R, exposure) = -0.0667; margin |tau_RP| - |tau_RE| = **0.5333**.

s_P clears its registered 0.65 bar; the margin falls in the registered
WEAKENED band [0.40, 0.60). K2 therefore stands at reduced strength: the
supplier-population denominator carries roughly two thirds of the
cross-regime variance in log incidence and orders the six regimes nine times
more strongly than rigidity exposure does, and the certified wording is "the
denominator dominates the exposure ordering", not "the denominator explains
the dispersion".

Reconciliation with the K3 grid, recorded because the two look as though
they disagree and do not. The K3 envelope (R5 below, code/v2/envelope_check.py)
carries the denominator DEFINITION as a grid dimension, and that dimension is
INERT: tau-b(exposure, incidence) is identical under active and registered in
all 184 paired specifications in which it is defined at both levels, which is
why the shared enumerator now raises on it and why the run acknowledges it
with an inert_ok reason rather than silence. The two statistics are different
estimands over different pairs of variables. K2 correlates R against P; the
grid correlates incidence against E and never against the denominator, so
tau_RP -0.6000 is not a missing extreme of that grid, it is a statistic the
grid does not contain. tau_RE -0.0667 IS contained: it is attained at 30 of
the 368 admissible cells and is the minimum over the 8 fully non-degenerate
ones.

The inertness is a genuine degeneracy of a rank statistic, adjudicated by
measurement in three steps and recorded in `code/v2/_envelope.json` under
`inert_dimension_adjudication`:

- the level IS consumed: the two definitions separate only at ES (397 against
  496) and FR (25 against 65), and the incidence vector the statistic is built
  from differs in 48 of the 112 incidence configurations the grid spans;
- it CANNOT move tau-b: in all 112 configurations the swap preserves every
  pairwise comparison and every tie among the six regimes, and tau-b is a
  function of that pairwise order alone;
- K2 holds at BOTH levels, and more strongly at the other one: tau_RP -0.6000
  with margin 0.5333 and s_P 0.6766 under active, against tau_RP -0.7333 with
  margin 0.6667 and s_P 0.6268 under registered, tau_RE -0.0667 under both.
  The verdict is WEAKENED either way (under registered it is s_P rather than
  the margin that falls in the weakened band). The active leg reproduces this
  file's recorded A2 numbers to better than 5e-7 using the attack's own `_legs`
  function, which is the validation gate for the comparison.

So the certified warning SURVIVES unchanged and no published number moves. The
grid is silent about an effect that is equally present at every level of the
only dimension it varies to look for it, which is exactly when a robustness
sweep carries no information, and MANUSCRIPT.md Section 3.5 now says so in
those terms.

## R5 (K3, WEAKENED) - the detectability bound: the most favourable of 368 admissible specifications does not reach the design's own threshold

A most-favourable-cut search (the registered replacement for the v1
least-favourable rule, which register item U2 shows can only confirm a null)
over a runtime-derived grid: denominator {active, registered} x event
definition {narrow, broad} x confidence floor {7 grades} x fuel
{electricity, electricity+gas, gas, any} x exposure {momentum_gap_lag,
momentum_gap_12m} x date basis {as_recorded, undated_in} = 448 cells, of
which 368 leave all six regimes with a defined incidence.

- max tau = **0.5774** at exact p = 0.166667, at the cell (denominator
  active, narrow, confidence floor gazette, fuel electricity, exposure
  momentum_gap_lag, date basis as_recorded), where the failure vector is
  F = (CZ 0, DE 0, ES 0, FR 1, GB 0, NL 0): five of six regimes tied at
  zero, tau-b inflated by the tie correction. The maximum is attained on a
  64-cell tie set, every member carrying the same France-only failure
  vector; the envelope check (attacks/ENVELOPE-CHECK.md,
  code/v2/envelope_check.py) re-derives the grid from the pipeline sources
  and reproduces the count, both extremes and the winning cells exactly.
- min tau = **-0.4303**, attained at 32 cells, all of them gas-restricted
  and themselves near-degenerate; the first in grid order is (denominator
  active, narrow, confidence floor gazette, fuel gas, exposure
  momentum_gap_12m, date basis as_recorded), F = (CZ 5, DE 0, ES 3, FR 0,
  GB 0, NL 0).
- Only 8 of the 368 admissible cells carry a non-zero count for all six
  regimes (112 carry five zeros). Restricted to those 8 fully non-degenerate
  cells the maximum is tau = **0.4667** at exact p = 0.136111, at the cell
  (active, narrow, confidence floor press, fuel any, exposure
  momentum_gap_12m, date basis undated_in), F = (CZ 14, DE 7, ES 3, FR 1,
  GB 27, NL 9). Both numbers are reported together: the WEAKENED trigger
  (0.5774 >= 0.467) is an artefact of near-degenerate cuts.
- Sign of tau across admissible cells: 50.54 per cent positive, 49.46 per
  cent negative; sign constancy 0.5054, far below the 0.90 that would have
  weakened the sign-robustness conjunct. The direction of the association is
  a specification choice in these data.

Certified form of K3: a measured bound, never an absence-of-evidence claim.
No admissible specification reaches the tau = 0.600 that one-sided exact
permutation inference at p <= 0.05 requires over six labels; the
most-favourable specification reaches 0.5774, and 0.4667 once near-degenerate
cuts are set aside. What this design can establish about a cross-regime
incidence gradient is bounded by that arithmetic, in either direction.

## Withdrawn and not reinstated

Recorded here so the results file itself carries the deficit list; the
patterns are in attacks/WITHDRAWN.txt.

- K1's completeness reading (withdrawn): coverage language of the
  meets-or-exceeds kind; measured pooled recall is 0.6000.
- K5, the Spain ordinal fact (withdrawn): FR carries fewer absolute
  crisis-window failures than ES (1 against 3); over all 720 assignments of
  the active-supplier counts ES is strictly lowest per supplier in 168
  (q = 0.2333); on the headline cut DE sits lower per supplier (7/1411 =
  0.004961 against ES 3/397 = 0.007557); and all three ES crisis rows parse
  as fuel gas, so ES leads only cells that zero it out. The replacement
  observation, NOT a tested claim: the highest-exposure regime (FR) carries
  the fewest absolute crisis-window failures (1).
- The decisive-null framing (withdrawn): the v1 "regime-N" arithmetic was a
  power calculation promoted to a decisive attack (U1), the least-favourable
  cut was a monotone selection identity (U2), and the reported v1 p-floor
  belongs to a design without ties (R3 above gives the true floor 0.016667).
- The imported UK-2 hazard ratios (withdrawn, D3): not computed in this
  workspace; cite, do not claim.
- The per-customer socialisation comparison (withdrawn, D5): two countable
  points and a numerator/denominator unit mismatch (EC final customers over
  electricity-plus-gas delivery points).
- The novelty superlative (withdrawn, D8): not falsifiable by computation on
  this data; at most a not-aware-of statement is licensed.
- Untested and therefore not asserted: the RQ2 mechanism-replication framing
  (D2), the RQ4 regime-response claims (D6, never computed), the
  mechanism-predicts-the-null framing (D9), fiscal-intervention confounding
  (registered third attack, never run: no intervention coding exists in the
  workspace).

## Provenance and determinism

All sources open, no account, no login, no wall bypassed; bytes, sha256 and
URLs in data/raw/MANIFEST.md; access constraints (ERU antibot, VREG timeout,
Legifrance 403) documented with Internet Archive captures of the source
organisations' own pages. `run_all.py` was executed twice and
results/v2_results.json compared byte for byte, identical; that is a build
check, not a robustness result. Every tau-b and variance term above was
re-derived independently with scipy and numpy outside code/v2, agreeing to 4
decimal places (attacks/V2-RUN.md).
