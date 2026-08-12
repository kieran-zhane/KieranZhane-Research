# UK36 RESULTS - The Gradient and Its Specification Envelope (G1 + G2 + envelope)

Revised 2026-08-12 after the v2 adversarial run (`attacks/V2-RUN.md`) and the
envelope measurement (`attacks/ENVELOPE-CHECK.md`). Several findings recorded in
the previous revision of this file were WITHDRAWN at that point and are marked as
such in place rather than silently deleted; `attacks/WITHDRAWN.txt` is the list.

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
`11_nl_g2_leg.py` (the Dutch leg run through the same estimator), and
`code/v2/12_envelope.py` (the derived specification space and the envelope).
Machine outputs: `results/g1_scotland.json`, `results/g1_wales.json`,
`results/g1_france.json`, `results/g1_ireland.json`, `results/headline.json`,
`results/attack.json`, `results/nl_ep_online_labels.json`,
`results/nl_cbs_fetch.json`, `results/nl_gemeente_vintage.json`,
`results/nl_g2_leg.json`, `code/v2/_envelope.json`. Estimator shared by every rung
and every envelope cell: `code/g2_common.py`.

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
rung definitions, and the deviations it forces are set out in Finding 6.

---

## The statistic named before the attack

The abstract-carrying statistic, fixed in `code/06_g2_panels_headline.py` before any
control was added: the area-level label x distress gradient, the severe-distress
rate ratio per +10 percentage points of area share of certificates rated E or worse,
estimated by Poisson quasi-maximum likelihood with a log link, year fixed effects, a
log population or household offset and standard errors clustered by area; one number
per country. The pre-specified attack order: heating-fuel and off-grid composition
first (the UK-12 killer), deprivation and income conditioning second.

WITHDRAWN at this point in the previous revision: the cross-country meta-analytic
pool, fixed effect and random effects, at every rung, together with every I-squared
computed across the four legs. Four institutionally different outcomes have no
common estimand, and inverse-variance weights make a homogeneity statistic across
them an algebraic consequence of the least precise leg's imprecision. No pooled
figure is reported in the manuscript or in this file.

## Finding 1 (headline) - the ladder, read row by row

Unconditionally there is NO positive label x distress gradient in any of the four
countries. The named statistic at the year-fixed-effects-only rung is 0.949 (95 per
cent CI 0.866 to 1.041) in England and Wales, 0.910 (0.817 to 1.015) in Scotland,
1.031 (0.940 to 1.130) in France and 1.209 (0.909 to 1.609) in the Netherlands.
Areas full of E-to-G-rated homes do not have more possessions, insolvencies,
over-indebtedness filings or statutory debt-restructuring entries.

The attack was then run, fuel first, exactly as pre-specified:

| rung (same rows per country throughout) | E&W | Scotland | France | Netherlands |
|---|---:|---:|---:|---:|
| S0 year FE only | 0.949 [0.87, 1.04] | 0.910 [0.82, 1.01] | 1.031 [0.94, 1.13] | 1.209 [0.91, 1.61] |
| A1 + off-gas share (fuel attack) | 1.198 [1.09, 1.32] | 0.984 [0.78, 1.24] | 1.020 [0.93, 1.12] | 1.222 [0.95, 1.58] |
| A2 + deprivation only | 0.964 [0.90, 1.04] | 0.958 [0.82, 1.12] | 1.066 [1.01, 1.13] | 1.104 [0.86, 1.42] |
| S3 both confounds (the conditional gradient) | 1.114 [1.04, 1.19] | 1.118 [0.81, 1.54] | 1.052 [0.99, 1.11] | 1.107 [0.88, 1.39] |
| within-mains-gas exposure (gas subsample) | 1.481 [1.37, 1.60] | 0.604 [0.43, 0.84] | 1.044 [0.93, 1.18] | not identified |
| within-gas + both confounds | 1.211 [1.13, 1.30] | 0.674 [0.45, 1.01] | 1.076 [1.01, 1.14] | not identified |

The two within-gas rungs are three-country rows throughout, because they require
heating fuel AT CERTIFICATE LEVEL and EP-Online publishes no fuel field of any kind.

Attack outcome as recorded: the pre-specified fuel attack did not merely dent the
England and Wales headline, it reversed its sign, from 0.949 to 1.198. The
conditional gradient has an interval excluding one in England and Wales alone
(1.114, 1.041 to 1.192, MDE 1.102). Scotland is null with an MDE of 1.575, France
null at 1.052 (0.994 to 1.113) with an MDE of 1.084, the Netherlands null at 1.107
(0.882 to 1.389) with an MDE of 1.383.

WITHDRAWN here in the previous revision: the four per-country hand-chosen worst
cases printed as a table of least favourable values, and the sentence built on them.
The envelope in Finding 8 replaces both. Also withdrawn: any reading of the form
"the association replicates in one jurisdiction of four", which Finding 7 shows to be
a statement about cluster counts.

## Finding 2 - the two confounds do not behave alike in this exposure

The two confound layers move the coefficient by very different amounts. In England
and Wales the deprivation-only rung leaves the gradient at 0.964 (null) while the
fuel-only rung moves it to 1.198. Off-grid areas (median off-gas certificate share
16.1 per cent in E&W, 18.7 per cent in Scotland, 62.9 per cent in France, 2.97 per
cent in the median Dutch gemeente) have poor labels and low measured distress; they
are rural, owner-occupied and older-householder areas. Any study that conditions on
deprivation but not on fuel mix, which is the default specification in this
literature, would have reported 0.964 on this register where conditioning on both
returns 1.114. The three island authorities with no mains-gas stock at all (Orkney,
Shetland, the Western Isles) are kept in the main samples by construction; requiring
the gas-stratum exposure would have silently dropped exactly the areas that carry
the confound.

WITHDRAWN here in the previous revision: the attribution of that movement to heating
fuel specifically, as against rurality, tenure or dwelling age. Attack A2 was built
to test it and failed its CONTROL-FALSE on both passes, so the register's own rule
drops the claim. What stands is the movement, which is a property of the
specification, not the attribution. One premise of the second ADVERSARY pass was
also wrong and is recorded rather than adopted: the E&W mains-gas share is not an
exact affine transform of the off-gas share, because unknown fuel carries 1.63 per
cent of certificates on average, and their correlation is -0.916 rather than -1.

## Finding 3 - the within-fuel estimate differs in sign between neighbouring markets

The cleanest version of the claim, the gradient among mains-gas-heated dwellings
only (same fuel, same meter, label variation driven by fabric): England and Wales
1.481 (1.370 to 1.600), Scotland 0.604 (0.432 to 0.843), France 1.044 (0.926 to
1.177). The English and Scottish intervals lie on opposite sides of one and do not
overlap. The Scottish reversal is not two councils: a 30 single-drop and 435
pair-drop sweep over the within-gas conditional rung never lifts the estimate to
one, the maximum over all pair drops being 0.7008. Aberdeen City and Aberdeenshire,
the councils named as the suspect pair, rank twelfth and thirteenth of thirty on the
within-gas E-or-worse share, against a peak of 0.266 in Na h-Eileanan Siar and
0.058 in Aberdeen City.

WITHDRAWN here in the previous revision: the interpretive sentence about what the
England and Wales within-gas estimate is or is not measuring. It is an
interpretation and it now sits, labelled as one, in the manuscript's discussion.

## Finding 4 (RQ3) - the two energy-price windows

The E&W conditional gradient is 1.175 (1.100 to 1.255) before 2022 and 1.024 (0.944
to 1.110) in 2022-2025, when energy bills were at their maximum. If label-linked
bill exposure drove household credit distress, 2022-2025 is when the association
should have been largest; it is smaller. The Scottish split is not reported as a
contrast: both halves are null with MDEs above 1.56, so it carries no information.

WITHDRAWN here in the previous revision: every phrasing in which the crisis acts on
the gradient. A window contrast in a court-margin outcome can be produced by
throughput alone, the 2020-2021 moratorium and the 2023 Mortgage Charter both being
in the window, and attack A5 could not separate a steepening from a level (its
CONTROL-TRUE returned OVERTURNED). The two windows are reported; the agency is not.

## Finding 5 - positive controls

On the same rows with the same estimator: E&W possession claims rise 2.04-fold from
the least to the most deprived end of the IMD/WIMD percentile (coefficient 0.712,
standard error 0.051, p 3e-44); French dossiers fall 12.2 per cent per standard
deviation of departement median income (coefficient -0.129, p 1e-05) and rise 8.0
per cent per standard deviation of poverty alone (p 0.044); Dutch entries fall to
0.604 per standard deviation of mean standardised household income (p 3.7e-13) and
0.704 per standard deviation of mean WOZ value (p 1.5e-06). Three of four legs have
a working positive control.

Scotland does not. The coefficient on the SIMD most-deprived-quintile share is
+0.599 (rate ratio 1.82 per unit share) with p 0.13 on 32 clusters. That is not a
fired control, and the previous revision's reading of it as one is WITHDRAWN: no
Scottish null is licensed anywhere on its strength. The Scottish rows stand as
unpowered rows. The comparison of the French income and poverty coefficients against
each other is WITHDRAWN for the same class of reason: the two are near-collinear at
departement grain and the design cannot orthogonalise them.

## Finding 6 - the Dutch leg, and the Irish leg this paper does not build

The Dutch panel is 1,388 gemeente-years on 286 municipalities from 2015 to 2024,
carrying 43,515 WSNP entries against 5,112,661 dwelling certificates. Exposure
spread is real: the gemeente share of dwelling certificates rated E or worse runs
from 0.07 to 24.23 per cent with a median of 10.64, against a national 10.40. The
result is null on every rung: S0 1.209 (0.909 to 1.609), A1 1.222 (0.947 to 1.577),
A2 1.104 (0.858 to 1.421), S3 1.107 (0.882 to 1.389). Its MDE is 1.383 at S3, so it
resolves only gradients above roughly 38 per cent per 10 percentage points.

WITHDRAWN here in the previous revision: the reading in which the Dutch leg agrees
with, or is not in tension with, anything. A leg with that MDE can neither confirm
nor contradict an England and Wales estimate of 1.114, and saying it agrees was a
claim its precision cannot support. Also withdrawn: the reading in which the size of
the fuel correction tracks the national heating stock. Four countries cannot carry a
dose-response and these four do not: France has the highest median off-gas share and
among the smallest movements.

Three deviations from the harmonised construction were forced by the data.

1. The fuel variable is external. EP-Online carries no heating-fuel field among its
   42 columns, so the off-gas control comes from a separate CBS dwelling-stock table
   (84948NED, 2022 vintage). The A1 control is available, but `share_efg_gas`
   requires fuel at certificate level and cannot be constructed for the Netherlands
   from open data at any price, so the two within-gas rungs are NOT IDENTIFIED and
   are not estimated.
2. The exposure is a single cross-section. EP-Online publishes the current label of
   each building and purges superseded ones, so the year fixed effects carry all
   time variation.
3. The outcome is suppressed and rounded. CBS suppresses WSNP counts below ten and
   rounds the rest to multiples of five, so coverage falls from 266 gemeenten in
   2015 to 67 in 2023 and the missingness correlates with municipality size.

The gemeente vintage problem is handled and its handling is now a specification
coordinate rather than a validated rule. The BAG object identifier carries the
municipality of FIRST registration, so 121 pre-merger codes carried 503,140
certificates, 8.78 per cent of the total, under municipalities that no longer exist,
and no CBS reclassification crosswalk exists in machine-readable open form. The
register-internal rule in `10_nl_gemeente_vintage.py` never moves a certificate
already on a live 2026 code and assigns a certificate on a defunct code to the modal
live code among the certificates sharing its four-digit postcode district. It
resolves 484,315 of the 503,140 defunct-code certificates and leaves 18,825, or 0.33
per cent of all certificates, unresolved.

WITHDRAWN here in the previous revision: the reproduction-rate audit of that rule,
computed on the certificates the rule never touches. Dutch PC4 districts nest inside
municipalities almost everywhere and each audited certificate votes for its own
answer, so the statistic measures the nesting of the geography rather than the
fitness of the rule. What replaces it is a coordinate of the derived space: the
live-codes-only exposure, which drops every defunct-code certificate rather than
reassigning it, is one level of the window and subset dimension in Finding 8, and
attack A7 refit the Dutch S3 rung three ways with a maximum absolute log difference
of 0.0332 against a threshold of 0.0953.

Ireland: the data.courts.ie machine-readable annual-report datasets were downloaded
and audited; the schema is jurisdiction x area of law x category with NO county or
court-office dimension (Circuit Court civil possession 2024: 1,064 incoming, 299
resolved, national only), and CBI arrears are national quarterly (3.13 per cent PDH
over-90-day at 2025Q4). A programmatic enumeration of the whole CSO PxStat
catalogue, 12,908 cubes plus 18 courts files and two injected decoys, then found
what the single-file search had missed: CSO HSQ13, "Local Authority Loan Arrears",
carries a Local Authority dimension, and four HFCS debt cubes carry a Region
dimension. Neither decoy was flagged, so the conjunction test is intact.

WITHDRAWN here in the previous revision: the claim that no sub-national
machine-readable Irish distress outcome exists. It does. An Irish leg is buildable
and is named as the next extension; it is not built here because HSQ13 covers local
authority loans rather than the commercial mortgage book the other four outcomes
describe, and because adding a fifth leg after the specification space was derived
would put a jurisdiction into the envelope the pre-specification never contained.

## Finding 7 - the count of jurisdictions is largely a count of clusters

Resampling on the England and Wales panel, 1,000 draws at SEED=0, drawing k local
authorities without replacement from the 312 and refitting the conditional rung:
the 95 per cent cluster-robust interval lies entirely above one in 19.2 per cent of
draws at k=32 (the Scottish cluster count), 40.0 per cent at k=98 (the French) and
99.5 per cent at k=286 (the Dutch). A panel that genuinely carries the England and
Wales gradient therefore fails to resolve it four times in five at the Scottish
cluster count.

The same exercise measured an estimator property worth recording: on synthetic
panels generated with no gradient at all, the procedure returns an interval
excluding one in 13.4 per cent of 32-cluster draws against a nominal 5 per cent, so
cluster-robust inference over-rejects at that cluster count on this panel.

A second design check removes every between-area comparison for England and Wales. A
cumulative exposure built from the LA x lodgement-year aggregate joins the sample at
a rate of 1.000000 with 0 unmatched areas; its between-area SD of area means is
0.0631 against a mean within-area SD of 0.0232, a ratio of 0.3668, so within-area
identification exists. With year fixed effects the cumulative exposure returns
1.1212 (1.0639 to 1.1816); adding local authority fixed effects returns 1.2999
(1.1607 to 1.4558); the published time-invariant exposure with year fixed effects
returns 1.1123 (1.0401 to 1.1895) under the same transcription of the estimator.
Removing every between-area comparison leaves the association larger, not smaller.

## Finding 8 (the envelope) - the gradient over its whole derived specification space

`code/v2/12_envelope.py` derives the specification space from the pipeline's own
source with `_shared-tools/candidate_space.py` and evaluates the statistic on every
admissible cell. Five dimensions: jurisdiction (4), ladder rung (7), outcome window
and subset (6), conditioner set (9), base control (2). Full product 3,024
combinations; eight exclusion rules, each with a closed-vocabulary kind and a
written reason, leave 194 admissible; 189 are computable, the five that are not
being gas-restricted samples below the estimator's minimum size under a single-year
window. The four published S3 estimates reproduce exactly at their own cells
(1.1140, 1.1176, 1.0519, 1.1068), which is the check that licenses the rest.

| view | minimum | maximum | winning cells |
|---|---:|---:|---|
| whole derived product, 189 cells | 0.5994 | 1.5718 | min: Scotland, within-gas exposure, 2022 onwards, mean deprivation rank; max: E&W, within-gas exposure, before 2022, deprivation percentile, no nation indicator |
| England and Wales, 63 cells | 0.9014 | 1.5718 | min: gas-restricted sample with the all-fuel exposure, 2022 onwards, nation indicator in |
| Scotland, 47 cells | 0.5994 | 1.2036 | max: both confound layers, 2024 alone, mean deprivation rank |
| France, 39 cells | 0.9982 | 1.0764 | min: within-gas with both confounds, 2024 edition alone, poverty rate alone |
| Netherlands, 40 cells | 0.8910 | 1.3112 | max: year fixed effects alone, 2024 alone, income alone |

A one-at-a-time star through the paper's own base cell reaches 24 of the 194
admissible cells and 11 of the 189 computable ones, 5.8 per cent, and would have
reported 0.9494 to 1.4805. Both true extremes lie outside it: the minimum by 0.3500
and the maximum by 0.0912. The four hand-chosen worst cases the previous revision
printed (1.024, 0.674, 1.047, 0.941) are each above their jurisdiction's true
minimum, by 0.1221, 0.0750, 0.0491 and 0.0503 respectively.

Over the space, the interval excludes one in 28 of the 63 England and Wales cells
and lies entirely below one in 12; in 0 of 47 Scottish cells and below one in 10; in
8 of 39 French cells; and in 0 of 40 Dutch cells.

## Finding 9 - G1 assets built and banked for the manuscript

(1) The E&W EPC aggregate carries the fuel dimension: LA x lodgement-year x band
x seven fuel categories, 140,634 rows summing to exactly the 23,568,263 certificates
of the Stage-0 tenure aggregate. (2) Scotland the same at 1,328,715 certificates
(register vintages 2016Q2-2026Q1), plus the AiB LA panel extended to ten financial
years (320 LA-year cells) with published rates per 10,000 adults as the denominator.
(3) WIMD 2019 covers the 22 Welsh LAs (22 of 22 matched to W06 codes), so the E&W
leg is genuinely England AND Wales, conditioned within nation. (4) The French code
audit closes the Stage-0 loose end: 2A/2B join cleanly, and the three unjoined codes
are non-departement collectivities carrying 27 of 14.77 million DPE (share
0.000002), recorded and excluded by design; the SUREN panel is three editions (2022,
2023, 2024; 96 + 96 + 101 sheets, all matched); the label x fuel x departement
three-way closes at 100.0 per cent against the per-label pulls. (5) Filosofi 2021
supplies median standard of living and poverty rate for 98 of 101 departements (971,
973 and 976 lack Filosofi values and drop from the 2024 cross-section only).

---

## Provenance, caveats and known limits

- Data and licences. E&W EPC register (Energy Performance of Buildings Register,
  read in place from 02-datasets, OGL v3); MoJ possession statistics and census
  TS054 households (on disk, OGL v3); Scottish EPC register (read in place from
  UK15, OGL v3); AiB statutory debt solution statistics 2024-25 annual (OGL v3);
  SIMD 2020v2; WIMD 2019 (gov.wales ODS); ADEME dpe03existant aggregation API
  (Licence Ouverte, no registration); Banque de France SUREN 2022/2023/2024
  regional annexes (freely downloadable, browser-header fetch on the public page,
  no login); INSEE Filosofi 2021 (SUPRA and base-cc, open); CSO EBA02, CIA02 and
  HSQ13 (CC BY 4.0); Courts Service data.courts.ie (open); RVO EP-Online complete
  file (free personal key, no open licence, never redistributed); CBS 84924NED,
  70072ned and 84948NED (CC BY 4.0). URL, byte and hash detail in
  data/raw/MANIFEST.md, including original French field names and translations.
- Estimand and design. Area-level association only; ecological inference is the
  named residual threat and no household-level claim is made anywhere. The exposure
  is the stock-as-lodged share of certificates rated E or worse over the register's
  full window (E&W 2012-2026, Scotland 2016-2026, France post-July-2021 method
  only), time-invariant within country except in the Finding 7 design check;
  certificates exist only for transacted, rented or subsidised dwellings, and repeat
  certificates are counted as lodged (UK35 measures that instrument's noise
  directly). The within-gas exposure is computed only where an area has at least 100
  mains-gas certificates (drops one E&W LA and two Scottish island authorities from
  that rung only).
- Outcomes are institutionally heterogeneous by design: mortgage possession claims
  (E&W, a secured-credit court margin), personal insolvencies (Scotland, statutory
  debt relief), surendettement dossiers (France, an administrative over-indebtedness
  filing), WSNP entries (Netherlands, statutory debt restructuring). The claim
  tested is replication of sign and robustness pattern, never magnitude equality,
  and no average across them is computed. The French dossier count per departement
  is implied from the published Dettes financieres row (dossiers with financial
  debts divided by their published share), the same construction validated at
  Stage-0; the 2022 and 2023 editions are metropolitan only.
- Estimator. Poisson QMLE with year fixed effects, log offset (census households
  for E&W, published-rate-implied adult population for Scotland, Filosofi persons
  for France, private households for the Netherlands) and cluster-robust standard
  errors by area. Scotland has only 32 clusters, cluster-robust inference
  over-rejects at that count on this panel (13.4 per cent against a nominal 5), and
  its intervals should be read accordingly; France's SUREN years are 3, so its year
  dimension is thin. The negative-binomial variant named in the SPEC is deferred;
  Poisson QMLE point estimates are consistent under the same mean model and the
  clustered sandwich does not lean on equidispersion.
- Deprivation conditioning is within-nation percentile (IMD 2019 England, WIMD 2019
  Wales, never compared across the border), SIMD 2020v2 population-weighted
  most-deprived-quintile share (Scotland), Filosofi median standard of living and
  poverty rate as z-scores (France, 2021 vintage held fixed across the three
  outcome years), CBS mean standardised household income and mean WOZ value as
  z-scores (Netherlands). Conditioners are slow-moving stocks; time-varying
  deprivation is not available open at these grains. Which conditioner enters is a
  coordinate of the derived space in Finding 8, not a fixed convention.
- Scottish MAIN_FUEL is missing on 9.7 per cent of certificates overall and the
  missingness is concentrated in recent quarters; fuel shares use known-fuel
  denominators. E&W main_fuel vocabulary changed across RdSAP vintages; the seven
  buckets are recorded in code and results JSONs for both registers.
- The Stage-0 claim that Scottish mains-gas share was 22.6 per cent (computed over
  four quarters including missing fuel) is corrected here: 76.9 per cent of
  known-fuel certificates are mains gas.
- What the envelope cannot see. It is a lower bound on the true specification
  space: it parses the two analysis scripts only, so a convention fixed in a
  register-build script, changed by editing a file between runs, or realised by
  mutating state is invisible to it; continuous parameters such as the 100-certificate
  gas floor are enumerated only at the values the code names; and three of its five
  dimensions are runtime-derived from the pipeline's own output files. All of this
  is printed in `code/v2/envelope.log` under limitations L1 to L6.
- What the design cannot support. It cannot distinguish a within-gas E&W association
  driven by dwelling fabric from one driven by unobserved within-LA sorting of
  financially fragile households into old housing; no open register carries the
  joint distribution. It cannot separate heating fuel from rurality, tenure and
  dwelling age. It cannot say anything about arrears short of court or statutory
  action. The Dutch row rests on an external fuel control, a fixed-vintage exposure,
  a suppressed outcome and no within-gas rung. G3 must still clear the two
  central-bank in-house checks named in the SPEC (CBI BER x arrears, BdF DPE x
  surendettement) before any first-claim language.
- Determinism. SEED=0 throughout; nothing stochastic beyond it. Full G2 re-run
  (06 + 07) completes in about two minutes and reproduced identical figures on a
  second run; the G1 register streams re-run in about five minutes combined; the
  envelope enumeration re-fits 189 cells in under two minutes.
