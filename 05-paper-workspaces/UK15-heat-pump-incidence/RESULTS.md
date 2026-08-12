# UK-15 RESULTS - heat pump diffusion and Boiler Upgrade Scheme incidence (G2)

All numbers below are computed by the scripts in `code/` against the real files, with
SEED=0 throughout and no sampling anywhere in the pipeline. Sources: the England and
Wales domestic EPC register (`certificates-2012.csv` .. `certificates-2026.csv`,
23,568,263 certificates, streamed in 132s by `01_extract_epc.py`), the Scottish
domestic register (40 quarterly extracts, 1,500,351 certificates), DESNZ Boiler Upgrade
Scheme official statistics (May 2026 edition), IMD 2019 File 7, ONSPD February 2026,
DESNZ fuel poverty sub-regional 2024 (LSOA household counts) and Land Registry Price
Paid 2019-2026 (5,989,395 arms-length sales). Machine-readable outputs:
`results/headline.json`, `results/attack.json`, `results/supporting.json` and
`results/redteam_fixes.json`. The last of these holds the recomputation behind the
Red-team corrections section at the end of this file, which is where two claims are
withdrawn and seven numbers are tied back to their artefacts.

Analysis universe for the incidence measurement: England, 32,844 LSOAs, 24,845,794
households, BUS window 2022-05-23 to 2026-03-31. 82,691 retrofit heat-pump lodgements
in the window deduplicate to 75,393 properties in England and Wales, of which 69,259
fall in the English analysis frame (postcode to LSOA join rate 99.88 per cent).

---

## The statistic named to carry the abstract, and what happened to it

Named before computation, per the Stage-0 gate: the BUS-era incidence index, that is
the household-weighted concentration index of observed heat-pump adoption across LSOAs
ranked by deprivation (C_IMD) and by property value (C_value). Because the grant is a
flat per-installation payment, the concentration index of adoption is identically the
concentration index of scheme spending, whatever the grant level; no spending total is
needed and none is reported.

Measured value: C_IMD = +0.0173 (95 per cent bootstrap interval -0.0005 to +0.0357),
C_value = +0.1596 (+0.1377 to +0.1781). The value interval quoted is the wider of the
two the pipeline produced; the Red-team corrections section below explains why there
are two and withdraws the earlier explanation.

Attack outcome: OVERTURNED. Neither index survives as a distributional statement.
C_IMD is a cancellation of two large opposed components and moves from -0.124 to +0.124
between tenures and from -0.0683 to +0.1531 across the 180 enumerated specifications of the same
quantity. C_value loses nine tenths of its magnitude once the gas grid and rurality are
conditioned on (+0.0157, -0.0039 to +0.0350, not distinguishable from zero). The finding
is reported here and the pipeline stops; no repaired headline has been constructed.

---

## Finding 1 (the named headline) - the deprivation incidence index is null, and the null is not informative

Adoption rate per 1,000 households by IMD 2019 decile (1 = most deprived), BUS window,
England:

| IMD decile | LSOAs | households | adoptions | per 1,000 | 95% CI |
|---|---:|---:|---:|---:|---|
| 1 (most deprived) | 3,284 | 2,443,094 | 5,055 | 2.069 | 2.012 to 2.127 |
| 2 | 3,284 | 2,473,684 | 4,673 | 1.889 | 1.835 to 1.944 |
| 3 | 3,285 | 2,532,857 | 5,607 | 2.214 | 2.156 to 2.272 |
| 4 | 3,284 | 2,542,288 | 8,344 | 3.282 | 3.212 to 3.353 |
| 5 | 3,285 | 2,531,615 | 9,241 | 3.650 | 3.576 to 3.725 |
| 6 | 3,284 | 2,571,458 | 10,439 | 4.060 | 3.982 to 4.138 |
| 7 | 3,284 | 2,493,111 | 9,005 | 3.612 | 3.538 to 3.687 |
| 8 | 3,285 | 2,484,893 | 7,545 | 3.036 | 2.968 to 3.106 |
| 9 | 3,284 | 2,434,579 | 5,574 | 2.290 | 2.230 to 2.350 |
| 10 (least deprived) | 3,285 | 2,338,215 | 3,776 | 1.615 | 1.564 to 1.667 |

The profile is an inverted U with its peak in decile 6, not a gradient. The least
deprived decile adopts at 0.78 times the rate of the most deprived (0.748 to 0.814), and
52.5 per cent of adoptions fall in the less deprived half of England, which holds 49.6
per cent of households. The concentration index summarising this, C_IMD = +0.0173
(-0.0005 to +0.0357), is a null: at 69,259 adoptions over 32,844 LSOAs the bootstrap
standard error is 0.0091, so the design detects a true |C| of 0.0255 or larger with 80
per cent power at the 5 per cent level. Any deprivation gradient of that size or larger
is ruled out; anything smaller is not.

The null is nevertheless uninformative, for the reason Findings 2 and 3 give: a
rank-based summary index cannot represent a non-monotone profile, and this particular
zero is the arithmetic sum of components that are individually large.

## Finding 2 (attack A) - the numerator is lodgements from several programmes, and its composition drives the index

The detector fires on a certificate lodgement, not on an installation, and lodgement is
compulsory only on sale, on new letting and on some grant routes. Four tests.

Denominator swap. Holding the numerator fixed and changing what adoption is expressed
per:

| denominator | C_IMD | 95% CI |
|---|---:|---|
| households (dwelling stock) | +0.0173 | -0.0005 to +0.0357 |
| distinct EPC-covered UPRNs | +0.0673 | +0.0490 to +0.0865 |
| all BUS-window lodgements | +0.1145 | +0.0960 to +0.1334 |

The gap is the lodgement-propensity gradient itself, which is measurable and
pro-deprived: all BUS-window lodgements per household have C = -0.0884 (-0.0915 to
-0.0853) and EPC-covered stock per household C = -0.0455 (-0.0472 to -0.0438). Deprived
areas lodge more certificates per dwelling, so a household-denominated index of a
lodgement-detected event is dragged towards the deprived end by observability alone.
The direction of this bias is therefore known rather than assumed, and it works against
the null: relative to what actually gets certificated, heat pumps are distinctly
pro-affluent.

Numerator composition by tenure. The BUS-window heat-pump population splits into
populations with opposite gradients:

| tenure | properties | share | C_IMD | 95% CI | C_value |
|---|---:|---:|---:|---|---:|
| owner-occupied | 32,907 | 47.5% | +0.1235 | +0.1066 to +0.1398 | +0.2372 |
| social rented | 25,589 | 36.9% | -0.1243 | -0.1537 to -0.0916 | +0.0165 |
| private rented | 8,070 | 11.7% | -0.0117 | -0.0507 to +0.0274 | +0.2166 |

The aggregate zero is the sum of an owner-occupied component at +0.124 and a social
rented component at -0.124. Social landlord retrofit is 37 per cent of the numerator and
is not the same funding route as a household applying for a BUS voucher; 6,592 of the
window's heat-pump lodgements carry transaction type "ECO assessment", 1,826 "RHI
application" and 1,355 "grant scheme", so several programmes are visibly present in the
same stream. A concentration index computed over that mixture is not the incidence of
any one scheme.

Numerator variants from the prior certificate. Of the 69,259 English BUS-window
properties, 31,165 have a previous non-heat-pump certificate (an observed switch),
17,339 already showed a heat pump on their previous certificate, and 20,755 have no
earlier certificate at all:

| numerator | adoptions | C_IMD | 95% CI | C_value |
|---|---:|---:|---|---:|
| all detected | 69,259 | +0.0173 | -0.0005 to +0.0357 | +0.1596 |
| observed switchers only | 31,165 | -0.0108 | -0.0315 to +0.0097 | +0.0993 |
| excluding known prior heat pump | 51,920 | +0.0164 | -0.0020 to +0.0353 | +0.1449 |
| no prior certificate only | 20,755 | +0.0574 | +0.0303 to +0.0835 | +0.2134 |

Restricting to properties that demonstrably lodge certificates (the switchers) moves
C_IMD to the pro-deprived side of zero; restricting to properties new to the register
moves it to +0.057. The index is a function of which subpopulation is measured.

## Finding 3 (attack B) - the gas grid and rurality account for the value index in full

Heat pumps are installed where mains gas is absent. What the denominator needs is an
area-level measure over the whole dwelling stock, so mains-gas prevalence is measured
from the register itself as the share of an LSOA's 2012-2026 certificates whose main
fuel is mains gas. A second, independent LSOA measure built from the certificate
`mains_gas_flag` field (readable on 15,683,910 of 23,568,263 certificates) agrees with
it at r = 0.9684 and is carried through the standardisation below as a robustness
check. Adoption by household-weighted gas-prevalence quintile:

| gas quintile | adoptions | per 1,000 | C_IMD within | C_value within |
|---|---:|---:|---:|---:|
| 1 (least gas) | 43,260 | 8.706 | +0.0723 | +0.1510 |
| 2 | 11,591 | 2.333 | +0.0004 | +0.0419 |
| 3 | 6,993 | 1.407 | +0.0016 | -0.0212 |
| 4 | 4,964 | 0.999 | -0.0588 | -0.0129 |
| 5 (most gas) | 2,451 | 0.493 | -0.0027 | +0.0102 |

The adoption rate falls by a factor of 17.7 from the least to the most gas-connected
quintile. By ONS rural/urban class the ratio is 5.99 (rural 8.788 per 1,000 on 39,355
adoptions, urban 1.468 on 29,904); jointly, rural low-gas areas adopt at 15.966 per
1,000 against 0.487 in urban high-gas areas, a factor of 32.8.

Decomposing C_IMD by rural/urban gives a within component of -0.1316 and a between
residual of +0.1489: within both rural and urban England adoption is pro-deprived (rural
C = -0.1778, -0.2017 to -0.1537; urban C = -0.0708, -0.0981 to -0.0445), and the entire
positive aggregate is the between-group term produced by rural areas being both less
deprived and far more likely to adopt. The rural-by-gas decomposition gives the same
answer (within -0.0700, between +0.0873).

Indirect standardisation (Poisson, log household offset, concentration index of the
observed-to-expected ratio):

Each row names its covariates in full; the rows are alternatives, not a cumulative
sequence. k is the number of covariates in the Poisson model.

| covariates | k | C_IMD* | 95% CI | MDE (80%) |
|---|---:|---:|---|---:|
| none (raw) | 0 | +0.0173 | -0.0005 to +0.0357 | 0.0255 |
| gas share, rural share | 2 | -0.0190 | -0.0368 to +0.0005 | 0.0259 |
| gas share, gas share squared, rural share | 3 | -0.0199 | -0.0373 to -0.0003 | 0.0257 |
| gas flag share, rural share | 2 | -0.0168 | -0.0349 to +0.0029 | 0.0259 |
| gas share, gas share squared, rural share, flat share, mean floor area | 5 | -0.0236 | -0.0408 to -0.0043 | 0.0254 |

| covariates | k | C_value* | 95% CI | MDE (80%) |
|---|---:|---:|---|---:|
| none (raw) | 0 | +0.1596 | +0.1377 to +0.1781 | 0.0287 |
| gas share, rural share | 2 | +0.0157 | -0.0039 to +0.0350 | 0.0268 |
| gas flag share, rural share | 2 | +0.0105 | -0.0086 to +0.0293 | 0.0268 |
| gas share, gas share squared, rural share, flat share, mean floor area | 5 | +0.0318 | +0.0121 to +0.0506 | 0.0267 |

The value index, the one arm of the headline that was clearly non-zero, loses 80 per
cent of its magnitude on the least favourable cut (the five-covariate model, +0.0318)
and 90 to 93 per cent on the two-covariate cuts, where it also loses its significance,
on either gas measure. The deprivation index changes sign. The property-value gradient
in BUS-era heat-pump adoption is the gas grid, not wealth. Two covariates measured
entirely from open area data explain 43 per cent of the Poisson deviance in adoption
counts; the five-covariate model explains 45.2 per cent.

These intervals condition on a model fitted once and do not propagate coefficient
uncertainty. Refitting the model inside every bootstrap replicate narrows them by 2 to
28 per cent rather than widening them; see the Red-team corrections section.

The property-level evidence agrees. Of the 31,165 observed English switchers, 8,938
were on mains gas before the heat pump: 28.68 per cent of all switchers, or 28.79 per
cent of the 31,047 with a readable prior main fuel. The share is U-shaped in
deprivation: 65.25 per cent in decile 1 and 62.11 per cent in decile 10, against 14.42
per cent in decile 5. Adoption at the two ends of the deprivation
distribution is a different physical event (replacement of a mains gas boiler) from
adoption in the middle (replacement of oil, LPG, solid fuel or electric heating off the
gas grid), which is exactly why a single rank index over the whole distribution has no
stable meaning here.

External check on the same confound, done at property level so that it is like for like
with the official statistic. DESNZ table 1.5 classifies each redeeming property
individually and puts 48.83 per cent of BUS heat-pump redemptions in rural areas; the
EPC-detected English population is 57.94 per cent rural on the identical ONS
classification applied to each detected property's own postcode (56.82 per cent under
the superseded LSOA-majority rule, the two disagreeing on 1,466 of 69,259 properties).
Reweighting the detected adoptions to the official rural share, with weights of 0.8428
rural and 1.2166 urban, gives C_IMD = -0.0067 (-0.0247 to +0.0126) and C_value = +0.1323
(+0.1098 to +0.1514), so the detector's rural over-representation accounts for 17.1 per
cent of the raw value index before any conditioning.

## Finding 4 - the internal benchmark: the targeted scheme has the gradient the flat grant does not

All six indices below are computed on the identical frame with the identical machinery,
which is why they are comparable to each other in a way that citing an external
correlation would not be:

| population, England | events | C_IMD | 95% CI |
|---|---:|---:|---|
| ECO assessment lodgements, BUS window | 154,094 | -0.2484 | -0.2608 to -0.2374 |
| all lodgements, BUS window | 6,176,944 | -0.0884 | -0.0915 to -0.0853 |
| BUS-window retrofit heat pumps | 69,259 | +0.0173 | -0.0005 to +0.0357 |
| RHI-era retrofit heat pumps | 75,322 | +0.0746 | +0.0503 to +0.0990 |
| pre-RHI retrofit heat pumps | 10,773 | +0.1078 | +0.0747 to +0.1430 |
| BUS-window new-dwelling heat pumps | 85,743 | +0.1502 | +0.1267 to +0.1729 |

The obligation-funded scheme that is designed to target deprivation reaches C = -0.2484.
That is 14.4 times the aggregate BUS-window heat-pump index of +0.0173, but only 1.40
times the within-rural heat-pump index of -0.1778, 1.65 times the new-dwelling
heat-pump index of +0.1502 in the row above, 2.01 times the owner-occupied index of
+0.1235 and 2.30 times the pre-RHI index of +0.1078. The earlier claim that it is an
order of magnitude larger than anything measured for heat pumps is false and is
withdrawn.
Against that yardstick the relevant statement is not that the flat grant is regressive
but that it carries no deprivation signal in aggregate, in either direction, at a
resolution where a targeted instrument on the same data shows one clearly. It is not
that heat-pump adoption lacks gradients of comparable size: it has several, and they
cancel. The three heat-pump eras
also show a monotone drift towards the deprived end over time (+0.108 pre-RHI, +0.075
RHI, +0.017 BUS), and new-build heat pumps, which no household subsidy touches, are the
most pro-affluent series in the table.

## Finding 5 - the EPC install detector: both error bounds are large and they offset

Stage 0 recorded an EPC-to-BUS national ratio of 1.046 and warned it must never be read
as coverage. The table below reports 0.946. These are not the same ratio and the
reconciliation is exact: Stage 0 counted 83,378 retrofit heat-pump LODGEMENTS at month
grain (2022-05 to 2026-03 inclusive) on rows carrying a local authority code; removing
the 778 lodgements made between 1 and 22 May 2022 and adding back the 91 window
lodgements with no local authority code gives exactly the 82,691 date-exact lodgements
of the G2 pipeline, which then deduplicate to 75,393 PROPERTIES by dropping 7,298 repeat
lodgements. Over the same 79,704 redemptions the three ratios are 1.0461 (Stage-0
lodgements), 1.0375 (date-exact lodgements) and 0.9459 (properties). Only the last is
the ratio used below, and none of the three is a coverage rate. The prior-certificate
pass quantifies why.

| quantity, England and Wales | value |
|---|---:|
| BUS-window retrofit heat-pump properties detected | 75,393 |
| BUS heat-pump redemptions paid to March 2026 | 79,704 |
| raw ratio | 0.946 |
| properties whose previous certificate already showed a heat pump | 18,096 |
| false-positive share on that ground alone | 24.0% |
| properties after stripping known prior heat pumps | 57,297 |
| ratio after stripping | 0.719 |

At least 24 per cent of detected BUS-window heat-pump lodgements are relodgements of
properties that already had a heat pump before the scheme opened, and this is a floor,
since it counts only properties with an observable earlier certificate. Stripping them
leaves a count 28 per cent below the official redemption total, so the false-negative
channel (installations that never trigger a relodgement) is at least as large. The two
errors are of similar magnitude and opposite sign, which is the whole explanation of the
near-unity ratio. The detected population is also compositionally different from the
official one: on the property-level ONS classification that DESNZ table 1.5 uses,
59.94 per cent of the 75,302 detected England and Wales properties with a readable
rural class are rural against 48.83 per cent of redemptions (57.94 per cent on the
English analysis frame). Any use of EPC lodgements as an install census must carry both
bounds.

## Finding 6 - RQ1 diffusion profile

Heat-pump lodgements 2012-2026, England and Wales, by era and dwelling status
(378,981 lodgements in total):

| era | new dwelling | retrofit |
|---|---:|---:|
| pre-RHI (to 2014-04-08) | 11,458 | 12,440 |
| RHI (2014-04-09 to 2022-05-22) | 60,028 | 94,889 |
| BUS window (2022-05-23 to 2026-03-31) | 97,428 | 82,691 |
| after the window (to the register cut) | 12,256 | 7,791 |

New-build overtook retrofit during the BUS window. The 75,393 BUS-window retrofit
properties are 61.2 per cent houses, 21.9 per cent bungalows, 15.8 per cent flats and
1.0 per cent maisonettes, with a median floor area of 82 square metres; 93.1 per cent
air source (70,179), 6.3 per cent ground source (4,719) and 0.7 per cent water source,
unnamed or community (427, 59 and 9); 69,343 in England and 6,048 in Wales. Of the
34,284 observed switchers, 29,784 (86.9 per cent) held a prior band of D or worse
(D 12,928, E 10,073, F 4,848, G 1,935) against 4,500 in A to C, so the switching stock
is drawn from the poorer-performing end of the register. Scotland (diffusion census
only, no SIMD file on disk, and BUS
does not operate there) shows the same acceleration: heat-pump certificates rise from
1,204 in 2016 to 11,202 in 2025 out of 1,500,351 certificates, and are 55.8 per cent
owner-occupied and 21.8 per cent social rented.

---

## Provenance, caveats and known limits

- Sample construction. Numerator: certificates whose `mainheat_description` matches
  "heat pump" or the Welsh "pwmp gwres", lodged 2022-05-23 to 2026-03-31, excluding
  `transaction_type` "new dwelling", deduplicated to the earliest such lodgement per
  UPRN (82,691 lodgements to 75,393 properties). Rows without a UPRN are kept as
  separate properties. Denominator: DESNZ fuel poverty sub-regional 2024 LSOA household
  counts (England, 24,845,794 households), apportioned from 2021 to 2011 LSOA geography
  through an ONSPD postcode crosswalk weighted by EPC dwelling stock; 31,810 of the
  33,755 published 2021 codes exist unchanged in the 2011 geography, so the
  apportionment binds on 1,945 codes, and it preserves the national household total
  exactly.
- The numerator is not the BUS population. It is every heat-pump lodgement in the BUS
  window, which includes ECO, RHI legacy, social landlord retrofit and unsubsidised
  installations, and excludes BUS installations that never triggered a relodgement.
  Finding 5 bounds both errors. Every incidence number in this file is therefore an
  incidence of observed heat-pump adoption, not an audited incidence of BUS outlay, and
  the manuscript must not use the second phrase.
- The design cannot support a causal claim about what the subsidy caused, and none is
  made. It also cannot separate the BUS component of the numerator from the other
  programmes, because no open property-level record of BUS vouchers exists; the tenure
  and transaction-type splits in Finding 2 are the closest available proxy.
- Deprivation is England only (IMD 2019 is an English index and the fuel poverty
  household table is England only). Wales enters the counts and the coverage validation
  but not the incidence indices. Scotland enters the diffusion census only, and without
  SIMD ranks on disk there is no Scottish deprivation arm.
- Property value is the LSOA median Land Registry price 2019-2026. The headline script
  restricts to LSOAs with at least 5 arms-length transactions (32,834 of 32,844
  qualify); the attack script keeps every LSOA with a median price (32,843). The 9
  LSOAs that differ carry zero adoptions and 0.019 per cent of households, and the
  point estimate is +0.159586 on the narrower frame against +0.159636 on the wider, so
  the frames are interchangeable. Value is an area median, not the transacted value of
  the adopting property, so C_value is an area-level approximation and the
  Kakwani-style figure derived from it (C_value 0.1596 minus a household-weighted Gini
  of LSOA median price of 0.2993, giving -0.1397) is reported for completeness only; it
  inherits every limitation of the area proxy and is not quoted as a headline.
- Thin cells. In the rural-by-gas decomposition the rural high-gas cells are small
  (rural q4 559 adoptions, rural q5 169), and their concentration indices carry minimum
  detectable effects of 0.109 and 0.159 respectively, so nothing is inferred from them.
  All other cells reported carry at least 1,221 adoptions.
- Nulls and minimum detectable effects. The headline C_IMD null has an MDE of 0.0255 at
  80 per cent power and the 5 per cent level; the standardised C_IMD* nulls have MDEs of
  0.0254 to 0.0259; the standardised C_value* null on gas and rurality has an MDE of
  0.0268. All are bootstrap standard errors over 1,000 LSOA resamples at SEED=0, except
  the stratified within-group indices, which use 400 resamples.
- Monte Carlo error in the bootstrap is not negligible at B=1,000. On the value index,
  twenty seeds on each of the two frames give lower limits from +0.1374 to +0.1414 and
  upper limits from +0.1753 to +0.1797. Every interval in this file carries that much
  simulation error on top of its sampling error.
- Neither gas measure is a gas-grid connection record. `main_fuel` says what the dwelling
  burns and `mains_gas_flag` is missing on 57.2 per cent of the 378,981 heat-pump
  certificates lodged 2012-2026 and on 57.7 per cent of the 180,119 lodged in the BUS
  window. The missingness is a new-dwelling artefact rather than a period effect: the
  flag is readable on 2 of 97,428 new-dwelling heat-pump certificates in the window
  against 76,157 of 82,691 retrofit ones, so on the retrofit population the paper
  actually measures it is missing on 7.9 per cent. Both LSOA measures are built over all
  certificates rather than heat-pump certificates, they agree at r = 0.9684, and the
  standardisation is reported on both. The Xoserve off-gas postcode list, which would
  give a direct connection measure, has not been downloaded; it is an open download and
  is the obvious G3 improvement.
- The comparison against BUS table 1.6 (62.0 per cent on gas grid) and the EPC switcher
  figure (28.68 per cent previously on mains gas) is not like for like: the first is
  Xoserve gas-grid connection of the postcode, the second is the dwelling's own
  pre-install heating fuel. Only the rural/urban comparison in Finding 3 is a like-for-
  like test, and it is the one used for the reweighting check.
- Validation grain, carried from Stage 0: BUS publishes no local authority by month
  table, so the coverage validation runs on the LA cumulative table (Q1.2, to March
  2026), the LA by financial year table (A1.7) and the national monthly series.
- Determinism and runtime. SEED=0 in every script; the only stochastic element is the
  bootstrap, which uses `numpy.random.default_rng(0)`. Runtimes on the full data:
  `01_extract_epc.py` 132s, `01b_stock_composition.py` 81s, `02_build_geo.py` 24s,
  `03_prior_cert.py` 77s, `04_headline.py` 18s, `05_attack.py` 73s,
  `06_supporting.py` 14s, `9x_redteam_fixes.py` 269s. Every table above is reproduced by
  rerunning them in order; `9x_redteam_fixes.py` was run twice and its output is
  byte-identical apart from the recorded wall-clock timings. Shared measurement
  functions (concentration index, weighted Gini, bootstrap, exact Poisson rate
  intervals, era labels) live in `code/common.py`.

---

## Red-team corrections

An adversarial verifier checked 92 claims in the G3 draft and returned CLAIM_FAILS.
Everything below is recomputed by `code/9x_redteam_fixes.py` against the same artefacts
and written to `results/redteam_fixes.json`. Two claims are withdrawn outright; the rest
are reconciliation defects where the paper quoted a number that did not tie to the
artefact it came from. No headline conclusion changes.

### C1 (withdrawn). The ECO benchmark is not an order of magnitude larger

Finding 4 and Section 5.4 said the obligation-funded scheme reaches C = -0.2484, "an
order of magnitude larger in absolute value than anything measured for heat pumps".
That is false. Computed ratios of |C_ECO| against every heat-pump index in the paper:

| comparator | C | ratio |
|---|---:|---:|
| within-rural heat pumps (Table A3) | -0.1778 | 1.40 |
| BUS-window new-dwelling heat pumps (Table 8) | +0.1502 | 1.65 |
| social rented heat pumps (Table 4) | -0.1243 | 2.00 |
| owner-occupied heat pumps (Table 4) | +0.1235 | 2.01 |
| pre-RHI retrofit heat pumps (Table 8) | +0.1078 | 2.30 |
| RHI-era retrofit heat pumps (Table 8) | +0.0746 | 3.33 |
| no-prior-certificate heat pumps (Table 5) | +0.0574 | 4.33 |
| aggregate BUS-window heat pumps (headline) | +0.0173 | 14.36 |

The order-of-magnitude relation holds only against the aggregate, which is a near-zero
number, so the ratio is uninformative about magnitude. The claim now made is the
narrow one: 1.4 to 2.3 times the largest heat-pump gradients the paper measures, and
14.4 times its own aggregate.

### C2 (withdrawn explanation, corrected number). The two C_value intervals

The abstract and conclusion quoted +0.1408 to +0.1782, the narrower of the two intervals
the pipeline produced, in breach of the paper's own stated rule and of the programme
rule that the least favourable cut is quoted. Both now quote +0.1377 to +0.1781.

The paper's explanation for the two intervals, that the attack script runs on 32,843
LSOAs against the headline script's 32,834, is also wrong and is withdrawn. All nine
extra LSOAs carry zero adoptions and 0.019 per cent of households, and the point
estimate moves from +0.159586 to +0.159636, five parts in a hundred thousand. The
actual cause is Monte Carlo error: `ci_bootstrap` draws `rng.integers(0, m, m)`, so
changing the number of areas m changes the random stream and the two runs are
independent bootstrap draws at B=1,000 rather than the same draw on different data.

| frame | B=1,000, seed 0 | 20 seeds, lo95 | 20 seeds, hi95 | mean se | B=20,000, seed 0 |
|---|---|---|---|---:|---|
| 32,834 areas | +0.1408 to +0.1782 | +0.1374 to +0.1413 | +0.1753 to +0.1788 | 0.0097 | +0.1396 to +0.1778 |
| 32,843 areas | +0.1377 to +0.1781 | +0.1377 to +0.1414 | +0.1764 to +0.1797 | 0.0097 | +0.1396 to +0.1779 |

The two frames have the same sampling distribution. The wider B=1,000 interval is
quoted throughout as the least favourable cut.

### C3. Heat-pump type counts

Section 3.1 quoted the superseded Stage-0 substring counters (342,027 air source,
32,849 ground source, 431 community, 363 Welsh-language) alongside the G2 total of
378,981, and the list was not exhaustive. `hp_lodgements.parquet` gives a mutually
exclusive partition that does sum to the total: 341,657 air source, 32,753 ground
source, 2,738 water source, 431 community, 1,402 naming no source. The Stage-0 counters
were reproduced exactly in the second streaming pass, and the differences are exactly
accounted for: 370 air-matching descriptions also name a water source or a community
scheme, and 96 ground-matching ones also match a higher-priority category. The 363
Welsh-language descriptions are a language tag that cuts across all five categories,
not a sixth category.

### C4. Switcher denominators

Section 5.3 said "31,047 observed switchers with a readable pre-install fuel, 28.8 per
cent on mains gas", while Table A2's rows sum to 31,165 with an on-gas share of 28.68
per cent. Both computed: 8,938 of 31,165 English switchers were previously on mains gas
(28.68 per cent), and 31,047 of those switchers have a readable prior main fuel, giving
28.79 per cent on the readable subset. All 8,938 on-gas switchers have a readable prior
fuel by construction, so the 118 without one sit in the larger denominator and cannot be
on gas. The paper now quotes 28.68 per cent, the figure Table A2 sums to, and Table A2
carries both denominators.

### C5. Rural share measured at the wrong grain

The 56.82 per cent rural figure used an LSOA majority rule while the BUS comparator
classifies each property individually. `bus_installs.parquet` carries a property-level
`rural_flag`, and it is now used. On the English analysis frame the property-level share
is 57.94 per cent against 56.82 per cent under the majority rule; the two disagree on
1,466 of 69,259 properties (1,120 rural properties in majority-urban LSOAs, 346 urban
properties in majority-rural LSOAs). On England and Wales, the population the official
statistic covers, the property-level share is 59.94 per cent of the 75,302 properties
with a readable class. Redoing the external reweighting at property level:

| version | weight rural | weight urban | C_IMD | C_value | fall in C_value |
|---|---:|---:|---|---|---:|
| LSOA majority (superseded) | 0.8594 | 1.1850 | -0.0028 (-0.0207 to +0.0163) | +0.1359 (+0.1138 to +0.1548) | 14.9% |
| property level (used) | 0.8428 | 1.2166 | -0.0067 (-0.0247 to +0.0126) | +0.1323 (+0.1098 to +0.1514) | 17.1% |

The correction strengthens the finding slightly. Both reweighted deprivation indices
remain nulls.

### C6. 82,691 against 83,378, and 1.046 against 0.946

The two lodgement counts were presented as the same quantity 687 apart, and the two
ratios sat four lines from each other. Both reconcile exactly:

| step | lodgements |
|---|---:|
| Stage 0, month grain 2022-05 to 2026-03, rows with a local authority code | 83,378 |
| less lodgements dated 1 to 22 May 2022 with a local authority code | -778 |
| plus window lodgements with no local authority code | +91 |
| equals G2 date-exact window lodgements | 82,691 |
| less repeat lodgements on an already-counted property | -7,298 |
| equals G2 distinct properties | 75,393 |

Over the same 79,704 redemptions: 1.0461 for Stage-0 lodgements, 1.0375 for date-exact
lodgements, 0.9459 for properties. The manuscript now states this before quoting either.

### C7. The standardisation covariate set was mislabelled

The abstract attributed the +0.0318 end of the range to standardisation on "mains-gas
prevalence and rural share". It is a five-covariate model: gas share, gas share squared,
rural share, flat share and mean floor area, deviance explained 0.4523. Table 7 also
labelled that row "plus flat share and mean floor area", which hides the quadratic gas
term and reads as cumulative on the row above. Every row in Table 7 now names its
covariates in full and carries a covariate count, and the abstract leads with the
least favourable +0.0318 cut and names its model.

### C8 (verifier partly wrong). The standardisation bootstrap

The verifier is right that `standardised()` fits the Poisson GLM once, holds the fitted
expected counts fixed and resamples areas, so the reported standardised intervals
condition on the model and propagate no coefficient uncertainty. Section 4.4's claim
that the bootstrap is applied "exactly as" to the raw index was wrong and has been
replaced.

The verifier's inference that the intervals are therefore too narrow is wrong. A full
bootstrap refitting the model inside every replicate, B=1,000 at SEED=0, gives narrower
intervals in all seven specifications, because a refitted expectation absorbs part of
the resampling variation in the observed counts:

| covariates | index | conditional 95% CI | full 95% CI | width ratio |
|---|---|---|---|---:|
| gas share, rural share | C_IMD* | -0.0368 to +0.0005 | -0.0355 to -0.0009 | 0.93 |
| gas share, gas share squared, rural share | C_IMD* | -0.0373 to -0.0003 | -0.0360 to -0.0020 | 0.92 |
| gas flag share, rural share | C_IMD* | -0.0349 to +0.0029 | -0.0326 to +0.0009 | 0.89 |
| five covariates | C_IMD* | -0.0408 to -0.0043 | -0.0377 to -0.0083 | 0.81 |
| gas share, rural share | C_value* | -0.0039 to +0.0350 | -0.0032 to +0.0337 | 0.95 |
| gas flag share, rural share | C_value* | -0.0086 to +0.0293 | -0.0077 to +0.0294 | 0.98 |
| five covariates | C_value* | +0.0121 to +0.0506 | +0.0175 to +0.0453 | 0.72 |

Every point estimate is unchanged to four decimal places. The wider conditional
intervals are retained everywhere as the conservative choice. One verbal statement
depends on the choice: under the conditional bootstrap two of the four standardised
deprivation intervals exclude zero, under the full bootstrap three do. Nothing in the
value arm changes sign or significance.

### C9. The paired missingness sentence changed population mid-sentence

"Missing on 57.2 per cent of heat-pump certificates across 2012-2026 (7.9 per cent
within the BUS window)" compared all heat-pump certificates against BUS-window retrofit
ones only. Computed on all four populations:

| population | certificates | flag readable | missing |
|---|---:|---:|---:|
| all heat-pump certificates 2012-2026 | 378,981 | 162,374 | 57.16% |
| all heat-pump certificates in the BUS window | 180,119 | 76,159 | 57.72% |
| BUS-window retrofit heat-pump certificates | 82,691 | 76,157 | 7.90% |
| BUS-window new-dwelling heat-pump certificates | 97,428 | 2 | 100.00% |

The missingness is a new-dwelling artefact, not a period effect. On the retrofit
population the paper actually measures, the flag is missing on 7.9 per cent.
