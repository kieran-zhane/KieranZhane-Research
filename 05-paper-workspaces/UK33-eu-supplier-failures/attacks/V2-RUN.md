# UK-33 v2 attack run, ANALYST record

Run 2026-08-06. Python only, shared venv, SEED = 0, no RNG call anywhere:
every permutation reference distribution is exhaustive over the 720 assignments
of six regime labels. Re-run twice, outputs compared field by field, identical.

Code: `code/v2/common.py`, `a1_census.py`, `a2_denominator.py`,
`a3_gridmax.py`, `a4_exposure_lag.py`, `a5_es_ordinal.py`,
`a6_date_semantics.py`, `run_all.py`, `withdrawal_sweep.py`.
Outputs: `results/v2_results.json`, `results/v2_withdrawal_sweep.json`.

## Order of work

Both positive controls were built and run on the unchanged attack code for all
six attacks BEFORE the real data was touched. `run_all.py` enforces this: the
real bundle is only passed to an attack whose claim-false control returned
OVERTURNED and whose claim-true control returned SURVIVES. No control was
adjusted to make it pass.

## Control gate

| attack | claim-false, must OVERTURN | claim-true, must SURVIVE | admissible |
|---|---|---|---|
| A1 | OVERTURNED, pooled_recall 0.4000 | SURVIVES, pooled_recall 1.0000, press_share 0.0000 | YES |
| A2 | OVERTURNED, s_P 0.0000 | SURVIVES, s_P 1.0000, margin 0.9333 | YES |
| A3 | OVERTURNED, max tau 0.8667, p 0.008333 | **WEAKENED**, max tau 0.0667, sign constancy 1.0000 | **NO** |
| A4 | OVERTURNED, tau_EL -0.7006 | SURVIVES, tau_EL 0.8563 | YES |
| A5 | OVERTURNED, leg (a) fails, q 0.0333 | SURVIVES, leg (a) holds, q 1.0000, leg (c) holds | YES |
| A6 | OVERTURNED, n_sensitive 0, min_tau_rank 1.0000 | SURVIVES, n_sensitive 4, min_tau_rank 0.8667 | YES |

A2's claim-true control carried its own registered assertion, |tau_RE| <= 0.60.
Computed tau_RE = +0.0667, so the assertion holds and the register's fallback
(replace exposure with a rank-orthogonal vector) was not triggered.

### A3 is INADMISSIBLE, and it cannot be repaired by choosing a better control

K3's registered WEAKENED rule fires on either of two disjuncts. The second is
"sign(tau) is constant across more than 0.90 of admissible cells". The
registered claim-true control fixes ONE incidence vector and applies it
identically in every grid cell, so sign constancy is 1.0000 by construction,
for every possible choice of vector. The control therefore returns WEAKENED and
can never return SURVIVES. This is a property of the rule, not of the data or of
an implementation choice.

To rule out the alternative explanation, that the failure came from a vector I
chose, both readings of the underdetermined construction were run:

- tau = +0.067 against every exposure variant in the grid, the reading that
  reproduces the register's own stated outcome "max tau = 0.067": rank vector
  (CZ 1, DE 5, ES 4, FR 6, GB 2, NL 3), max tau 0.0667 at p 0.5000, sign
  constancy 1.0000, verdict WEAKENED.
- tau = +0.067 against the primary exposure column only: rank vector
  (CZ 1, DE 2, ES 3, FR 6, GB 5, NL 4), max tau 0.8667 at p 0.008333, verdict
  OVERTURNED.

Neither returns SURVIVES. A3 is deleted from the register under Part 4 rule 1
and K3 is reported as UNTESTABLE by this attack. Its result was not computed on
the real data and is not reported. Note what this does not say: it does not say
a gradient exists. It says the registered instrument cannot tell the two worlds
apart, which is the same defect class as U1 one level down, now caught by the
gate rather than by a later verifier.

## Results, admissible attacks only

### A1 -> K1 CENSUS. OVERTURNED.

Condition: OVERTURNED if pooled_recall < 0.70 or press_share > 0.25.

- pooled_recall **0.6000** (9 of 15 externally named suppliers matched)
- press_share **0.0000** (0 of 58 crisis-window rows graded `press`)
- named_share_DE 0.3421 (13 named rows against the BNetzA bound of 38)

| j | matched / external | recall | unmatched external names, normalised |
|---|---|---|---|
| NL | 3 / 6 | 0.5000 | anode, bv fenor, energyxs |
| CZ | 3 / 5 | 0.6000 | aplus, bohemia energy company |
| BE-VL | 2 / 3 | 0.6667 | energiemaatschappij |
| FR | 1 / 1 | 1.0000 | none |

The failure is driven by recall, not by press dependence: the registry is
gazette-grade throughout the window, and it still misses six of the fifteen
suppliers the European Commission names. Two of the six misses are normalisation
artefacts of the EC's own text rather than absences from the registry: the EC
writes "B.V Fenor Energie" with the legal form leading, against the registry's
"FENOR B.V.", and "Bohemia Energy Company" against "BOHEMIA ENERGY entity
s.r.o". The registered normaliser strips legal forms only when they are the
final token, so neither matches. Even crediting both by hand, pooled recall is
11/15 = 0.7333, which is inside the registered WEAKENED band, not SURVIVES. The
remaining four (Anode Energie, EnergyXS, A-Plus Energie, Energiemaatschappij)
are genuinely absent from the registry.

### A2 -> K2 DENOMINATOR DOMINANCE. WEAKENED.

Condition: OVERTURNED if s_P < 0.50 or margin < 0.40; WEAKENED if s_P in
[0.50, 0.65) or margin in [0.40, 0.60).

F = (CZ 14, DE 7, ES 3, FR 1, GB 27, NL 9); N active = (102, 1411, 397, 25, 49, 19).

- var(L) 1.138154, var(P) 2.347091, cov(L, P) 0.031078, var(R) 3.423088
- identity var(R) = var(L) + var(P) - 2 cov(L, P) holds to better than 1e-12
- s_P **0.6766**, s_L 0.3234, sum 1.000000000000
- tau_RP -0.6000, tau_RE -0.0667, margin **0.5333**

s_P clears its threshold; margin does not. The supplier-population denominator
carries roughly two thirds of the variance in log incidence and orders the six
regimes six times more strongly than rigidity exposure does, but the registered
margin band puts that gap in the WEAKENED range. K2 stands as stated but at
reduced strength: it is a real arithmetic fact about these six registries and
not a tautology of ratios, and the honest wording is "the denominator dominates
the exposure ordering", not "the denominator explains the dispersion".

### A4 -> K4 EXPOSURE IS A RELABELLING OF THE LAG CODE. SURVIVES.

Condition: OVERTURNED if tau_EL < 0.60; WEAKENED if tau_EL in [0.60, 0.85);
DROPPED if n_withinpairs = 0.

- tau_EL **0.8563** (exposure `momentum_gap_lag` against `reset_lag_months`)
- distinct lag values 3, group sizes {0: 1, 6: 2, 12: 3}
- true attainable p-floor prod(n_k!)/720 = 12/720 = **0.016667**, twelve times
  coarser than the 0.00139 the v1 record reports
- tau_within 0.5000 over n_withinpairs = 4
- `regime_coding.csv` and `exposure_g1.csv` carry identical reset lags

0.8563 is the maximum tau-b attainable against a three-group tied variable, so
the exposure ordering is as close to a relabelling of the hand-coded lag as the
statistic permits. Four within-group pairs carry ordering information beyond the
lag code, at 3 concordant to 1 discordant, so the price data are not literally
redundant, but the effective inferential n is 3 groups, not 6, and every
exposure result in this design is in substance a result about
`regime_coding.csv`. The claim-true control returns tau_EL 0.8563 rather than the
1.00 the register predicted, because tau-b cannot reach 1 against a tied
variable; the verdict is unaffected.

### A5 -> K5 ES ORDINAL FACT. OVERTURNED, K5 WITHDRAWN.

Condition: OVERTURNED if ES is not strictly lowest absolutely, OR q < 0.50, OR
ES fails to be lowest in any cell of the parsing grid. All three legs fail.

- (a) absolute crisis-window narrow counts CZ 14, DE 7, ES 3, FR 1, GB 27, NL 9.
  FR is strictly lower than ES. **ES is not lowest.**
- (b) over all 720 assignments of the six active-supplier counts to the six
  regimes, ES is strictly lowest in 168, q = **0.2333**.
- (c) ES is lowest in 3 of 8 parsing cells only, and in none of the cells where
  its count is non-zero. DE's incidence is 7/1411 = 0.004961 against ES's
  3/397 = 0.007557, so ES is not the lowest even on the headline cut; under the
  CNMC calendar-2021 cessation count ES rises to 22/397 = 0.055416.

The ADVERSARY registered the expectation that leg (a) would fail. It did, on
every date basis: under the as-recorded basis DE falls to zero dated events and
q collapses to 0.0333. K5 is withdrawn. The honest replacement fact, which is
not a claim this register tested, is that the highest-exposure regime carries the
fewest absolute crisis-window failures (FR, 1) and the lowest-exposure regime
carries three.

### A6 -> K6 DATE-SEMANTICS HETEROGENEITY. SURVIVES.

Condition: OVERTURNED if n_sensitive < 3 or min_tau_rank = 1.00; WEAKENED if
n_sensitive is 3 or 4 and min_tau_rank >= 0.87.

Counts by treatment:

| treatment | CZ | DE | ES | FR | GB | NL |
|---|---:|---:|---:|---:|---:|---:|
| (i) as recorded | 14 | 7 | 3 | 1 | 27 | 9 |
| (ii) administrative-lag corrected | 14 | 7 | 3 | 1 | 27 | 9 |
| (iii) widened 2021-06-01 to 2022-12-31 | 21 | 7 | 4 | 1 | 29 | 10 |
| (iv) narrowed 2021-10-01 to 2022-03-31 | 10 | 7 | 3 | 1 | 18 | 8 |

- S_j: CZ 0.7857, GB 0.4074, ES 0.3333, NL 0.2222, DE 0.0000, FR 0.0000
- n_sensitive **3** (the registered floor exactly)
- tau against the as-recorded rank vector: (ii) 1.0000, (iii) 1.0000,
  (iv) 0.8667. min_tau_rank **0.8667** (the WEAKENED threshold is 0.87)

SURVIVES, but by 0.0033 on one leg and by zero margin on the other, and both
legs deserve to be reported with those margins in the manuscript. Two further
weaknesses are on the record. Treatment (ii) is inert: no supplier in the
registry carries both an administrative and a non-administrative date, so every
jurisdiction is recorded `unshifted` and (ii) reproduces (i) exactly. And the
rank-order change rests on a single treatment, the narrowed window, which
reorders CZ against NL. K6 is real but it is a window-width finding more than a
semantics finding, and the manuscript must say so.

## Deviations from the register, with reasons

1. **A1 source file.** The register names
   `data/raw/sources/ec_E-000053-2022_asw.html`; that file is zero bytes on
   disk. Used the wayback copy `ec_E-000053-2022_asw_wb.html` of the same
   document, listed with its hash in `data/raw/MANIFEST.md`. Names parsed
   programmatically, six NL, five CZ, three BE, one FR, matching the numerals
   in the EC text.
2. **A1 normalisation.** The register says "remove trailing legal forms ... only
   when they are the final token" without saying whether the removal repeats.
   Implemented as repeated, because a single pass leaves "welkom energie"
   against "welkom" on the two sides of the same name. Applied identically to
   both sides. Declared because it raises recall relative to a single pass.
3. **narrow / broad mapping.** The register requires an explicit printed rule
   rather than the v1 per-country hand mapping. Rule adopted and printed in
   `results/v2_results.json` under `printed_rules`: BROAD is every distinct
   event_type; NARROW excludes only the types under which the authorisation and
   the supply relationship continue, being `insolvency` and
   `special_administration`. Membership for all eleven types is printed.
4. **Date basis for A2, A4, A5, A6.** The register fixes the crisis window but
   not the treatment of DE's thirteen undated rows, whose `date_semantics`
   states the crisis window explicitly. Under the as-recorded basis DE's count
   is zero, ln(F) in A2 is undefined and S_DE in A6 is 0/0. Primary basis is
   therefore `undated_in`. A2 and A5 print both bases; A5's verdict is
   OVERTURNED on both.
5. **A3 claim-true control.** The register fixes the target statistic (+0.067)
   and the outcome ("max tau = 0.067") but not the vector, and the grid varies
   the exposure column. Both readings were implemented and reported. Neither
   returns SURVIVES, and the reason is the sign-constancy disjunct, which no
   fixed vector can escape.
6. **A5 claim-true control.** The register's stated outcome is "lowest in every
   parsing cell", which cannot hold if the CNMC alternative numerator keeps its
   observed value of 22 while ES's registry count is set to zero. The CNMC
   scalar is therefore substituted to zero alongside the registry, as an input
   the control replaces. Declared because it makes leg (c) inert inside that
   control.
7. **A2 claim-false control.** With N = 100 for all six, P is constant, so
   tau_RP and margin are undefined (nan) and the OVERTURNED verdict rests on
   s_P = 0.0000, which is the mechanism the register states.
8. **A3 denominator axis.** The register expected three denominator
   definitions. `custbase` is present for DE, CZ and ES only, so the runtime
   rule "definitions carrying a non-null value for all six regimes" admits two.
   This is the derived-not-listed rule working, and it is why the register's U3
   diagnosis of a truncated factorial does not have a third level to restore.

## Withdrawal sweep, register Part 4 rule 4

`code/v2/withdrawal_sweep.py`, output `results/v2_withdrawal_sweep.json`. 110
surviving instances of withdrawn or overturned material across the workspace,
all of them in v1 artefacts that this round has not yet rewritten. Headline
counts: K5's phrasing survives 16 times (RESULTS.md 95, 99, 108;
MANUSCRIPT.md 12, 322, 324), K3's decisive-null framing 22 times including the
0.00139 p-floor at RESULTS.md 84, MANUSCRIPT.md 235 and results/g2_headline.json
143, the D4 least-favourable cut (-0.200, p 0.765) 23 times including
MANUSCRIPT.md 12, the imported UK-2 hazard ratios 7 times, the D5 socialisation
comparison 16 times, the novelty superlative 9 times and byte-identical
reproducibility 5 times. None of these has yet been removed; the list is the
work order for the rebuild.

## What the paper is after this round

One claim survives clean (K4), one survives on thin margins (K6), one is
weakened (K2), two are overturned (K1, K5) and one is untestable by its
registered attack (K3). K4 and K2 are both statements about the design's
limits rather than about Europe's energy market, and K1's census, the paper's
only positive contribution, does not reach the registered coverage bar. On the
evidence of this round UK-33 is not an Energy Economics paper and is not a
mechanism test. What is left is a harmonised registry with a measured and
disclosed recall of 0.60 against the only external tally available, plus two
arithmetic warnings to anyone comparing supplier-failure rates across European
jurisdictions: the denominator does the ordering, and the exposure variable is
a relabelling of a three-level hand code. That is a Utilities Policy
measurement note, and the ADJUDICATOR should be told plainly that the
alternative to writing it that way is not writing it.
