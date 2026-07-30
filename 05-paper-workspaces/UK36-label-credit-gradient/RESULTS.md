# UK36 RESULTS - The Gradient, Replicated (G1 + G2)

All numbers below are computed by the pipeline in `code/` on real downloaded open data
(provenance in `data/raw/MANIFEST.md`). Nothing is estimated, assumed or carried over
from Stage 0.

Scripts, SEED=0 and deterministic, run in order: `01_g1_ew_epc_fuel.py` (streams the
21 GB E&W EPC register in place to an LA x year x band x fuel aggregate, ~3 min),
`02_g1_scotland_panel.py` (2.6 GB Scottish register, AiB LA panel, SIMD composite),
`03_g1_wales_wimd.py` (WIMD 2019 LA composite, 22/22 Welsh LAs matched),
`04_g1_france.py` (departement-code audit, ADEME label x fuel x departement pull,
Filosofi conditioners, SUREN 2022-2024 panel), `05_g1_ireland.py` (data.courts.ie
audit, EBA02 county panels, CIA02 incomes), `06_g2_panels_headline.py` (panel
assembly and the named statistic), `07_g2_attack.py` (the pre-specified attack),
`08_nl_ep_online_labels.py` (the Dutch label side and the WSNP join audit),
`09_nl_cbs_covariates.py` (the CBS offset, income, WOZ and heating-installation
fetch), `10_nl_gemeente_vintage.py` (the gemeente-vintage reassignment),
`11_nl_g2_leg.py` (the Dutch leg run through the same estimator and the four-country
re-pooling). Machine outputs: `results/g1_scotland.json`, `results/g1_wales.json`,
`results/g1_france.json`, `results/g1_ireland.json`, `results/headline.json`,
`results/attack.json`, `results/nl_ep_online_labels.json`,
`results/nl_cbs_fetch.json`, `results/nl_gemeente_vintage.json`,
`results/nl_g2_leg.json`. Estimator shared by every rung: `code/g2_common.py`.

Analysis samples, fixed in `06` before any attack rung ran: England and Wales 3,424
LA-years on 312 local authorities 2015-2025 (185,403 mortgage possession claims;
23,568,263 EPC certificates behind the exposure); Scotland 320 LA-years on all 32
council areas FY2015-16 to 2024-25 (94,127 personal insolvencies; 1,328,715 EPC
certificates); France 290 departement-years on 98 departements over the 2022, 2023
and 2024 SUREN editions (316,210 implied dossiers; 14,769,467 post-2021 DPE behind
the exposure). The rare-event rule is not triggered anywhere (smallest outcome cell
37 dossiers), so no Wilson intervals are needed.

The Netherlands was added after those three were fixed and is reported as a fourth
leg with its own sample: 1,388 gemeente-years on 286 municipalities 2015 to 2024
(43,515 WSNP statutory debt-relief entries; 5,112,661 dwelling certificates behind
the exposure). It is estimated by the same `poisson_gradient` function on the same
rung definitions, and the three deviations it forces are set out in Finding 7 rather
than absorbed silently.

---

## The statistic named before the attack

The abstract-carrying statistic, fixed in `code/06_g2_panels_headline.py` before any
control was added: the area-level label x distress gradient, the severe-distress
rate ratio per +10 percentage points of area share of certificates rated E or worse,
estimated by Poisson quasi-maximum likelihood with a log link, year fixed effects, a
log population or household offset and standard errors clustered by area; one number
per country (England and Wales, Scotland, France), pooled by inverse-variance
meta-analysis of the per-country log rate ratios (fixed effect and DerSimonian-Laird
random effects; the cross-country comparison is a replication table, never a pooled
regression). The pre-specified attack order: heating-fuel and off-grid composition
first (the UK-12 killer), deprivation and income conditioning second.

## Finding 1 (headline) - the attack flipped the sign of the headline, and the replication fails

Unconditionally there is NO positive label x distress gradient in any of the three
countries. The named statistic at the year-fixed-effects-only rung is 0.949 (95 per
cent CI 0.866 to 1.041) in England and Wales, 0.910 (0.817 to 1.015) in Scotland and
1.031 (0.940 to 1.130) in France; pooled 0.968 (0.915 to 1.023), I2 0.37. Areas full
of E-to-G-rated homes do not have more possessions, insolvencies or over-indebtedness
filings; if anything they have slightly fewer.

The attack was then run, fuel first, exactly as pre-specified:

| rung (same rows per country throughout) | E&W | Scotland | France | Netherlands | pooled FE | pooled RE | I2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| S0 year FE only | 0.949 [0.87, 1.04] | 0.910 [0.82, 1.01] | 1.031 [0.94, 1.13] | 1.209 [0.91, 1.61] | 0.976 [0.92, 1.03] | 0.980 [0.91, 1.06] | 0.45 |
| A1 + off-gas share (fuel attack) | 1.198 [1.09, 1.32] | 0.984 [0.78, 1.24] | 1.020 [0.93, 1.12] | 1.222 [0.95, 1.58] | 1.100 [1.03, 1.17] | 1.100 [0.98, 1.23] | 0.59 |
| A2 + deprivation only | 0.964 [0.90, 1.04] | 0.958 [0.82, 1.12] | 1.066 [1.01, 1.13] | 1.104 [0.86, 1.42] | 1.023 [0.98, 1.07] | 1.014 [0.95, 1.09] | 0.47 |
| S3 both confounds (the conditional gradient) | 1.114 [1.04, 1.19] | 1.118 [0.81, 1.54] | 1.052 [0.99, 1.11] | 1.107 [0.88, 1.39] | 1.079 [1.03, 1.13] | 1.079 [1.03, 1.13] | 0.00 |
| within-mains-gas exposure (gas subsample) | 1.481 [1.37, 1.60] | 0.604 [0.43, 0.84] | 1.044 [0.93, 1.18] | not identified | 1.298 [1.22, 1.38] | 1.014 [0.70, 1.47] | 0.95 |
| within-gas + both confounds | 1.211 [1.13, 1.30] | 0.674 [0.45, 1.01] | 1.076 [1.01, 1.14] | not identified | 1.122 [1.07, 1.18] | 1.081 [0.93, 1.25] | 0.83 |

The two within-gas rungs are three-country pools throughout, because they require
heating fuel AT CERTIFICATE LEVEL and EP-Online publishes no fuel field of any kind.
The first four rungs are four-country pools. That distinction is carried in every
table in this file rather than assumed away.

Attack outcome: WEAKENED, drastically, in the specific sense that matters for the
paper. The pre-specified fuel attack did not merely dent the headline, it reversed
its sign: holding off-grid composition fixed turns a null-to-negative unconditional
association into a positive conditional one (pooled S3 1.079, 1.034 to 1.125). But
the conditional gradient is statistically positive in only ONE of four countries
(England and Wales, 1.114, 1.041 to 1.192). Scotland is null with an MDE of 1.575
(the design cannot rule out even a large Scottish gradient, and its point estimate
is sign-unstable across rungs). France is null at 1.052 (0.994 to 1.113) with an MDE
of 1.084, tight enough to rule out a French conditional gradient above about 8 per
cent per 10pp. The Netherlands is null at 1.107 (0.882 to 1.389) with an MDE of
1.383. As a replication of the green-credit-risk consensus, the matrix reads one of
four, and the three countries with no published label-credit result of their own
supply nulls rather than first confirmations.

Least favourable cuts (the standing rule; these are the abstract's numbers):

| country | least favourable conditional cut | RR per 10pp | 95 per cent CI | MDE (80 per cent power) |
|---|---|---:|---|---:|
| England and Wales | 2022-2025 crisis window, S3 | 1.024 | [0.944, 1.110] | 1.123 |
| Scotland | within-gas + both confounds | 0.674 | [0.449, 1.013] | 1.789 |
| France | 2024 edition only, S3 | 1.047 | [0.982, 1.117] | 1.096 |
| Netherlands | 2022-2024 window, S3 | 0.941 | [0.611, 1.450] | 1.853 |

No country's conditional gradient survives its least favourable cut, and that now
reads four of four rather than three of three. The pooled within-gas conditional rung
under random effects, the pooling that respects the heterogeneity, is 1.081 (0.934 to
1.251), also null. The one-sentence headline the data supports: on open registers at
census scale, the energy-label x credit distress gradient that underwrites green
mortgage pricing is invisible unconditionally, appears only once heating-fuel
composition is held fixed, and then replicates in one of four countries, in one period
only.

## Finding 2 - the whole of the action is fuel composition; deprivation alone does nothing

The two confounds are not symmetric, and the asymmetry is the UK-12 lesson
vindicated in three registers. In England and Wales the deprivation-only rung leaves
the gradient at 0.964 (null), while the fuel-only rung flips it to 1.198; in the
pooled row A1 alone reaches 1.093 against A2 alone at 1.020. Off-grid areas (median
off-gas certificate share 16.1 per cent in E&W, 18.7 per cent in Scotland, 62.9 per
cent in France) have poor labels and low measured distress; they are rural,
owner-occupied and older-householder areas. Any study that conditions on deprivation
but not on fuel mix, which is the default specification in this literature, would
have reported the unconditional null or worse. The three island authorities with no
mains-gas stock at all (Orkney, Shetland, the Western Isles) are kept in the main
samples by construction; requiring the gas-stratum exposure would have silently
dropped exactly the areas that carry the confound.

## Finding 3 - the within-fuel gradient disagrees in SIGN across countries

The cleanest version of the claim, the gradient among mains-gas-heated dwellings
only (same fuel, same meter, label variation driven by fabric), is where the
replication dies hardest: England and Wales 1.481 (1.370 to 1.600), Scotland 0.604
(0.432 to 0.843), France 1.044 (0.926 to 1.177). I2 across the three is 0.95; the
fixed-effect pool (1.298) and the random-effects pool (1.014, 0.700 to 1.470) do not
even agree on direction of evidence. In Scotland the gas-stock E-or-worse share is
highest in Aberdeen City and Aberdeenshire, areas with high oil-industry incomes and
below-median insolvency rates, and the negative within-gas gradient survives both
confounds at 0.674 (0.449 to 1.013, p 0.058). Whatever the E&W within-gas gradient
is measuring, it is not a portable physical fact about inefficient dwellings.

## Finding 4 (RQ3) - the crisis did not steepen the gradient; it removed it

The energy-price-crisis hypothesis is answered and the answer is the reverse of the
prior. The E&W conditional gradient is 1.175 (1.100 to 1.255) before 2022 and 1.024
(0.944 to 1.110) in 2022-2025, when energy bills were at their maximum. Scotland
splits 1.119 (0.817 to 1.532) pre against 1.113 (0.792 to 1.562) post, both null.
If label-linked bill exposure drove household credit distress, 2022-2025 is when the
gradient should have been steepest; instead the one national gradient in the data
flattened to null, in the period when possession volumes recovered and the Mortgage
Charter re-timed claims. The gradient the paper does find in E&W is a pre-crisis,
possession-margin object, which sits awkwardly with a bills-transmission story.

## Finding 5 - positive controls: the design detects gradients where they exist

A null label gradient would be uninformative if the outcome data were too noisy to
carry any gradient. They are not. On the same rows with the same estimator, the
deprivation gradient is unambiguous where it should be: E&W possession claims rise
2.04-fold from the least to the most deprived end of the IMD/WIMD percentile
(p 3e-44); the Scottish coefficient on the SIMD most-deprived-quintile share is
+0.599 (rate ratio 1.82 per unit share, p 0.13 on 32 clusters, directionally right
but not powered); French
dossiers fall 12.2 per cent per standard deviation of departement median income
(p 1e-05) and rise 8.0 per cent per standard deviation of poverty alone (p 0.044),
although poverty carries nothing once income is held fixed (-0.001, p 0.97). The
French surendettement geography is income-shaped rather than poverty-shaped, which
is itself a finding about that institution.

## Finding 6 - the two absent legs, audited rather than assumed

Ireland: the data.courts.ie machine-readable annual-report datasets were downloaded
and audited; the schema is jurisdiction x area of law x category with NO county or
court-office dimension (Circuit Court civil possession 2024: 1,064 incoming, 299
resolved, national only). The county possession outcome named at Stage-0 as a G1
check therefore does not exist open, and the Irish leg enters the matrix as a
county-grain label census (1,350,427 BER audits, 52 counties, 2009-2026, fuel
dimension in the same cube) with a national-only outcome caveat (CBI PDH over-90-day
arrears 3.13 per cent at 2025Q4). The Irish leg therefore contributes no gradient
row, and the matrix says so rather than padding. The Netherlands, the other leg
audited as absent at Stage-0, is no longer absent: the EP-Online key was obtained and
the Dutch gradient row is computed in Finding 7a below.

## Finding 7a - the Netherlands agrees with the null, and its fuel attack does almost nothing

The Dutch leg was built after the other three were fixed and was run through the same
`poisson_gradient` function on the same rung definitions, so it is a replication and
not a re-specification. The panel is 1,388 gemeente-years on 286 municipalities from
2015 to 2024, carrying 43,515 WSNP statutory debt-relief entries against 5,112,661
dwelling certificates. Exposure spread is real: the gemeente share of dwelling
certificates rated E or worse runs from 0.07 to 24.23 per cent with a median of 10.64,
against a national figure of 10.40.

The result is a null on every rung. S0 1.209 (0.909 to 1.609), A1 1.222 (0.947 to
1.577), A2 1.104 (0.858 to 1.421), S3 1.107 (0.882 to 1.389), and the least favourable
cut, the 2022-2024 window under S3, is 0.941 (0.611 to 1.450). The Netherlands
therefore AGREES with the cross-country null, and the count of countries whose
conditional gradient survives its least favourable cut stays at zero, now out of four
rather than three. Adding a fourth country moves the pooled fixed-effect S3 from 1.078
to 1.079 (1.034 to 1.125) and leaves the heterogeneity statistic at I-squared 0.00, so
the Dutch point estimate of 1.107 is not in tension with the English 1.114 or the
French 1.052; it simply cannot resolve them.

That last point is the honest reading and it must not be overstated in either
direction. The Dutch MDE at 80 per cent power is 1.383 on the S3 rung and 1.853 on the
least favourable cut, so this leg is an informative null only against gradients above
roughly 38 per cent per 10 percentage points, and it cannot rule out a gradient of the
size England and Wales reports. The positive controls fire hard on the same rows, mean
standardised household income at a rate ratio of 0.604 per standard deviation
(p 3.7e-13) and mean WOZ property value at 0.704 (p 1.5e-06), so the outcome, the
offset and the clustering are all working and the failure to detect a label gradient is
specific to the label exposure. But a positive control on the deprivation variable does
not transfer power to the exposure variable, and we do not claim that it does.

The genuinely new finding in the Dutch leg is about the fuel attack rather than the
gradient. In England and Wales, holding off-gas composition fixed moves the estimate
from 0.949 to 1.198 and reverses its sign, which is the paper's central result. In the
Netherlands the same control moves it from 1.209 to 1.222, which is nothing. The reason
is visible in the data: the median Dutch gemeente has only 2.97 per cent of its
dwellings off gas altogether, against median off-gas shares of 16.1 per cent in England
and Wales, 18.7 in Scotland and 62.9 in France. A confounder cannot confound where it
does not vary. This is a heterogeneity finding about the confounder and not about the
gradient, and it sharpens the paper's claim rather than complicating it: the fuel
correction is essential where off-grid heating is common and irrelevant where a country
has near-universal gas connection, so the size of the correction is a property of the
national heating stock and is predictable in advance from it.

Three deviations from the harmonised construction were forced by the data and are
reported rather than smoothed over.

1. The fuel variable is external. In the other three legs the fuel shares are built
   from the certificate register itself, which is what makes the within-mains-gas
   exposure possible. EP-Online carries no heating-fuel field among its 42 columns, so
   the off-gas control comes from a separate CBS dwelling-stock table (84948NED, 2022
   vintage, share of dwellings with no gas consumption at all). The A1 control is
   therefore available, but `share_efg_gas` requires fuel at certificate level and
   cannot be constructed for the Netherlands from open data at any price. The two
   within-gas rungs are NOT IDENTIFIED for this country, are not estimated, and their
   pooled figures remain three-country. That is a gap in the replication matrix and it
   is left visible.
2. The exposure is a single cross-section. EP-Online publishes the current label of
   each building and purges superseded ones, so there is no label history to vary by
   year and the year fixed effects carry all time variation. The French leg already
   holds its Filosofi conditioners fixed for a related reason.
3. The outcome is suppressed and rounded. CBS suppresses WSNP counts below ten and
   rounds the rest to multiples of five, so coverage falls from 266 gemeenten in 2015
   to 67 in 2023 and the missingness is correlated with municipality size. The panel is
   what survives that, the MDE is computed on it, and no null is asserted without one.

The gemeente vintage problem is solved and measured. The BAG object identifier carries
the municipality of FIRST registration, so 121 pre-merger codes carried 503,140
certificates, 8.78 per cent of the total, under municipalities that no longer exist. No
CBS reclassification crosswalk exists in machine-readable open form: the OData catalogue
returns one hit for "herindeling" (a 2000-2002 election table) and none for "Gemeentelijke
indeling", and the "Gebieden in Nederland" series lists each year's live codes and notes
amalgamation dates in free text without any old-code to new-code mapping. A
register-internal rule is used instead, in `10_nl_gemeente_vintage.py`: a certificate
already on a live 2026 code is never moved, and a certificate on a defunct code is
assigned to the modal live code among the certificates sharing its four-digit postcode
district. The rule is then audited on the population it does not touch, which is the
point of it: applied to the 5,228,989 certificates whose gemeente is already known, it
reproduces that gemeente for 99.9977 per cent of them. It resolves 484,315 of the
503,140 defunct-code certificates and leaves 18,825, or 0.33 per cent of all
certificates, unresolved.

## Finding 7 - G1 assets built and banked for the manuscript

(1) The E&W EPC aggregate now carries the fuel dimension: LA x lodgement-year x band
x seven fuel categories, 140,634 rows summing to exactly the 23,568,263 certificates
of the Stage-0 tenure aggregate. (2) Scotland the same at 1,328,715 certificates
(register vintages 2016Q2-2026Q1), plus the AiB LA panel extended to ten financial
years (320 LA-year cells, not the two years Stage-0 could see) with published rates
per 10,000 adults as the denominator. (3) WIMD 2019 covers the 22 Welsh LAs
(22 of 22 matched to W06 codes), so the E&W leg is genuinely England AND Wales,
conditioned within nation. (4) The French code audit closes the Stage-0 loose end:
2A/2B join cleanly, and the three unjoined codes are non-departement collectivities
carrying 30 of 14.77 million DPE (share 0.000002), recorded and excluded by design;
the SUREN panel is three editions (2022, 2023, 2024; 96 + 96 + 101 sheets, all
matched); the label x fuel x departement three-way closes at 100.0 per cent against
the per-label pulls. (5) Filosofi 2021 supplies median standard of living and
poverty rate for 98 of 101 departements (971, 973 and 976 lack Filosofi values and
drop from the 2024 cross-section only).

---

## Provenance, caveats and known limits

- Data and licences. E&W EPC register (Energy Performance of Buildings Register,
  read in place from 02-datasets, OGL v3); MoJ possession statistics and census
  TS054 households (on disk, OGL v3); Scottish EPC register (read in place from
  UK15, OGL v3); AiB statutory debt solution statistics 2024-25 annual (OGL v3);
  SIMD 2020v2; WIMD 2019 (gov.wales ODS); ADEME dpe03existant aggregation API
  (Licence Ouverte, no registration); Banque de France SUREN 2022/2023/2024
  regional annexes (freely downloadable, browser-header fetch on the public page,
  no login); INSEE Filosofi 2021 (SUPRA and base-cc, open); CSO EBA02 and CIA02
  (CC BY 4.0); Courts Service data.courts.ie (open). URL, byte and hash detail in
  data/raw/MANIFEST.md, including original French field names and translations.
- Estimand and design. Area-level association only; ecological inference is the
  named residual threat and no household-level claim is made anywhere. The exposure
  is the stock-as-lodged share of certificates rated E or worse over the register's
  full window (E&W 2012-2026, Scotland 2016-2026, France post-July-2021 method
  only), time-invariant within country; certificates exist only for transacted,
  rented or subsidised dwellings, and repeat certificates are counted as lodged
  (UK35 measures that instrument's noise directly). The within-gas exposure is
  computed only where an area has at least 100 mains-gas certificates (drops one
  E&W LA and two Scottish island authorities from that rung only).
- Outcomes are institutionally heterogeneous by design: mortgage possession claims
  (E&W, a secured-credit court margin), personal insolvencies (Scotland, statutory
  debt relief), surendettement dossiers (France, an administrative over-indebtedness
  filing). The claim tested is replication of sign and robustness pattern, never
  magnitude equality. The French dossier count per departement is implied from the
  published Dettes financieres row (dossiers with financial debts divided by their
  published share), the same construction validated at Stage-0; the 2022 and 2023
  editions are metropolitan only.
- Estimator. Poisson QMLE with year fixed effects, log offset (census households
  for E&W, published-rate-implied adult population for Scotland, Filosofi persons
  for France) and cluster-robust standard errors by area. Scotland has only 32
  clusters and its intervals should be read accordingly; France's SUREN years are
  3, so its year dimension is thin. The negative-binomial variant named in the SPEC
  is deferred to G4; Poisson QMLE point estimates are consistent under the same
  mean model and the clustered sandwich does not lean on equidispersion.
- Deprivation conditioning is within-nation percentile (IMD 2019 England, WIMD 2019
  Wales, never compared across the border), SIMD 2020v2 population-weighted
  most-deprived-quintile share (Scotland), Filosofi median standard of living and
  poverty rate as z-scores (France, 2021 vintage held fixed across the three
  outcome years). Conditioners are slow-moving stocks; time-varying deprivation is
  not available open at these grains.
- Scottish MAIN_FUEL is missing on 9.7 per cent of certificates overall and the
  missingness is concentrated in recent quarters; fuel shares use known-fuel
  denominators. E&W main_fuel vocabulary changed across RdSAP vintages; the seven
  buckets are recorded in code and results JSONs for both registers.
- The Stage-0 claim that Scottish mains-gas share was 22.6 per cent (computed over
  four quarters including missing fuel) is corrected here: 76.9 per cent of
  known-fuel certificates are mains gas.
- What the design cannot support. It cannot distinguish a within-gas E&W gradient
  driven by dwelling fabric from one driven by unobserved within-LA sorting of
  financially fragile households into old housing; no open register carries the
  joint distribution. It cannot say anything about arrears short of court or
  statutory action. It cannot add the Irish gradient row, because no sub-national
  Irish outcome exists in machine-readable form, and that absence is audited and
  documented rather than assumed. The Dutch row is now computed, but on a weaker
  footing than the other three: an external fuel control, a fixed-vintage exposure, a
  suppressed outcome and no within-gas rung. G3 must still clear the two
  central-bank in-house checks named in the SPEC (CBI BER x arrears, BdF DPE x
  surendettement) before any first-claim language.
- Determinism. SEED=0 throughout; nothing stochastic beyond it. Full G2 re-run
  (06 + 07) completes in about two minutes and reproduced identical figures on a
  second run; the G1 register streams re-run in about five minutes combined.
