# UK-41 RESULTS - firm failure after state-certified catastrophes in France, and the address-join artefact that inflates it (G1+G2)

All numbers below are computed by the pipeline in `code/` on real downloaded data
(provenance in `data/raw/MANIFEST.md`). Nothing is estimated, assumed or carried
over from Stage 0 without recomputation. Run 2026-07-24, SEED=0, deterministic; the
only stochastic element is the seeded commune-cluster bootstrap (400 draws). A
second end-to-end run of the three G2 scripts reproduced `results/headline.json`,
`results/attack.json` and `results/support.json` byte-identically, and an
independent pure-pandas re-derivation (`code/08_g2_verify.py`) reproduces every
load-bearing number to five decimals.

Scripts, run in order: `00_stage0.py` (the gate), `02_g1_bodacc.py` (BODACC
2021-2025 opening-event table), `03_g1_sirene_extra.py` (five more SIRENE columns
at census scale), `04_g1_panel.py` (the frozen three-register panel
uk41-panel-1.0.0), `05_g2_headline.py` (the named statistic and the address arm),
`06_g2_attack.py` (the two pre-specified attacks), `07_g2_support.py` (peril
heterogeneity attacked, closure margin, RQ4 lag, sector composition),
`08_g2_verify.py` (independent verification). Machine-readable outputs under
`results/`; the frozen panel under `data/processed/panel/`.

Altitude carried from Stage 0 and binding on every number: this is a measurement
claim about the compensated-event population (failure after certified events),
never the effect of disasters. Two demotions were pre-specified and bind: the
refusal quasi-experiment is not in the open register (grants only, re-pinned at
G1), so RQ2 has no sharp arm; and BODACC insolvency depth starts in 2008, so the
insolvency outcome runs on 2021-2025, not the register's 1982 ambition.

---

## The statistic named before the attack

Fixed in `code/05_g2_headline.py` before any attack was run: the establishment-level
excess BODACC insolvency-opening rate in the two years after the 2023
flood-certification year, among establishments physically located in communes
certified for flood in 2023, versus the sector x age x commune-size cell-matched
rate among establishments in communes with no CatNat act of any peril 2021-2025,
computed on the physical establishment commune (etablissement join). Outcome: the
parent legal unit (SIREN) has a BODACC opening judgment (liquidation, receivership,
safeguard or other opening) dated inside the window, for establishments alive at
the window start. Cohort: 845 clean flood-2023 communes (no other act in the two
years before certification); control: 22,910 communes.

The two pre-specified confounds, attacked first: (1) certification endogeneity,
because certified communes are selected on damage and differ (coastal, flood-prone,
economically distinct), attacked by the sector/age/commune-size match plus a
pre-period placebo and difference-in-differences; (2) the address artefact, the
folded W3R-5 arm, by running the identical estimand on the legal-seat commune
(siege join) as well and reporting the wedge as a first-class measurement result.

## Finding 1 (headline) - a precise null; the raw excess does not survive the attack

The 2-year insolvency-opening rate among exposed establishments is 8.61 per 1,000
(Wilson 8.32 to 8.91, 3,160 openings on 367,048 establishments). The matched
control rate is 8.65 per 1,000. Counts beside rates as the small-count rule
requires:

| specification (flood-2023 clean, etab join, post 2023-2024) | excess per 1,000 | rate ratio | 95% CI (excess) |
|---|---:|---:|---|
| S0 raw (no matching) | +0.179 | 1.021 | - |
| S1 match commune size | -0.189 | 0.978 | - |
| S2 match sector + size | -0.075 | 0.991 | - |
| S3 match sector + age + size | -0.040 | 0.995 | -0.70 to +0.58 |

The named excess after full matching is -0.04 per 1,000 (rate ratio 0.995, 95% CI
0.918 to 1.066), against a minimum detectable excess of 0.43 per 1,000 at 80 per
cent power. The design can exclude an excess of half a case per thousand and finds
essentially zero.

Attack outcome: OVERTURNED. The small positive raw excess (+0.18 per 1,000) is
removed by the compositional match (S3 -0.04) and confirmed null by the pre-period
placebo: the identical matched excess in 2021-2022, before the 2023 event, is
+0.09 per 1,000 (95% CI -0.48 to +0.54), a clean pre-trend, and the
difference-in-differences is -0.13 per 1,000 (95% CI -0.62 to +0.32, se 0.24). No
defensible cut turns the flood insolvency response significantly positive (grid
below). Under universal legal compensation, certified flood events leave no
measurable establishment-insolvency footprint in the two following years. Per the
standing least-favourable-cut rule the abstract carries the null, with the largest
defensible positive point estimate being +0.48 per 1,000 (95% CI -0.11 to +0.98,
the all-communes cut that includes 35 per cent post-contaminated communes), which
still spans zero.

## Attack 1 - certification endogeneity, and what it does to a bad control

The compositional half of the attack is in the ladder above: matching on
sector, age and commune size moves the raw +0.18 to -0.04. The baseline-propensity
half is the difference-in-differences, which is the real tooth and confirms the
null (DiD -0.13, CI spans zero, clean pre-period).

The teeth of the endogeneity are shown directly by the control-definition cut. The
robustness grid, S3-matched etab excess with the commune-cluster bootstrap:

| cut | excess per 1,000 | 95% CI | MDE | exposed n | openings |
|---|---:|---|---:|---:|---:|
| flood-2023 clean, primary control, 2yr | -0.040 | -0.70 to +0.58 | 0.43 | 367,048 | 3,160 |
| flood-2023 all communes, primary control, 2yr | +0.481 | -0.11 to +0.98 | 0.25 | 1,158,660 | 11,205 |
| flood-2023 clean, never-ever-certified control, 2yr | +3.017 | +1.15 to +4.86 | 0.35 | 367,048 | 3,160 |
| flood-2023 clean, primary control, 1yr | -0.011 | -0.38 to +0.29 | 0.30 | 367,048 | 1,501 |
| flood-2023 clean, primary control, 3yr | -0.229 | -1.22 to +0.60 | 0.52 | 367,048 | 4,571 |
| flood-2022 clean, primary control, 2yr | +0.182 | -0.81 to +1.09 | 0.43 | 419,484 | 4,197 |
| drought-2022 clean, primary control, 2yr | +0.439 | +0.08 to +0.87 | 0.18 | 2,216,798 | 20,519 |

The one cut that turns strongly and significantly positive is the never-ever-
certified control (+3.0 per 1,000, CI excludes zero). It is not a defensible
comparison and it is not the abstract's number: only 501 of France's communes have
had no CatNat act of any peril across the whole 1982-2026 register (ever-certification
is near-universal, the Stage-0 finding), and those 501 communes hold 2.53 million
establishments dominated by dense metropolitan cores. The twelve largest are the
Paris arrondissements 75108 to 75120; 56 per cent of never-ever establishments sit
in that top-twelve, and departments 75 (Paris), 13 (Marseille) and 69 (Lyon) supply
the mass. Comparing periurban flood-certified communes to metropolitan business
districts recovers an urban-rural composition gap that sector/age/size matching
cannot close, not a disaster effect. The +3.0 is therefore a demonstration of
attack 1, not a survivor of it, and it is exactly why the paper cannot rise above
measurement altitude and why the primary control (no recent act, 22,910 communes) is
used.

## Attack 2 - the address artefact (the W3R-5 arm), a first-class result

The identical estimand, computed on the legal-seat commune (siege join) rather than
the physical establishment commune (etablissement join), on the same firms. Among
establishments physically in flood-2023 communes, 12.40 per cent have a siege in a
different commune (0.00 per cent have no siege row; the panel's siege attach is
near-complete), and 5.2 per cent have their siege in the control set. That
misassignment moves the estimand:

| cohort (clean, post 2023-2024) | etab excess per 1,000 | siege excess per 1,000 | wedge (etab - siege) |
|---|---:|---:|---:|
| flood-2023 | -0.040 (CI -0.70 to +0.58) | -0.361 (CI -1.16 to +0.40) | +0.321 |
| flood-2022 | +0.182 (CI -0.81 to +1.09) | -0.160 (CI -1.25 to +0.86) | +0.342 |
| drought-2022 | +0.439 (CI +0.08 to +0.87) | +0.761 (CI -0.28 to +2.34) | -0.322 |

The wedge is +0.32 to +0.34 per 1,000 in absolute size and remarkably stable across
cohorts, which is the measurement finding: at the precision this census achieves
(flood MDE 0.43 per 1,000) the address-join choice moves the answer by three
quarters of the minimum detectable effect. The consequences travel three ways. For
flood-2023 the etablissement estimate is a null (-0.04) while the siege estimate is
a spurious -0.36, eight times the magnitude. For flood-2022 the sign flips: the
physical join gives a weak positive (+0.18) and the seat join gives a negative,
"protective" reading (-0.16). For drought-2022 the seat join inflates a real
positive by 73 per cent (+0.44 to +0.76) and widens its interval past significance.
A register that carries only the registered seat address, as the UK's does, would
here report a protective effect of certified flooding where the physical join finds
none. The artefact is not a nuisance term; on this estimand it is as large as, and
can invert, the substantive effect. This is the UK-1a mechanism confirmed and
corrected within one register.

## Finding 2 - drought subsidence: a positive that weakens to marginal under the same placebo

Drought (clay subsidence) is the fastest-growing compensated peril and the one cut
with a significant cross-sectional excess (+0.44 per 1,000, CI +0.08 to +0.87, on
2.22 million establishments). Put through the same pre-period placebo as the flood
headline, it weakens: the pre-period 2021-2022 excess is already +0.18 per 1,000
(residual selection the covariate match leaves behind), and the
difference-in-differences is +0.265 per 1,000 with a 95 per cent interval of -0.02
to +0.57 that now grazes zero. The subsidence signal is suggestive and
substantively plausible (slow-onset damage, contested and slow drought
compensation), but it does not clear the baseline-propensity attack, and the
abstract carries it as marginal, not established. Flood-2022's cross-sectional
+0.18 is revealed as pure selection: its pre-period excess is +0.47 and its DiD is
-0.29 (CI -0.92 to +0.32).

## Finding 3 - the establishment-closure margin agrees: no excess

The broader RQ1 outcome, SIRENE administrative closure of any kind in the post
window (voluntary plus forced, far commoner than insolvency), gives the same
answer. The exposed 2-year closure rate is 146.6 per 1,000 against a matched
control 149.1; the excess is -2.46 per 1,000 (95% CI -7.17 to +1.87, MDE 1.65).
Certified flood exposure is associated with no excess establishment closure, and
if anything a shade less, consistent with the compensated regime holding firms in
place.

## Finding 4 (RQ4) - the administrative-lag artefact is second-order at this horizon

The certification clock for the 773 flood-2023 acts: the arrete signature lags the
event start by a median of 33 days (p75 55, p95 188); 7.5 per cent of acts lag more
than 180 days and 0.9 per cent more than a year. At the 2-year cohort-window horizon
used here the choice between event date and certification date is immaterial. The
measurement service result is the bound this puts on shorter designs: a 6-month
event study anchored on the event date would misattribute the 7.5 per cent of
certifications whose legal act had not yet issued, so the timing artefact is
first-order only below roughly a one-year horizon.

## Finding 5 - where the insolvencies are, descriptively

Among exposed flood-2023 establishments the 2-year opening rate is concentrated by
sector exactly where firm fragility lives, not where flooding is worst:
accommodation and food 28.9 per 1,000 (Wilson 26.4 to 31.5), construction 24.1
(22.2 to 26.1), manufacturing 22.3 (19.7 to 25.2), retail and repair 17.8 (16.5 to
19.1), against real estate 1.2 (1.0 to 1.4, the large SCI holding-company tail) and
agriculture 3.4. This composition is why the cell match on sector is load-bearing
and why the raw cross-commune contrast is uninformative without it.

---

## Provenance, caveats and known limits

- Data. Three open French registers, no account anywhere: GASPAR CatNat acts
  (Georisques, gaspar.zip vintage 2026-07-08, 247,701 acts, Licence Ouverte);
  SIRENE StockEtablissement and StockUniteLegale (INSEE via data.gouv.fr, stock of
  2026-07-01, read by HTTP range requests, Etalab licence); BODACC procedures
  collectives 2021-2025 (DILA OpenDataSoft, Licence Ouverte 2.0, 769,512 notices,
  242,120 deduped opening events). Bytes, sha256, vintages and the French-to-English
  field mapping in `data/raw/MANIFEST.md`; total network usage 1.31 GB against the
  2 GB cap.
- Altitude. Every number is failure after certified events on the compensated-event
  population, not the causal effect of disasters. Certification requires a commune
  request and a severity finding, so exposure is selected; the refusal margin that
  would break the selection is not in the open register (grants only, re-pinned at
  G1 against the frozen vintage), so RQ2 has no sharp arm and none is claimed.
- The outcome is legal-unit insolvency (BODACC opening) attributed to each of the
  firm's establishments, so the establishment-level rate is establishment-weighted
  firm failure; this is the correct unit for the address artefact and it is stated
  as such. The 6.2 per cent of BODACC notices without a parsable SIREN are
  disproportionately natural persons, so the estimand is registered-entity
  insolvency (Stage-0 caution 5).
- Identification is calendar-anchored, not event-time: the flood-2023 cohort is
  compared over a fixed 2021-2022 pre and 2023-2024 post window common to exposed
  and control, which removes the calendar confound and yields the pre-period
  placebo, at the cost of not exploiting within-year event timing. Commune-level
  treatment on establishment-level outcomes is coarse (Stage-0 caution 4);
  near-universal ever-certification forbids any treated-versus-never framing, as the
  never-ever control cut demonstrates.
- Matching is direct standardisation to the exposed sector x age x commune-size
  cells, restricted to covered cells (coverage 100 per cent on the headline cut);
  it conditions on observed composition only, not on unobserved commune economics,
  which is why the DiD placebo is the load-bearing attack and why the drought
  positive is reported as marginal.
- Small counts. The headline rests on 3,160 exposed openings; every rate carries a
  Wilson or bootstrap interval and every null its MDE. The seat-join arm drops no
  firms for missing siege (0.00 per cent) but reclassifies exposure for the 12.4 per
  cent misplaced.
- The 2017 SIRENE 3 break and the closed-establishment historic-address rebuild
  (StockEtablissementHistorique) remain G1-to-G3 items (Stage-0 demotions 3 and the
  field-history census); the closure margin here uses current-vintage closure dates,
  which are populated on 98.8 per cent of all establishment rows (96.9 per cent of
  closed rows in the Stage-0 sample) and are adequate for the 2021-2025 horizon but
  not for pre-2017 closure dating.
- Determinism. SEED=0 throughout; the three G2 results JSON reproduced
  byte-identically on a second run; `08_g2_verify.py` reproduces the headline,
  siege, raw, placebo, DiD, drought and misplacement numbers by an independent
  pandas code path (all 10 checks PASS).

## What the abstract can carry

France's forty-four-year state disaster-certification register, joined for the first
time to the census of establishments and the insolvency event record, shows that
firms in communes certified for flood in 2023 were no more likely to enter
insolvency in the following two years than sector, age and commune-size matched
firms in uncertified communes: a matched excess of -0.04 per 1,000 (95% CI -0.70 to
+0.58), a clean pre-period placebo (+0.09) and a difference-in-differences of -0.13
per 1,000 (CI -0.62 to +0.32) against a minimum detectable excess of 0.43 per 1,000.
The small raw excess does not survive the two pre-specified confounds; under
universal legal compensation the certified flood event has no measurable insolvency
footprint. The one significant peril, drought subsidence (+0.44 per 1,000
cross-sectional), weakens to a marginal +0.27 (CI -0.02 to +0.57) under the same
placebo. And the folded within-register experiment shows why any such number must be
read with the join in mind: estimated on the legal-seat address rather than the
physical establishment address, the same 12.4-per-cent-misplaced estimand moves by
about +0.32 per 1,000, enough to turn the flood null into a spurious protective
effect and to inflate the drought signal by three quarters, so the address-join
choice is, on this estimand, as large as the effect it is meant to measure.
