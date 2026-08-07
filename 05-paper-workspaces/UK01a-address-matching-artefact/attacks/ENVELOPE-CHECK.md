# UK-1a, envelope check: the band F and band A odds ratios over the derived candidate space

Written 2026-08-07. Tool: `_shared-tools/candidate_space.py` v1.0.
**This pass measures. It edits nothing in `manuscript/`.**

## 0. What was measured, and with what

**Statistic.** The band F and band A odds ratios versus band C on the filtered join, the
paper's headline gradient. Section 7.4 and Table 9 publish band F **2.034** (premises-clustered
95% CI 1.380 to 2.999, p = 3.4e-4) and band A **0.466** (0.271 to 0.799, p = 5.5e-3); the
Introduction and Section 2 carry the same numbers rounded to 2.03 and 0.47.

**Estimator.** Every cell is fitted through the paper's own code: `code/v2/_v2design.py`
(`build_design`, `fit`), which rebuilds `code/03_analysis.py::fit_logit`'s design and IRLS fit
and is asserted by the paper's own `verify_matches_paper` to reproduce it to five decimals.
Nothing was re-implemented. The base cell returns band F 2.03384 (1.3795 to 2.9985,
p = 3.378e-4), band A 0.46558 (0.2714 to 0.7988, p = 5.51e-3), n = 150,018, 1,332 events,
101,482 premises clusters — the published row to every published digit. Three further arms
reproduce exactly: M1v1 lodgement-year FE 1.9267, M1r postcode-and-number refilter 1.9060
(n = 140,343; 1,126 events), M1v2 2019-onward 2.7190 (n = 106,436; 922 events), M4b
trading-only 2.0307, M1x minus IP-signature addresses 2.1306 (n = 149,774; 1,141 events).

**Levels were never supplied.** They were read off the pipeline by the module's AST extractors.
`add_dimension()` refuses a hand-written list; the audit refuses a space that leaves a varying
construct unclaimed and undismissed.

## 1. The space the code defines

Sources parsed (all audited, sha256 recorded by the module):

| file | sha256 (16) | lines |
|---|---|---:|
| `code/03_analysis.py` | 212d6c38e3e7ee54 | 755 |
| `code/v2/_v2common.py` | 31dc7c51d6602855 | 74 |
| `code/v2/_v2design.py` | 485a65ec9ff6024e | 124 |
| `code/v2/a5_vintage.py` | 86fa79f95a2c82f3 | 206 |
| `code/v2/a6_clustering_ladder.py` | bca109007bbdb55b | 311 |

| dimension | levels | extractor and site |
|---|---|---|
| `D_threshold` | 1, 2, 3, 4, 5 | `data_derived` over the realised values of `n_companies_at_address` inside the region `_v2common.primary()` registers; `a9_threshold_sweep.py` builds its own grid from the same column at runtime (**runtime-derived, L3**) |
| `D_outcome` | `open_insolvency`, `open_insolvency_strict` | `for_loop_levels(target="y")` on `03_analysis.py:456` and `:503`, selected to the two register-status columns; the `gz_*` arms of the same loop are the 2022-2024 Gazette estimand published as M2/M3 |
| `D_sic_missing` | True, False | `arg_default(fit_logit, sic_missing_category)` + `keyword_literals` at `:674`, `:678` |
| `D_intensity` | False, True | `arg_default(fit_logit, use_intensity)` + `keyword_literals` at `:638`, `:642` |
| `D_interact` | False, True | `arg_default(fit_logit, interact)` + `keyword_literals` at `:642` |
| `D_vintage_fe` | none, `lodgement_year`, `transaction_type` | `off_level` on `a5.variant(fe=None)` + `keyword_literals(fe=)` at `a5:113`, `:117` |
| `D_conc_key` | `reg_addr_key`, `pc_primary_number` | `function_level` on `_v2common.primary()` and `a6.refilter()` |

**480 product, 120 inadmissible, 360 admissible, 360 evaluated, 0 skipped.**
The single exclusion rule is `interaction_without_the_intensity_column` (kind `undefined`):
`build_design` forms the interaction columns by multiplying band by `log_intensity` but drops
rows missing `log_intensity` only when `use_intensity` is set, so with the intensity switch off
those columns carry missing values and no design exists.

The audit surfaced **27** further varying constructs. All 27 were dismissed with written
reasons, printed in the module's own report: the two insolvency status sets (the membership of
the two `D_outcome` columns), `CONC_BINS`/`CONC_LABELS` (descriptive strata), the Gazette year
loop, the band read-out loops (`for b in ("A","F","G")` — the statistic, not a specification),
`LADDER` (see §5), and a3/a6's simulation-control switches, seeds and replication counts.

**A degeneracy worth recording.** 360 admissible cells produce **240 distinct fits**: whenever
`D_intensity` is on, `log_intensity` is missing on exactly the rows where `sic_section` is
missing, so the missing-SIC switch drops the same rows either way and the two cells coincide.
This is a property of the data, not an error, and it does not move any extreme.

## 2. The result

### Whole certified space (360 cells)

| | value | winning cell |
|---|---|---|
| band F **minimum** | **1.273** (0.644 to 2.519, p = 0.49); n = 62,331, 500 events | N=1, `open_insolvency`, SIC-missing category, no intensity, no interaction, **lodgement-year FE**, **postcode+primary-number key** |
| band F maximum | 2.133 (1.420 to 3.206, p = 2.7e-4); n = 145,567, 1,108 events | N=5, `open_insolvency`, sector intensity (no section FE), no vintage FE, `reg_addr_key` |
| band A minimum | 0.165 (0.044 to 0.613, p = 7.1e-3); n = 69,659, 459 events | N=1, `open_insolvency_strict`, band-by-intensity interaction, transaction-type FE, `reg_addr_key` |
| band A **maximum** | **0.726** (0.379 to 1.389, **p = 0.33**); n = 128,895, 887 events | N=4, `open_insolvency`, sector intensity (no section FE), **transaction-type FE**, **postcode+primary-number key** |

- band F is **above 1 at every one of the 360 cells**; band A is **below 1 at every one**.
- band F's premises-clustered interval covers 1.0 in **153 of 360** cells.
- band A's interval covers 1.0 in **125 of 360** cells.
- band F's point estimate falls **below the published interval floor of 1.380 in 5 of 360** cells.
- band F falls below 1.906, the lowest value the manuscript's own robustness table publishes
  (Table 13, M1r), in **259 of 360** cells.

### Holding the defended cut N = 5 fixed (72 cells)

| | value | winning cell |
|---|---|---|
| band F minimum | 1.811 (1.148 to 2.858, p = 0.011) | N=5, `open_insolvency_strict`, lodgement-year FE, postcode+primary-number key |
| band F maximum | 2.133 (1.420 to 3.206, p = 2.7e-4) | N=5, `open_insolvency`, sector intensity, no vintage FE, `reg_addr_key` |
| band A minimum | 0.358 (0.193 to 0.665, p = 1.2e-3) | N=5, `open_insolvency_strict`, no intensity, no vintage FE, `reg_addr_key` |
| band A **maximum** | **0.714** (0.379 to 1.347, **p = 0.30**) | N=5, `open_insolvency`, sector intensity, transaction-type FE, postcode+primary-number key |

At N = 5, **no** band F interval covers 1.0 (0 of 72) and no band F point falls below 1.380.
But band A's interval covers 1.0 in **28 of 72** cells. Tightening further to the paper's own
current SIC rule *and* its own `reg_addr_key` concentration key (18 cells), band A still
reaches **0.677 (0.378 to 1.215, p = 0.19)**, with 4 of 18 intervals covering 1.0.

### What a one-at-a-time star would have published

The star through the published cell touches **11 of 360 evaluated cells (3.06%)**.

| | star | true | verdict |
|---|---|---|---|
| band F | [1.566, 2.133] | [1.273, 2.133] | true minimum **outside** the star, lower by **0.293** |
| band A | [0.358, 0.574] | [0.165, 0.726] | true maximum **outside** the star, higher by **0.152**; true minimum outside, lower by 0.194 |

The star's own floor for band F, 1.566, is itself the N = 2 row already printed in Table 12, so
the manuscript's published robustness *is* the star, and the star misses the corner.

### Marginal contribution of each dimension to band F (whole space)

| dimension | level | min | median | max |
|---|---|---:|---:|---:|
| N | 1 / 2 / 3 / 4 / 5 | 1.273 / 1.327 / 1.435 / 1.657 / 1.811 | 1.604 / 1.639 / 1.629 / 1.901 / 1.986 | 2.046 / 1.787 / 1.840 / 2.028 / 2.133 |
| outcome | open / strict | 1.273 / 1.316 | 1.757 / 1.721 | 2.133 / 2.102 |
| SIC-missing | True / False | 1.273 / 1.403 | 1.721 / 1.752 | 2.133 / 2.133 |
| intensity | off / on | 1.273 / 1.403 | 1.657 / 1.772 | 2.042 / 2.133 |
| interaction | off / on | 1.273 / 1.403 | 1.751 / 1.721 | 2.133 / 2.066 |
| vintage FE | none / lodgement-year / transaction-type | 1.406 / 1.273 / 1.401 | 1.787 / 1.643 / 1.737 | 2.133 / 2.038 / 2.112 |
| concentration key | `reg_addr_key` / `pc_primary_number` | 1.372 / 1.273 | 1.740 / 1.721 | 2.133 / 2.036 |

The unfavourable corner is built from three arms the paper publishes **separately and never
together**: the low end of its own threshold path (N = 1, Table 12), lodgement-year fixed
effects (Table 13, M1v1) and the postcode-and-primary-number refilter (Table 13, M1r).

## 3. Comparison against the published bound, in both directions

**Band F: the true extreme lies outside the published range, in the unfavourable direction.**
The manuscript publishes 2.034 with a premises-clustered 95% interval of 1.380 to 2.999. The
true minimum over the derived space is **1.273**, below the published interval's own lower
limit, at a cell whose interval (0.644 to 2.519, p = 0.49) does not exclude 1.0. Against the
manuscript's own published robustness range for band F — 1.906 (M1r) to 2.719 (M1v2) in
Table 13, and 1.566 to 2.034 across N ≤ 5 in Table 12 — the true minimum is lower than every
one of them.

**Band F's headline is nonetheless not overturned at its own cut.** Held at N = 5, the cut the
abstract names, the minimum is 1.811 and every one of the 72 intervals excludes 1.0. The
excursion to 1.273 requires moving the threshold as well, which the paper does publish as its
own robustness dimension but does not claim as the headline sample.

**Band A: the point estimate stays inside the published interval; its significance does not
survive.** The true maximum, 0.726, sits inside the published 0.271-to-0.799 interval, so on
point estimates alone band A's published bound holds. What fails is the inference: at that cell
the premises-clustered interval is 0.379 to 1.389, p = 0.33, and 125 of 360 admissible cells
have band A intervals covering 1.0 — including 28 of the 72 cells at the defended cut N = 5,
and 4 of the 18 that additionally hold the paper's own SIC rule and concentration key.

**The specific bound-shaped sentence that is falsified.** `manuscript/response-to-reviewers.md`
line 65 answers Referee 2's Major 2 with: "No interval covers 1.0 and no point estimate falls
below the reported lower bound of 1.380, so the gradient is not a vintage artefact." Over the derived
space, 153 of 360 band F intervals cover 1.0 and 5 of 360 band F point estimates fall below
1.380 — and all five carry lodgement-year fixed effects, the very control that sentence is
about. The sentence is true of the three vintage variants taken one at a time and false of the
space in which they sit.

**What survives, stated as plainly.** The *direction* of the endpoint gradient is robust in a
way the star could not have established: band F exceeds 1 and band A falls below 1 at **every
one of the 360 admissible specifications**, without exception. That is a stronger statement
than the manuscript currently makes, and it is now measured rather than asserted.

## 4. Verdict

**WEAKENED.** The gradient's direction survives the whole product space; the published
magnitude and the published precision do not. The headline 2.034 sits at the 94th percentile of
the 360 admissible values (20 cells exceed it, 339 fall below), and the least-favourable
admissible cut is 1.273, outside the paper's own published interval.

## 4b. The edit the manuscript needs (for a later pass; not applied here)

Section 7.4, after the sentence that reports Table 9, should carry:

> Over the 360 admissible specifications this pipeline's own code defines — the concentration
> cut at each realised value at or below five, either open-insolvency definition, either
> missing-SIC rule, the sector-intensity and band-by-intensity variants, all three
> certificate-vintage settings and both concentration keys — the band F odds ratio ranges from
> 1.273 (premises-clustered 95% CI 0.644 to 2.519, p = 0.49), at N = 1 with lodgement-year
> fixed effects and the postcode-and-primary-number concentration key, to 2.133 at N = 5 with
> sector energy intensity, and the band A odds ratio from 0.165 to 0.726 (0.379 to 1.389,
> p = 0.33), at N = 4 with sector energy intensity, transaction-type fixed effects and the
> postcode-and-primary-number key; band F exceeds one and band A falls below one at every one
> of those 360 cells, so the direction of the endpoint gradient is robust to the whole space and
> not merely to the one-at-a-time variants of Tables 10, 12 and 13, but the headline 2.034 sits
> near the top of that range and, at the least-favourable admissible cut, neither endpoint is
> distinguishable from no gradient at all.

Two companion edits follow from the same measurement. Table 13 should report the least
favourable cell beside each row rather than the row alone. And
`manuscript/response-to-reviewers.md` line 65 — "No interval covers 1.0 and no point estimate
falls below the reported lower bound of 1.380" — must be narrowed to the three vintage variants
taken one at a time, since 153 of 360 band F intervals cover 1.0 across the space and five band
F point estimates fall below 1.380, all five of them carrying lodgement-year fixed effects.

## 5. What this count cannot see (the module's L1-L6, made specific)

The 360 cells are a **lower bound** on the true space.

- **L3.** `D_threshold` is runtime-derived. `a9_threshold_sweep.py` enumerates 51 thresholds; the
  `10**9` sentinel in `03_analysis.py:695` makes that list statically unresolvable (`ast.Pow` is
  refused by the resolver), so the cut levels were read from the realised data instead.
- **L1/L4, three published arms the extractors cannot reach.** `a5`'s 2019-onward restriction is
  a `>=` against an inline literal; M4b's dormant exclusion and M1x's IP-signature exclusion are
  on/off sample switches with no enumerable level set. Probed directly at the certified extreme
  cells (`probe_outside.json`), they push the space **further out, not back**: applied to the
  certified band A maximum, the 2019-onward restriction raises band A to **0.763**, beyond the
  certified 0.726. Applied to the certified band F minimum they move it up (1.273 to 1.634), so
  the band F floor is unchanged by them.
- **The cluster ladder was dismissed, not omitted.** `a6`'s nine coarsenings change the
  covariance only; Table 10 shows the point estimate is 2.034 at all nine. It is an interval
  axis, and at the published cell it widens the interval to 1.368-3.024 (local authority),
  already below the abstract's quoted 1.380.
- **Match tier.** The whole analysis sample is T1 exact matching; `02_match.py`'s T2 tier was not
  added as a source, and Section 5 rejects it on the floor test. It remains an unenumerated
  dimension of the join itself.
- **A caution on the interaction cells.** Under `D_interact`, the band F coefficient is the
  effect at `log_intensity = 0`, an extrapolation outside the observed intensity range. The
  manuscript reports it as a band F odds ratio (Table 13, M6 = 2.066), so it is retained here;
  but the certified extremes do **not** come from interaction cells, and one interaction corner
  crossed with the 2019-onward restriction returns band F 0.110, which should not be read as a
  band F odds ratio at all.

## 6. Reproduction

Working files, session scratchpad
`/private/tmp/claude-501/.../scratchpad/uk1a-env/`:
`space.py` (the space), `evaluator.py` (the statistic, via the paper's own estimator),
`run_envelope.py`, `precompute.py` (the `pc_primary_number` counts, built on the full
5,633,517-row keyed register exactly as `a6.refilter()` does), `probe_outside.py`,
`cells.jsonl` (360 rows), `extremes.json`, `space_summary.txt`, `envelope.log`.
Total run 2,155 s, single process, peak RSS 2.6 GB. Nothing written to `results/`.
