# UK-38 RESULTS - can the outcome record adjudicate the ESRB's housing acts?

All numbers below are computed by the pipeline in `code/` and `code/v2/` on real
downloaded data: the ESRB acts register and risk dashboard vintages, the EBA
transparency panel (on disk from the UK-19 gate, referenced in place), Eurostat
EU-SILC arrears and house price indices, ECB MIR mortgage rates, BIS policy rates,
household credit and debt service ratios, and the ESRB national macroprudential
measures database. Nothing is estimated, assumed or carried over from Stage 0.

This file is the record after protocol v2. It reports three certified claims, one
machine envelope over the headline, four claims that the attacks registered
against them cannot test, and one claim dropped under its own escape clause. The
adjudication is in `attacks/V2-RUN.md`, which governs where it differs from the
earlier `attacks/V2-RUN-round1.md`; the withdrawn strings are in
`attacks/WITHDRAWN.txt`; the envelope is in `attacks/ENVELOPE-CHECK.md` and
`results/envelope.json`.

Scripts, all SEED=0 and deterministic: `00_stage0.py` (the gate), `01_g1_data.py`
(conditioner downloads), `02_panel.py` (panel assembly), `03_headline.py` (the
named statistic), `04_attack.py` (the two pre-specified attacks), `05_support.py`
(supporting statistics), `code/v2/r2_a1.py` to `code/v2/r2_a8.py` (the eight
registered attacks, re-implemented independently), and `code/v2/envelope.py` (the
product-space envelope). Machine-readable outputs in `results/`; the frozen
transcripts of the superseded run are in `audit/`.

Analysis panel: 31 countries, 18 warned by any pre-shock ESRB residential act and
13 unwarned EEA controls. Primary outcome sample: 24 countries with an EBA IRB
retail-secured-by-real-estate defaulted-share cell at both 2021Q4 and 2025Q2, 15
warned against 9 controls. Second outcome system: EU-SILC mortgage or rent
arrears, 28 countries. IS and LI carry no comparable open outcome series and are
documented exclusions.

---

## Certified claim 1 - the register, and the assignment it fixes

Attack A1 admissible, verdict SURVIVES. The country-name table used to parse the
register was generated from three code tables read off disk, the tz database
`iso3166.tab`, the EBA `TR_Metadata` country sheet and three Eurostat geo label
dictionaries, giving 317 names over 253 ISO codes with no name typed into the
script. Both HTML snapshots are sha256-verified against the manifest.

The register comprises 26 country-specific acts across three cohorts, adopted in
2016, 2019 and 2021 only. It defines a warned set of 18 countries, AT BE BG CZ DE
DK FI FR GB HR HU IS LI LU NL NO SE SK, and an unwarned control set of 13 as the
complement of the 31-state universe. There are zero symmetric-set-difference
discrepancies against the published index and zero publication-date mismatches.

CONTROL-FALSE deleted two 2016 residential entries and rewrote one non-residential
title to contain the phrase, giving 24 acts and 17 warned countries: OVERTURNED on
three triggers. CONTROL-TRUE re-cased the phrase in 26 act titles, reversed all
entry blocks in document order and substituted four country names for alternative
valid forms from the same on-disk tables, including `Britain (UK)` in ESRB/2016/12
and `Czechia` in ESRB/2019/10: SURVIVES.

## Certified claim 2 - the unconditional contrast, on a constant-composition panel

Attack A4 admissible, verdict SURVIVES. The balanced panel is built from EBA
TE2022, 2021Q4, 63 reporting banks, and TE2025, 2025Q2, 66 banks, exposure class
406, counterparty-country cells, keeping only banks reporting at both dates.

| cut | difference (pp) | inference | n warned, control |
|---|---:|---|---|
| balanced bank panel | +0.895 | label permutation p 0.00908, 100,000 draws | 15, 9 |
| balanced, Hodges-Lehmann | +0.619 | 95 per cent interval [+0.202, +1.782] | 15, 9 |
| countries retaining at least 80 per cent of 2021Q4 exposure mass | +0.990 | p 0.00019, 17 countries against a registered floor of 15 | |
| unbalanced, as the pipeline computes it | +1.004 | p 0.02116 | 15, 9 |
| arrears system, matched country set | +0.579 | p 0.10179 | |

CONTROL-FALSE, a synthetic two-vintage panel in which no bank's true defaulted
share moves and four zero-default banks per warned country exit, returns
unbalanced +1.025 pp against balanced +0.017 pp: OVERTURNED, modal over 21 seeds.
The same panel with a +1.0 pp warned arrears shift also returns OVERTURNED.
CONTROL-TRUE, those exits plus a true +1.0 pp warned rise present in the balanced
subset, returns SURVIVES on 20 of 21 seeds.

The claim that survives is therefore narrow and exact: the unconditional
warned-minus-control difference is not an artefact of changing bank composition,
and the independent arrears system shows no contrast of that size, its p of
0.10179 sitting above the 0.05 that would have falsified the second half of the
claim.

## Certified claim 3 - the design can detect an effect of the size at issue

Attack A6 admissible, verdict SURVIVES. Injection-recovery over warned-country
effects d in {0.00, 0.25, 0.50, 0.58, 0.75, 1.00, 1.50} percentage points, 1,000
replications at each point, Freedman-Lane inference at 2,000 draws, on levels and
on ranks.

| d, pp | 0.00 | 0.25 | 0.50 | 0.58 | 0.75 | 1.00 | 1.50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| level-scale rejection rate | 0.072 | 0.221 | 0.699 | 0.815 | 0.984 | 1.000 | 1.000 |
| rank-scale rejection rate | 0.051 | 0.246 | 0.594 | 0.719 | 0.894 | 0.999 | 1.000 |

Size at d = 0 is 0.072 on levels, inside the registered ceiling of 0.075 but not
comfortably. Power at 0.58 pp is 0.815, so the 80 per cent power point of the
simulated curve is 0.58 pp. This is a simulated recovery rate, not an algebraic
identity in the fitted standard error, and it is the only power statement the
paper now makes.

CONTROL-FALSE replaces the warned indicator with an indicator that shares 52.5 per
cent of its variance with the conditioner, and power at 0.58 pp falls to 0.604,
below the registered 0.70: OVERTURNED. CONTROL-TRUE, a 240-country replicated
panel, gives size 0.044 and power 1.000 from 0.25 pp upward: SURVIVES.

---

## The envelope over the headline

The headline of the earlier draft was the conditioned warned coefficient, computed
at one cell: the S3 conditioner set, the full country sample and the 2021Q4 to
2025Q2 window. `code/v2/envelope.py` derives the specification space from the
pipeline's own source with `_shared-tools/candidate_space.py` and evaluates the
coefficient on every admissible cell of it. The base cell reproduces the pipeline
exactly, at -0.020 pp with a standard error of 0.208 and a permutation p of
0.92427, as does the unconditional cell at +1.004 pp, standard error 0.431,
permutation p 0.02195.

Four dimensions were discovered, none supplied: the conditioner subset, 176 levels
from the pipeline's own derived indicator set of 10 columns and its own subset
enumerator; the base quarter, 8 levels; the end quarter, 22 levels; and the
reporting-bank floor, 4 levels, which generalises the two thin cells the attack
script drops by name. The product is 123,904 cells, of which 39,704 are
admissible after five exclusion rules and 23,744 are computable on the data at the
pipeline's own minimum sample of 20. A one-at-a-time star through any base cell
reaches 207 of the 39,704, which is 0.52 per cent.

| scope | cells | minimum, pp | maximum, pp |
|---|---:|---:|---:|
| whole derived space | 23,744 | -0.9235 | +5.0839 |
| the published 2021Q4 to 2025Q2 window only | 247 | -0.5962 | +1.5519 |
| specifications carrying the starting share and a leverage or boom term | 3,456 | -0.6938 | +1.0937 |

The winning cells, with permutation p computed at each:

- Whole-space minimum -0.9235 pp, standard error 0.3238, n 23, permutation p
  0.01057, at conditioners `eba_pre_share_pct`, `d_pre_pp`, `silc_2021`, base
  quarter 202006, end quarter 202206, bank floor 2.
- Whole-space maximum +5.0839 pp, standard error 2.6294, n 24, permutation p
  0.01602, at conditioner `hh_debt_gdp_2021` alone, base quarter 202006, end
  quarter 202212, bank floor 2.
- Published-window minimum -0.5962 pp, permutation p 0.04294, at conditioners
  `eba_pre_share_pct`, `boom_hpi_15_21`, `d_hh_debt_15_21`, bank floor 3.
- Published-window maximum +1.5519 pp, permutation p 0.00524, at conditioner
  `boom_hpi_15_21` alone, bank floor 3.

On the rank scale, which carries different units and is therefore built as a
separate space rather than as a dimension of this one, the whole-space extremes
are -3.2744, permutation p 0.44554, and +13.8344, permutation p 0.00017, against a
base cell of +3.2493, permutation p 0.06202.

What the maximum is made of is worth stating. At a bank floor of 2, Greece stays in
the sample, and its defaulted share falls by 28.13 pp between 2020Q2 and 2022Q4 as
its legacy stock is wound down. A specification that conditions on the level of
household debt but not on the starting defaulted share therefore reads that
wind-down as a control-group improvement and returns a large positive warned
coefficient. That is not a robustness of the positive contrast; it is the
mean-reversion confound entering unconditioned.

The consequence for the paper is the finding. The conditioned coefficient is not
identified by this design: over the derived space it runs from -0.92 pp to +5.08
pp, and even holding the published window fixed it runs from -0.60 pp to +1.55 pp,
with permutation p below 0.05 at both ends of that window range. The value of
-0.02 pp is one cell of 23,744.

---

## What the registered attacks could not test

Four of the eight registered attacks returned the same verdict on both controls
and are inadmissible under the protocol's two-sided gate. Their claims are
recorded as untestable by the design registered against them. The numbers below
are diagnostics, not results, and no claim in the manuscript rests on any of them.

### C2, the composition of the warned set. A2 inadmissible

CONTROL-FALSE OVERTURNED on 21 of 21 seeds, CONTROL-TRUE OVERTURNED on 20 of 21.
The realised pooled standard deviation of the change in household debt to GDP is
12.04 pp, so the registered +5.5 pp warned shift is 0.46 of a standard deviation,
and at 16 warned against 12 controls the exact Mann-Whitney rarely reaches the raw
p below 0.005 that Holm over ten indicators demands.

Diagnostics on the real data: common sample 28 countries; leverage raw p 0.0113,
Holm-adjusted 0.1013; price growth raw p 0.6978; leverage p 0.0091 dropping GB
and NO. The selection gradient itself, as medians with exact Mann-Whitney p:

| indicator | warned | control | p |
|---|---:|---:|---:|
| HPI growth 2015-21, per cent | +49.3 | +46.9 | 0.521 |
| household debt to GDP change 2015-21, pp | +1.6 | -3.9 | 0.009 |
| household debt to GDP level 2021, per cent | 64.3 | 38.0 | 0.030 |
| defaulted share 2021Q4, per cent | 0.88 | 2.81 | 0.049 |
| pre-window trend 2020Q1-2021Q4, pp | -0.19 | -0.64 | 0.002 |
| HPI path 2021-24, per cent | +11.1 | +25.2 | 0.039 |
| policy-rate rise 2021m12 to peak, pp | +4.5 | +4.5 | 0.377 |
| outstanding mortgage rate change 2021m12-2023m12, pp | +0.51 | +2.47 | 0.045 |

### C3, a milder realised shock. A3 inadmissible

CONTROL-FALSE OVERTURNED on 20 of 21 seeds; CONTROL-TRUE modal WEAKENED, 10 of 21,
with SURVIVES on 2. The non-euro subsample is 7 warned against 2 controls, and with
two controls the smallest attainable two-sided exact Mann-Whitney p is 0.056, so
the registered WEAKENED limb fires on nearly any draw.

Diagnostics: pooled Hodges-Lehmann price-path shift -15.99 pp, p 0.013; euro-only
-19.48 pp, p 0.0057; non-euro-only -8.98 pp, p 0.667; no sign flip in either
regime. The level-conditioned mortgage-rate contrast is +2.00 pp with rank
permutation p 0.0051.

### C5, the conditioned null on the magnitude scale. A5 inadmissible

CONTROL-FALSE OVERTURNED. CONTROL-TRUE modal WEAKENED, 17 of 21 seeds, SURVIVES on
none. Two reasons, both computed. The registered construction sets the warned
effect to zero only in expectation: over 5,000 residual permutations the warned
coefficient has mean +0.005 pp and standard deviation 0.189 pp against a 0.58 pp
threshold, ranging over the 21 registered seeds from -0.580 to +0.519 pp. And the
curve enumerates every conditioner subset of size 0 to 3, so it contains the
unconditional specification and every under-conditioned one, which the claim does
not cover: on the seed-0 claim-true panel the unconditional warned coefficient is
+1.402 pp, p 0.0012, the starting-share-only one +0.606 pp, p 0.0012, and 66.7 per
cent of the level curve returns a coefficient above +0.58 pp with p below 0.05 on a
panel the register calls claim-true.

Diagnostics on the real data: K = 10 conditioners, 93 of 176 subsets fitted at n at
least 20, level-curve hit share 0.086, rank-curve hit share 0.570, worst level
specification `silc_2021` with `boom_hpi_15_21` at +1.019 pp, p 0.0144; the 2020Q1
starting-share refit -0.119 pp, p 0.614; the leave-one-country-out limb spanning
[-0.120, +0.120] pp with the worst cell at drop HU, +0.120 pp, p 0.595. The
registered 2021-cohort refit is not estimable: dropping the 2016 and 2019
recipients leaves n = 14, below the registered minimum of 20.

The envelope above is the constructive replacement for this attack. Where A5 could
not discriminate, the product-space evaluation states directly what the space
permits.

### C7, the indicator horse race. A7 inadmissible

CONTROL-FALSE OVERTURNED on 21 of 21 seeds; CONTROL-TRUE OVERTURNED on 12 of 21.
Holm over nine indicators requires the smallest raw conditioned p below 0.0056, and
an outcome generated from leverage alone at Spearman 0.53 with n = 24 does not
reach that in most draws: at seed 0 the realised rho is 0.415, conditioned p
0.0667, Holm-adjusted 0.534. The attack rejects a true claim more often than not.

Diagnostics on the real data: household debt to GDP change has rho +0.529 with
conditioned rank p 0.0213 and Holm-adjusted 0.192; no rival scoreboard-family
indicator clears Holm on either the narrow registered reading or the broader one.
The bivariate correlations, recorded and not claimed:

| indicator | banking rho (n) | p | arrears rho (n) | p |
|---|---:|---:|---:|---:|
| household debt to GDP change 2015-21 | +0.53 (24) | 0.008 | +0.29 (28) | 0.139 |
| household debt to GDP level 2021 | +0.34 (24) | 0.101 | +0.30 (28) | 0.118 |
| HPI growth 2015-21 | +0.14 (24) | 0.525 | +0.04 (27) | 0.838 |
| defaulted share 2021Q4 | -0.85 (24) | 0.000 | -0.36 (24) | 0.085 |
| pre-window trend 2020Q1-2021Q4 | +0.41 (24) | 0.045 | +0.56 (24) | 0.005 |
| HPI path 2021-24 | -0.37 (24) | 0.072 | -0.41 (27) | 0.036 |
| policy-rate rise | -0.45 (23) | 0.032 | -0.41 (27) | 0.034 |
| BIS household debt service ratio 2021Q4 | +0.39 (12) | 0.215 | +0.73 (11) | 0.013 |

The last row runs on 11 to 12 countries, below the panel's own coverage floor, and
is an appendix table carrying no claim.

## The claim dropped under its own escape clause

C8, that the conditioning is not an artefact of using current-vintage indicator
series, is DROPPED. Both 2021-12-09 PDFs are sha256-verified. Recovery of
as-of-vintage country values yields 1 of 24 countries for household debt and 0 of
24 for residential property price growth, against a registered floor of 18, so the
registered escape binds and A8 is not implementable. The reason is the source, not
the parser: the dashboard prints country labels and axis tick labels in its text
layer while the per-country values are drawn as vector bars, Annex II is prose and
carries no country values, and the highest count of ISO-adjacent numbers on any
page of either document is 5. Vintage leakage is therefore an untestable limitation
with the recovered count stated, not a claim in either direction.

---

## Provenance, caveats and known limits

- Data. ESRB acts register and risk dashboard vintages, EBA transparency exercise
  vintages TE2020-autumn to TE2025 (on disk from UK-19, referenced in place),
  Eurostat ilc_mdes06, prc_hpi_a, tipspd22, ECB MIR, BIS CBPOL, WS_DSR, WS_TC,
  WS_SPP for the GB fill, and the ESRB measures database. All direct open
  downloads, no registration anywhere; bytes, sha256 and URLs in
  `data/raw/MANIFEST.md`.
- The outcome is an EBA-sample, IRB-only proxy for national residential distress:
  the counterparty-country cell aggregates the transparency-exercise banks, not the
  national banking system. The standardised leg publishes no defaulted-by-country
  split, so IRB-only is by construction. Bank counts and cell mass are carried in
  the panel, and the reporting-bank floor is now a swept dimension rather than a
  named exclusion of two countries.
- Coverage. Union outcome coverage 29 of 31, with IS and LI excluded by memo. 16
  of 18 warned countries are covered by at least one measurement system, a share of
  0.889 with a Wilson 95 per cent interval of [0.672, 0.969], and 15 of 18 on the
  banking leg, 0.833 with [0.608, 0.942]. Of the 24 countries in the primary
  outcome sample, 17 retain at least 80 per cent of their 2021Q4 exposure mass in
  the balanced panel, 0.708 with [0.508, 0.851]. GB house prices are BIS rather
  than Eurostat; household debt for GB and NO is BIS WS_TC; EU-SILC is survey-year
  timed and has no GB entry after 2018.
- Inference. n is 24 on the primary leg; everything is exact or permutation-based
  at 100,000 seeded draws, and no asymptotic p is load-bearing.
- Framing. Warned status is selected, not assigned. Every statement is measurement
  and validation, and no causal claim is load-bearing anywhere.
- Determinism. SEED=0 throughout. The pipeline was re-run end to end after
  completion and every results JSON reproduced byte-identically; every raw-file
  sha256 matches the manifest. The envelope is a pure function of the frozen panel
  and the pipeline source.

## What the abstract can carry

The ESRB issued 26 dated, country-specific residential real estate acts across 18
countries before the 2022 tightening, and the register that fixes the assignment is
exact. Warned countries then deteriorated more than unwarned controls on a
constant-composition bank panel, by +0.895 pp of defaulted share with a
label-permutation p of 0.00908, and no contrast of that size appears in the
independent arrears system, at +0.579 pp with p 0.10179. The design has power: the
simulated 80 per cent recovery point is 0.58 pp with size 0.072. What the outcome
record cannot do is adjudicate the acts once the contrast is conditioned. Over the
derived specification space of 39,704 admissible cells the conditioned warned
coefficient runs from -0.9235 pp to +5.0839 pp, and from -0.5962 pp to +1.5519 pp
at the published window alone, with the earlier draft's -0.02 pp being one cell of
23,744. The honest headline is that the sign and size of the conditioned contrast
are a property of the specification rather than of the data.
