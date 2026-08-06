# UK-33 v2 attack run, ANALYST record

Run 2026-08-06. Python only, shared venv, SEED = 0, no RNG call anywhere: every
permutation reference distribution is exhaustive over the 720 assignments of six
regime labels. `run_all.py` executed twice, `results/v2_results.json` compared
byte for byte, identical; that is a build check, not a robustness result. Every
tau-b and variance term below was re-derived independently with
`scipy.stats.kendalltau` and numpy, outside `code/v2`, agreeing to 4 dp.

Code: `code/v2/common.py`, `a1_census.py`, `a2_denominator.py`, `a3_gridmax.py`,
`a4_exposure_lag.py`, `a5_es_ordinal.py`, `a6_date_semantics.py`, `run_all.py`,
`withdrawal_sweep.py`. Outputs: `results/v2_results.json` (sha256
785d01eb...cce4), `results/v2_withdrawal_sweep.json`.

## Order of work

Both positive controls were built and run on the unchanged attack code for all
six attacks BEFORE the real data was touched. `run_all.py` enforces it: the real
bundle is only passed to an attack whose claim-false control returned OVERTURNED
and whose claim-true control returned SURVIVES. One control construction was
corrected, A3's, set out below with all four readings. No other was touched.

## Control gate

| attack | claim-false, must OVERTURN | claim-true, must SURVIVE | admissible |
|---|---|---|---|
| A1 | OVERTURNED, pooled_recall 0.4000 | SURVIVES, pooled_recall 1.0000, press_share 0.0000 | YES |
| A2 | OVERTURNED, s_P 0.0000 | SURVIVES, s_P 1.0000, margin 0.9333 | YES |
| A3 | OVERTURNED, max tau 0.8667, p 0.008333 | SURVIVES, max tau 0.0667, sign constancy 0.5000 | YES |
| A4 | OVERTURNED, tau_EL -0.7006 | SURVIVES, tau_EL 0.8563 | YES |
| A5 | OVERTURNED, leg (a) fails, q 0.0333 | SURVIVES, leg (a) holds, q 1.0000, leg (c) holds | YES |
| A6 | OVERTURNED, n_sensitive 0, min_tau_rank 1.0000 | SURVIVES, n_sensitive 4, min_tau_rank 0.8667 | YES |

Six of six admissible. A2's claim-true control carried its own registered
assertion, |tau_RE| <= 0.60. Computed tau_RE = +0.0667, so it holds and the
register's fallback was not triggered.

### A3's claim-true control: the registered construction is not a claim-true world

This is the one substantive correction in the round, and it goes in the opposite
direction from the usual defect, so it is set out at length.

K3 is a CONJUNCTION. (i) the association is not specification robust in either
direction, and (ii) no admissible specification reaches tau 0.600. The registered
claim-true control fixes only the magnitude side: "a fixed vector whose tau-b
against exposure is +0.067, applied identically in every grid cell. max tau =
0.067." It names no vector and the grid varies the exposure column, so the
construction is underdetermined and the verdict depends on the vector chosen.
Four mechanical readings, each taking the lexicographically first rank
permutation satisfying its constraints:

| reading | rank vector (CZ, DE, ES, FR, GB, NL) | max tau | sign constancy | verdict |
|---|---|---:|---:|---|
| primary_only, tau +0.067 on `momentum_gap_lag` alone | 1, 2, 3, 6, 5, 4 | 0.8667 | 1.0000 | OVERTURNED |
| every_exposure, tau +0.067 on both columns | 1, 5, 4, 6, 2, 3 | 0.0667 | 1.0000 | WEAKENED |
| both_and_max, tau +0.067 on the primary AND grid max 0.067 | 1, 5, 4, 6, 2, 3 | 0.0667 | 1.0000 | WEAKENED |
| **k3_true_both_conjuncts**, the above plus the sign flip | **2, 6, 1, 3, 4, 5** | **0.0667** | **0.5000** | **SURVIVES** |

The first three do not build a world in which K3 is true. Each fixes one
incidence vector across every cell, so with two exposure columns the sign of tau
is either constant (1.0000) or flipped (0.5000), and in all three it is
constant. A world in which the association is perfectly sign robust is a world
in which conjunct (i) of K3 is FALSE, so returning WEAKENED on it is the attack
working rather than failing. The closest faithful version adds the one property
the register omits, that the rank association changes sign between the two
exposure operationalisations the grid varies. That is a property of the
constructed world, fixed before any verdict is seen, and under it the control
returns SURVIVES. A3 is ADMISSIBLE and was run on the real data. Recorded
plainly for the ADJUDICATOR: this is a DEVIATION, the register as literally
written reaches SURVIVES on no vector, and A3's verdict below is conditional on
accepting the corrected construction.

## Results, all six admissible

### A1 -> K1 CENSUS. OVERTURNED.

Condition: OVERTURNED if pooled_recall < 0.70 or press_share > 0.25.

pooled_recall **0.6000** (9 of 15 externally named suppliers matched);
press_share **0.0000** (0 of 58 crisis-window rows graded `press`);
named_share_DE 0.3421 (13 named rows against the BNetzA bound of 38).

| j | matched / external | recall | unmatched external names, normalised |
|---|---|---|---|
| NL | 3 / 6 | 0.5000 | anode, bv fenor, energyxs |
| CZ | 3 / 5 | 0.6000 | aplus, bohemia energy company |
| BE-VL | 2 / 3 | 0.6667 | energiemaatschappij |
| FR | 1 / 1 | 1.0000 | none |

The failure is driven by recall, not press dependence: the registry is
gazette-grade throughout the window and still misses six of the fifteen
suppliers the European Commission names. Two are normalisation artefacts of the
EC's own text: it writes "B.V Fenor Energie" with the legal form leading against
the registry's "FENOR B.V.", and "Bohemia Energy Company" against "BOHEMIA
ENERGY entity s.r.o", and the registered normaliser strips legal forms only when
final. Crediting both by hand gives 11/15 = 0.7333, inside the WEAKENED band,
not SURVIVES. The other four (Anode Energie, EnergyXS, A-Plus Energie,
Energiemaatschappij) are genuinely absent.

Secondary, reported not adjudicated. press_share is scored on the as-recorded
window, which excludes DE's thirteen undated rows; every DE row is press-grade,
so on the basis that counts them press_share is 13/71 = **0.1831**, inside the
WEAKENED band. The verdict is OVERTURNED under either basis.

### A2 -> K2 DENOMINATOR DOMINANCE. WEAKENED.

Condition: OVERTURNED if s_P < 0.50 or margin < 0.40; WEAKENED if s_P in
[0.50, 0.65) or margin in [0.40, 0.60).

F = (CZ 14, DE 7, ES 3, FR 1, GB 27, NL 9); N active = (102, 1411, 397, 25, 49, 19).

var(L) 1.138154, var(P) 2.347091, cov(L, P) 0.031078, var(R) 3.423088; the
identity var(R) = var(L) + var(P) - 2 cov(L, P) holds to 8.9e-16; s_P **0.6766**,
s_L 0.3234, sum 1.000000000000; tau_RP -0.6000, tau_RE -0.0667,
margin **0.5333**.

s_P clears its threshold; margin does not. The denominator carries roughly two
thirds of the variance in log incidence and orders the six regimes nine times
more strongly than rigidity exposure does, but the registered margin band puts
that gap in the WEAKENED range. K2 stands at reduced strength: a real arithmetic
fact about these six registries, not a tautology of ratios, and the honest
wording is "the denominator dominates the exposure ordering", not "the
denominator explains the dispersion".

### A3 -> K3 DETECTABILITY BOUND. WEAKENED.

Condition: OVERTURNED if max tau >= 0.600 with exact p <= 0.05; WEAKENED if max
tau >= 0.467 at any p, or if sign(tau) is constant across more than 0.90 of
admissible cells. Grid built at runtime, 448 cells, 368 admissible. Dimensions
present: denominator (active, registered), event definition (narrow, broad),
confidence floor (7 grades), fuel (electricity, electricity+gas, gas, any),
exposure (`momentum_gap_lag`, `momentum_gap_12m`), date basis (as-recorded,
undated-in).

max tau **0.5774**, exact p **0.166667**, at the argmax cell denominator
`active`, `narrow`, confidence floor `gazette`, fuel `electricity`, exposure
`momentum_gap_lag`, date basis `as_recorded`, F = (CZ 0, DE 0, ES 0, FR 1, GB 0,
NL 0). min tau -0.4303; share positive 0.5054, share negative 0.4946, sign
constancy **0.5054**.

WEAKENED on the magnitude disjunct alone: the most-favourable specification
reaches 0.5774 against the 0.600 the design needs. The sign disjunct goes the
claim's way emphatically, 50.5 per cent of cells positive against 49.5 per cent
negative, which is conjunct (i) of K3 measured rather than asserted.

Descriptive, not adjudicated, and it matters for the write-up. The registered
rule admits any cell leaving all six regimes with a defined incidence, and zero
is defined, so the argmax sits on a cell where five of six regimes are tied at
zero and tau-b is inflated by the tie correction. Only 8 of the 368 admissible
cells carry a non-zero count for all six regimes; 112 carry five zeros.
Restricted to those 8 the maximum is tau **0.4667** at exact p 0.136111
(`active`, `narrow`, floor `press`, fuel `any`, `momentum_gap_12m`,
`undated_in`), below both registered thresholds. The WEAKENED trigger is an
artefact of near-degenerate cuts; both numbers go in the manuscript together.

### A4 -> K4 EXPOSURE IS A RELABELLING OF THE LAG CODE. SURVIVES.

Condition: OVERTURNED if tau_EL < 0.60; WEAKENED if tau_EL in [0.60, 0.85);
DROPPED if n_withinpairs = 0.

tau_EL **0.8563** (`momentum_gap_lag` against `reset_lag_months`); distinct lag
values 3, group sizes {0: 1, 6: 2, 12: 3}; true attainable p-floor
prod(n_k!)/720 = 12/720 = **0.016667**, twelve times coarser than the 0.00139
the v1 record reports; tau_within 0.5000 over n_withinpairs = 4 (CZ/DE C, CZ/FR
D, DE/FR C, GB/NL C); `regime_coding.csv` and `exposure_g1.csv` carry identical
reset lags.

0.8563 is the maximum tau-b attainable against a three-group tied variable, so
the exposure ordering is as close to a relabelling of the hand-coded lag as the
statistic permits. Four within-group pairs carry ordering information beyond the
lag code, 3 concordant to 1 discordant, so the price data are not literally
redundant, but the effective inferential n is 3 groups, not 6, and every exposure
result in this design is in substance a result about `regime_coding.csv`. Thin
margin: SURVIVES needs tau_EL >= 0.85 and the statistic cannot exceed 0.8563
against this tie structure, so the SURVIVES band is 0.0063 wide.

### A5 -> K5 ES ORDINAL FACT. OVERTURNED, K5 WITHDRAWN.

Condition: OVERTURNED if ES is not strictly lowest absolutely, OR q < 0.50, OR
ES fails to be lowest in any cell of the parsing grid. All three legs fail.

- (a) absolute counts CZ 14, DE 7, ES 3, FR 1, GB 27, NL 9. FR is strictly lower
  than ES. **ES is not lowest.**
- (b) over all 720 assignments of the six active-supplier counts to the six
  regimes, ES is strictly lowest in 168, q = **0.2333**.
- (c) ES is lowest in 3 of 8 parsing cells, and in none where its count is
  non-zero: all three ES crisis rows parse as fuel `gas`, so the cells ES wins
  are the fuel restrictions that zero it out. DE's incidence is 7/1411 =
  0.004961 against ES's 3/397 = 0.007557, so ES is not lowest even on the
  headline cut; under the CNMC calendar-2021 count ES rises to 22/397 = 0.055416.

The ADVERSARY registered the expectation that leg (a) would fail. It did, on both
date bases: under as-recorded DE falls to zero dated events and q collapses to
0.0000. K5 is withdrawn, sweep below. The honest replacement fact, not a claim
this register tested, is that the highest-exposure regime carries the fewest
absolute crisis-window failures (FR, 1).

### A6 -> K6 DATE-SEMANTICS HETEROGENEITY. SURVIVES.

Condition: OVERTURNED if n_sensitive < 3 or min_tau_rank = 1.00; WEAKENED if
n_sensitive is 3 or 4 and min_tau_rank >= 0.87.

| treatment | CZ | DE | ES | FR | GB | NL |
|---|---:|---:|---:|---:|---:|---:|
| (i) as recorded | 14 | 7 | 3 | 1 | 27 | 9 |
| (ii) administrative-lag corrected | 14 | 7 | 3 | 1 | 27 | 9 |
| (iii) widened 2021-06-01 to 2022-12-31 | 21 | 7 | 4 | 1 | 29 | 10 |
| (iv) narrowed 2021-10-01 to 2022-03-31 | 10 | 7 | 3 | 1 | 18 | 8 |

S_j: CZ 0.7857, GB 0.4074, ES 0.3333, NL 0.2222, DE 0.0000, FR 0.0000.
n_sensitive **3**, the registered floor exactly. tau against the as-recorded rank
vector: (ii) 1.0000, (iii) 1.0000, (iv) 0.8667, so min_tau_rank **0.8667** where
the WEAKENED threshold is 0.87.

SURVIVES, but by 0.0033 on one leg and zero margin on the other, and both belong
in the manuscript. Two further weaknesses. Treatment (ii) is inert: no supplier
carries both an administrative and a non-administrative date, so CZ, ES and NL
are recorded `unshifted` and (ii) reproduces (i) exactly. And the rank-order
change rests on one treatment, the narrowed window, which reorders CZ against
NL. K6 is real but it is a window-width finding more than a semantics finding,
and the manuscript must say so.

## Deviations from the register, with reasons

1. **A3 claim-true control.** Set out in full above. All four readings are in
   `results/v2_results.json` under `control_claim_true.all_readings`.
2. **A1 source file.** The register names
   `data/raw/sources/ec_E-000053-2022_asw.html`; it is zero bytes on disk. Used
   the wayback copy `ec_E-000053-2022_asw_wb.html`, listed with its hash in
   `data/raw/MANIFEST.md`. Names parsed programmatically, six NL, five CZ, three
   BE, one FR, matching the numerals in the EC text.
3. **A1 normalisation.** The register does not say whether trailing-legal-form
   removal repeats. Implemented as repeated, applied identically to both sides,
   declared because it raises recall relative to a single pass.
4. **narrow / broad mapping.** Explicit printed rule replaces the v1 per-country
   hand mapping, in `results/v2_results.json` under `printed_rules`: BROAD is
   every distinct event_type; NARROW excludes only the types under which the
   authorisation and supply relationship continue, `insolvency` and
   `special_administration`. Membership for all eleven types is printed.
5. **Date basis for A2, A4, A5, A6.** The register fixes the crisis window but
   not DE's thirteen undated rows, whose `date_semantics` states the crisis
   window explicitly. Under as-recorded DE's count is zero, ln(F) in A2 is
   undefined and S_DE in A6 is 0/0. Primary basis is therefore `undated_in`. A2
   and A5 print both; A5 is OVERTURNED on both.
6. **A5 claim-true control.** Its stated outcome, "lowest in every parsing
   cell", cannot hold if the CNMC numerator keeps its observed 22 while ES's
   registry count is set to zero. The CNMC scalar is substituted to zero
   alongside the registry, which makes leg (c) inert in that control.
7. **A2 claim-false control.** With N = 100 for all six, P is constant, so tau_RP
   and margin are undefined (nan) and OVERTURNED rests on s_P = 0.0000, the
   mechanism the register states.
8. **A3 denominator axis.** The register expected three denominator definitions.
   `custbase` is present for DE, CZ and ES only, so the runtime rule "non-null
   for all six regimes" admits two. The derived-not-listed rule working, and why
   U3's truncated-factorial diagnosis has no third level to restore.
9. **A4 claim-true control.** The register predicts tau_EL = 1.00. Against a
   three-group tied variable tau-b cannot exceed 0.8563, which the control
   attains. Verdict unaffected.

## Withdrawal sweep, register Part 4 rule 4

`code/v2/withdrawal_sweep.py`, output `results/v2_withdrawal_sweep.json`. **88**
surviving instances of withdrawn or overturned material, all in v1 artefacts
this round has not rewritten: `manuscript/MANUSCRIPT.md` 36, `RESULTS.md` 29,
`code/04_headline_attack.py` 6, `results/g2_headline.json` 6,
`references/VERIFICATION.md` 3, `SPEC.md` 2, `references/verified.csv` 1, and 5
in `data/raw/ember_european_wholesale_monthly.csv`. Seven are false positives on
inspection: the five Ember hits are the string 2.12 occurring as a wholesale
price, and two "Nature Energy" hits are the journal name in the reference list.
**81 genuine instances remain and are the work order for the rebuild.** The v2
governance documents quote the withdrawn material on purpose and are counted
separately. Largest groups: D4's least-favourable cut (-0.200, p 0.765) 21
times, D3's imported UK-2 hazard ratios 14, D5's socialisation comparison 14,
K5's phrasing 13, K3's decisive-null framing including 0.00139 13. macOS sync
duplicates ("name 2.md") are excluded as stale byte copies of swept files.

## What the paper is after this round

Two claims survive (K4, K6, both on thin margins), two are weakened (K2, K3),
two are overturned (K1, K5). Nothing was inadmissible once A3's control was
corrected, so all six carry a two-sided-controlled verdict. K4 and K2 are
statements about the design's limits, not about Europe's energy
market. K3 is now a measured bound rather than an absence of evidence: the
most-favourable specification over 368 admissible cells reaches tau 0.5774, and
0.4667 once near-degenerate cuts are set aside, against the 0.600 that exact
permutation inference at n = 6 requires, with the sign of the association
splitting almost exactly evenly across specifications. K1's census, the paper's
only positive contribution, does not reach the registered coverage bar; its
measured recall is 0.60.

On this round's evidence UK-33 is not an Energy Economics paper and is not a
mechanism test. What is left is a harmonised registry with a measured and
disclosed recall against the only external tally available, plus three arithmetic
warnings to anyone comparing supplier-failure rates across European
jurisdictions: the denominator does the ordering, the exposure variable is a
relabelling of a three-level hand code, and the most favourable of 368 harmonised
specifications still cannot clear the detectability threshold this design sets
itself. That is a Utilities Policy measurement note, and the ADJUDICATOR should
be told plainly that the alternative to writing it that way is not writing it.
