# UK-38 RESULTS - did the ESRB's residential real estate warnings warn? (G2)

All numbers below are computed by the pipeline in `code/` on real downloaded data:
the ESRB acts register and risk dashboard vintages, the EBA transparency panel (on
disk from the UK-19 gate, referenced in place), Eurostat EU-SILC arrears and house
price indices, ECB MIR mortgage rates, BIS policy rates, household credit and DSRs,
and the ESRB national macroprudential measures database. Nothing is estimated,
assumed or carried over from Stage 0.

Scripts, all SEED=0 and deterministic, run in order: `00_stage0.py` (the gate),
`01_g1_data.py` (G1 conditioner and RQ3 downloads, idempotent), `02_panel.py`
(country panel assembly), `03_headline.py` (the named statistic), `04_attack.py`
(the two pre-specified attacks), `05_support.py` (supporting findings). Shared
estimation helpers in `code/g2_common.py`. Machine-readable outputs:
`results/g1_data.json`, `results/panel.json`, `results/headline.json`,
`results/attack.json`, `results/support.json`; the full printed run in
`results/g2_run.log`. The pipeline was re-run end to end after completion and every
results JSON reproduced byte-identically; every raw-file sha256 matches
`data/raw/MANIFEST.md`. The only stochastic elements are the seeded permutation
draws (100,000 per test, Freedman-Lane).

Analysis panel: 31 countries (18 warned by any pre-shock ESRB residential real
estate act, 13 unwarned EEA controls). Primary outcome sample: 24 countries with an
EBA IRB retail-secured-by-real-estate defaulted-share cell at both 2021Q4 and
2025Q2 (15 warned, 9 controls). Second outcome system: EU-SILC mortgage or rent
arrears, 28 countries. IS and LI carry no open comparable outcome series and are
documented exclusions (memo in `results/g1_data.json`).

---

## The statistic named before the attack

The abstract-carrying statistic, fixed at Stage 0 before any conditioning was run:
the warned-minus-control difference in the change of the EBA IRB residential real
estate defaulted-loan share between 2021Q4 and 2025Q2, conditional on pre-warning
boom intensity (the selection rule the ESRB itself applied) and on the starting
defaulted-share level. The two attacks were pre-specified with it: (1) selection on
boom, conditioning on the scoreboard-family indicators the ESRB used; (2) mean
reversion from starting levels, the control group being dominated by GFC-legacy
high-NPL countries still running down defaulted stock.

## Finding 1 (headline) - the attack overturns the contrast

The unconditional first cut is real and it is the strongest number the design ever
produces: warned countries' defaulted shares moved by a median +0.02 pp against
-0.49 pp for controls, a mean difference of +1.00 pp (se 0.43), Mann-Whitney exact
p 0.0054, Hodges-Lehmann shift +0.64 pp with 95 per cent interval [+0.19, +1.80],
label-permutation p 0.022 (n 15 warned, 9 controls).

The pre-specified attack was then run. Freedman-Lane permutation inference on the
warned coefficient, 100,000 draws, on levels and on ranks:

| spec | controls | n | beta warned (pp) | se | perm p | rank perm p |
|---|---|---:|---:|---:|---:|---:|
| S0 unconditional | none | 24 | +1.004 | 0.431 | 0.022 | 0.005 |
| S1 attack 1: boom | HPI growth 2015-21, household debt/GDP change 2015-21 | 24 | +0.499 | 0.456 | 0.290 | 0.074 |
| S2 attack 2: starting level | defaulted share 2021Q4 | 24 | +0.115 | 0.207 | 0.590 | 0.008 |
| S2b attack 2 variant | pre-window trend 2020Q1-2021Q4 | 24 | +0.569 | 0.416 | 0.191 | 0.039 |
| S3 both attacks | boom + starting level | 24 | -0.020 | 0.208 | 0.924 | 0.062 |
| S4 + experienced shock | S3 + HPI path 2021-24 + policy-rate rise | 23 | -0.236 | 0.324 | 0.479 | 0.297 |

Dropping the two thin cells (BG: 2 banks, EUR 7m; HU: 3 banks, EUR 2.2bn) moves S3
to +0.117 (perm p 0.613, rank p 0.034) and S4 to +0.146 (p 0.619, rank p 0.105).
The euro-area subsample with the experienced outstanding-mortgage-rate conditioner
in place of the policy rate gives +0.278 (p 0.536, rank p 0.537, n 15).

Attack outcome: OVERTURNED. Conditioning on the two confounds named in advance
removes the entire level-scale contrast: the point estimate falls from +1.00 pp to
-0.02 pp (se 0.21, permutation p 0.92), and no conditioned specification on the
level scale comes near significance in either direction. The jackknife on S3 puts
every leave-one-country-out estimate inside [-0.12, +0.12] pp (extremes: drop LT,
drop HU).

The null is informative. The conditioned design's MDE at 80 per cent power is
0.58 pp (drop-thin 0.63 pp), against a realised cross-country outcome spread of sd
1.12 pp: the data can exclude a warned-country excess deterioration of half the
realised dispersion, and the estimate is zero. Per the pre-registration in the SPEC,
the contrast dying under conditioning IS the finding: the warnings identified
leverage booms, but added no measurable incremental information about realised
distress beyond what the scoreboard indicators and starting levels already carried.

The standing least-favourable-cut rule, applied in both directions. For the
original positive claim the least favourable conditioned cut is S3 on levels
(-0.02 pp, p 0.92): overturned. For the null claim the least favourable cut is the
rank scale, where a residual ordering signal appears at p 0.008 under level-only
conditioning, weakens to p 0.034-0.062 in the S3 cuts, and disappears (p 0.10-0.54)
in the full specifications and the euro subsample. This rank-scale residual is
unstable across cuts, has no level-scale counterpart, and fails to replicate in the
second measurement system (Finding 5); the abstract must scope the null to the
magnitude scale and flag the ordering residual rather than suppress it.

## Finding 2 - what the warned set was actually selected on

The selection gradient, warned versus control medians with Mann-Whitney p:

| indicator (as-of family) | warned | control | p |
|---|---:|---:|---:|
| HPI growth 2015-21, pct | +49.3 | +46.9 | 0.521 |
| household debt/GDP change 2015-21, pp | +1.6 | -3.9 | 0.009 |
| household debt/GDP level 2021, pct | 64.3 | 38.0 | 0.030 |
| defaulted share 2021Q4, pct | 0.88 | 2.81 | 0.049 |
| pre-window trend 2020Q1-2021Q4, pp | -0.19 | -0.64 | 0.002 |
| HPI path 2021-24, pct | +11.1 | +25.2 | 0.039 |
| policy-rate rise 2021m12 to peak, pp | +4.5 | +4.5 | 0.377 |
| outstanding mortgage rate change 2021m12-2023m12, pp | +0.51 | +2.47 | 0.045 |

The warnings were a household-leverage ranking, not a house-price-growth ranking:
the warned set is indistinguishable on the 2015-21 price boom but strongly selected
on rising and high debt-to-GDP, on clean starting books, and on a milder subsequent
price path and milder experienced mortgage-rate shock. The raw contrast in Finding
1 is therefore a composition statement, exactly as the pre-specified attack
anticipated, and the warned group's milder experienced shock means the
unconditional contrast if anything understates the selection problem rather than
the warnings' foresight.

## Finding 3 (RQ2) - the leverage indicator carried the predictive content

Spearman correlations with realised deterioration, permutation p:

| indicator | EBA outcome rho (n) | p | SILC outcome rho (n) | p |
|---|---:|---:|---:|---:|
| household debt/GDP change 2015-21 | +0.53 (24) | 0.008 | +0.29 (28) | 0.139 |
| household debt/GDP level 2021 | +0.34 (24) | 0.101 | +0.30 (28) | 0.118 |
| HPI growth 2015-21 | +0.14 (24) | 0.525 | +0.04 (27) | 0.838 |
| defaulted share 2021Q4 | -0.85 (24) | 0.000 | -0.36 (24) | 0.085 |
| pre-window trend 2020Q1-2021Q4 | +0.41 (24) | 0.045 | +0.56 (24) | 0.005 |
| HPI path 2021-24 | -0.37 (24) | 0.072 | -0.41 (27) | 0.036 |
| policy-rate rise | -0.45 (23) | 0.032 | -0.41 (27) | 0.034 |
| BIS household DSR 2021Q4 | +0.39 (12) | 0.215 | +0.73 (11) | 0.013 |

Of the scoreboard families the ESRB used, the one that predicted realised
deterioration is household credit growth (rho +0.53 on the banking outcome, and it
survives its own mean-reversion attack: conditioned on the starting level, rank
permutation p 0.021). House-price boom intensity carried nothing (rho +0.14). The
dominant correlate is the starting defaulted share itself (rho -0.85), which is
partly mechanical reversion and is the reason attack 2 bites. The negative
policy-rate and price-path correlations are composition effects (the high-rate,
big-correction countries were the GFC-legacy improvers), which is why they enter as
conditioners and not as findings. The DSR column runs on 11-12 countries and is
recorded, not leaned on.

## Finding 4 - the warning-intensity rank design dies under the same conditioning

Number of acts received (0 to 3) against the deterioration rank: rho +0.544
(exact-style permutation p 0.007, n 24) on the EBA outcome, +0.409 (p 0.032, n 28)
on SILC. Conditioned on the same three confounders as S3 (rank-scale Freedman-Lane),
the intensity design gives p 0.085. The intensity gradient is the same selection
gradient in another functional form, and it does not survive the same attack.

## Finding 5 - the second measurement system never shows the contrast

The SILC substitution (pre-specified attack ii in the SPEC) fails in the strong
sense: the arrears outcome does not reproduce even the unconditional contrast at
conventional significance (warned median +0.0 pp vs control -0.5 pp, Mann-Whitney
p 0.13; Hodges-Lehmann +0.30 pp [-0.10, +1.00]), and no conditioned specification
moves it (perm p 0.14 to 0.60 across S1-S4, both scales). The two-systems-agree
robustness claim is therefore available only for the null: both systems agree the
conditioned contrast is indistinguishable from zero, with a SILC-side conditioned
MDE of 0.83 pp.

## Finding 6 - the binary designs are furniture, as the gate said

Deterioration shares with Wilson 95 per cent intervals: any-rise, warned 8/15
(0.53, [0.30, 0.75]) vs controls 1/9 (0.11, [0.02, 0.43]), Fisher p 0.080; at a
25 bp threshold, 3/15 (0.20, [0.07, 0.45]) vs 0/9 (0.00, [0.00, 0.30]), Fisher
p 0.266. The MDEs on the deterioration-share difference are +0.46 and +0.34, so a
binary null is uninformative and no claim in this paper rests on these tables.

## Finding 7 (RQ3) - the self-defeating-prophecy bound

From the ESRB's own national measures database (BoBM sheet, 200 borrower-based
measures, 28 countries): 11 of 18 warned countries had a post-warning
borrower-based measure in force by end-2022 (share 0.61, Wilson [0.39, 0.80]);
acted AT BE CZ FI FR GB IS LU NO SE SK, not acted BG DE DK HR HU LI NL. Among
warned countries the acted group shows no lower realised deterioration than the
non-acted group (EBA medians +0.06 vs -0.04 pp; SILC +0.30 vs -0.20 pp). The
descriptive record therefore does not support a large warnings-worked account of
the conditioned null, but adoption is endogenous (riskier countries act), so this
is a bound on the story, never an identified effect. GB's borrower-based toolkit
(2014 FPC limits) predates its warning and is recorded, not counted.

---

## Provenance, caveats and known limits

- Data. ESRB acts register and risk dashboard vintages, EBA transparency exercise
  vintages TE2020-autumn to TE2025 (on disk from UK-19, referenced in place),
  Eurostat ilc_mdes06, prc_hpi_a, tipspd22, ECB MIR, BIS CBPOL, WS_DSR, WS_TC,
  WS_SPP (GB fill), ESRB measures database. All direct open downloads, no
  registration anywhere in this candidate; bytes, sha256 and URLs in
  `data/raw/MANIFEST.md`. About 6.7 MB new at G1.
- The outcome is an EBA-sample, IRB-only proxy for national RRE distress: the
  counterparty-country cell aggregates the EBA-sample banks, not the national
  banking system. Bank counts and cell mass are carried in the panel; BG and HU are
  thin and every headline table is shown with and without them. The STA leg has no
  defaulted-by-country split, so IRB-only is by construction.
- Scoreboard vintages. The dashboard issues bracketing each adoption date
  (2016-09-29, 2019-07-04, 2021-12-09, each within seven days with a pre-adoption
  data cut-off) are on disk as vintage evidence. The quantitative conditioning uses
  current-vintage Eurostat and BIS series of the same indicator families, so
  revisions between vintage and today are a residual leakage channel; for the
  slow-moving stock indicators used (debt ratios, cumulated HPI growth) this is a
  second-order concern, it is flagged here, and the manuscript-stage cross-check
  against the on-disk vintage PDFs is a named G3 obligation.
- Coverage. Union outcome coverage 29 of 31 (IS, LI excluded with memo; 16 of 18
  warned covered by at least one system, 15 on the EBA leg). GB house prices are
  BIS, not Eurostat, and flagged per country. Household debt for GB and NO is BIS
  WS_TC. SILC is survey-year timed and GB-less; forbearance conventions differ
  across countries within the EBA-harmonised definitions.
- Inference. n is 24; everything is exact or permutation-based (100,000 seeded
  draws); no asymptotic p is load-bearing. The S3 jackknife range is [-0.12, +0.12]
  pp. The rank-scale residual (p 0.03-0.06 in some S3 cuts) is reported in Finding
  1 and scoped in the abstract; it is the one number a referee could press and the
  paper must not hide it.
- Framing. Warned status is selected, not assigned; every statement is
  measurement and validation, no causal claim is load-bearing; the RQ3 bound is
  descriptive.
- What the design cannot support. It cannot decide whether the 2021-cohort
  warnings would predict distress over a longer horizon (the window ends 2025Q2);
  it cannot separate the warnings' information from the indicators they were built
  on, which is exactly the finding; it cannot rule out a rank-ordering residual at
  the observed magnitudes; and it cannot identify policy feedback (RQ3 is a bound).
- Determinism. SEED=0 throughout; full pipeline re-run reproduced every results
  JSON byte-identically; printed output in `results/g2_run.log`.

## What the abstract can carry

Countries the ESRB warned about residential real estate went on to show worse
realised mortgage-credit deterioration than unwarned peers (mean gap +1.00 pp of
defaulted share, permutation p 0.022), but the entire gap is accounted for by the
selection rule and by mean reversion: conditional on pre-warning leverage growth,
boom intensity and starting defaulted-share levels, the warned-control contrast is
-0.02 pp (se 0.21, permutation p 0.92, MDE 0.58 pp against a realised spread of
1.12 pp), and the scoreboard's household-credit-growth indicator alone carries the
predictive content the warnings had (rho +0.53, p 0.008, surviving its own
reversion attack). An unstable rank-scale ordering residual (p 0.03-0.06 in some
cuts, absent in the full specification and in the arrears system) is flagged, not
claimed. The honest headline is the pre-registered alternative: the warnings
identified the booms, and added no measurable information beyond the indicators
they were built on.
