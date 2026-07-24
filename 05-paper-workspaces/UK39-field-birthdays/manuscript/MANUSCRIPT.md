# Structural Breaks with Birthdays: How Administrative Field Histories Corrupt Real-Time Forecasts, and Detecting Them by Joining Population History to Release Documentation
Target journal: International Journal of Forecasting (ladder: Data & Policy, Journal of Official Statistics)
Manuscript type: Full-length research article (measurement for forecasting)
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on the full on-disk registers and live open aggregation APIs, and are frozen in the project results file; the census-level claim is reported at its weakened, post-attack outcome.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Structural-break tests on administrative-register series assume the measurement instrument predates the phenomenon it records. When a field enters mid-panel, a naive series coalescing its pre-birth missingness to absent manufactures a level shift standard detectors read as structural change, and a forecaster resetting a window there discards history where nothing changed. We show the cost: in a pseudo-real-time exercise on the Freddie Mac panel, a predictor born by a 2020 backfill horizon shows its largest break in 2014, and a textbook window reset raises one-step forecast error for the serious-delinquency rate by 17.4 per cent, which a field-birthday audit removes. We replicate this across three break-tested registers and one two-point discontinuity in three countries; for one pre-named field per register the apparent change runs from +0.23 to +97.9 percentage points against a true change of zero.

These four replications span a disclosure-design gradient, not a census; the pre-registered break-coincidence rate is deferred. The demonstrations survive both attacks, but the census weakens in three ways: two of four Freddie instrument births, including an antecedent's payment-deferral exemplar, are phenomenon-linked and leave the clean set; population history alone cannot date events in three of five registers, since backfill manufactures and erases birthdays, so the tool becomes a join of population history and release documentation; and the Netherlands is blocked, so the reach is three countries. On Freddie the birthday is not the dominant break, since every detector ranks the genuine 2020 assistance surge first, so only a schema chronology separates manufactured from real.

## 1 Introduction

A structural-break test asks when the data-generating process changed. It cannot ask whether the data existed. Applied econometrics on administrative panels routinely runs the first test while assuming the answer to the second, and the assumption is that the columns of the register are older than the behaviour they record. When that assumption fails, when a field is introduced to a register partway through the calendar window and the analyst pools the register into a single long series, the pre-introduction rows are missing rather than zero, and the near-universal pipeline convention of coalescing missing to absent turns the field's administrative birth into a level shift. A sup-F test, a CUSUM, or a binary-segmentation search will find a break at that date and place it correctly to the month. The break is real in the series and absent in the world.

This matters for forecasting specifically, and not only for inference. Regime-switching and time-varying-parameter forecasting models locate breaks in order to reset estimation windows, to down-weight pre-break data, and to signal that a new regime has begun [1, 2, 3]. A break that is an artefact of the measurement instrument corrupts each of these operations: it truncates the usable history at a date where nothing changed, it splits a homogeneous series into spurious regimes, and in a real-time nowcasting setting it fires a false regime alarm the first time a newly disclosed field is pooled with its own history. The pathology is most acute precisely where administrative microdata is most valuable to forecasters, in registers that accrete fields over time as reporting regulation evolves: mortgage-performance datasets, energy-performance-certificate registers, mortgage-application registers, and their equivalents in every jurisdiction that publishes them.

An antecedent study in this programme established the pathology on a single mortgage-performance panel, showing that an administrative field's population history is itself a measurement instrument and that any state variable built by combining flags inherits the start date of its latest-born flag [4]. This paper replicates and extends that finding across registers and countries, leads with the disclosure-design gradient along which the artefact varies, and converts an informal check into a stated method. We make three contributions. The first is a forecasting-cost demonstration: in a pseudo-real-time exercise on the mortgage-performance panel, an artefact break in a monitored predictor triggers a textbook estimation-window reset that raises one-step out-of-sample forecast error for the serious-delinquency rate by 17.4 per cent against an analyst warned by a field-birthday audit. The second is a set of four independent replications of the underlying artefact across a disclosure-design gradient, three break-tested registers and one two-point discontinuity, in three countries, each with a documented schema event whose true effect on the recorded phenomenon is zero and a naive pooled series that manufactures a break at the event, with magnitudes from +0.23 to +97.9 percentage points. The third is a redefined audit method for dating administrative field births, the honest residue of the paper after its own pre-specified attacks: not population history alone, which backfill defeats in both directions, but a join of computed population histories to release documentation.

We are explicit from the outset about what the attacks cost, because the cost is the finding. The pre-registered census claim, a break-coincidence rate across all detected breaks in user-facing register series, is not delivered here and is not claimed; it is deferred to future work, and its multiple-testing arithmetic is specified but not executed here. What is delivered is the forecasting-cost demonstration, the per-register replications, and the classification machinery that a census would require, together with an honest accounting of where population-history dating fails. Two of the four candidate instrument births in the mortgage-performance register, including the field the antecedent paper leaned on, turn out to be linked to the phenomenon they record and are removed from the clean set. The cross-country reach is three countries, not four, because the Netherlands arm is documented but its data check is blocked on a free user-side registration that the programme reserves as a user action. These are stated in the abstract and carried through every section.

The paper proceeds as follows. Section 2 positions the work against the forecasting-under-breaks and real-time-data literature it contributes to, the break-testing literature it uses, the schema-evolution literature it connects to, and the antecedent it extends. Section 3 documents the four computed registers and the fifth, blocked one. Section 4 fixes the abstract-carrying statistic and the detection battery before any test is run. Section 5 reports the six findings, ending with the forecasting cost. Section 6 runs the two pre-specified attacks and states the weakened verdict plainly. Sections 7 and 8 draw the register-design and forecasting lessons and conclude.

## 2 Related work and position

### 2.1 The structural-break testing literature this paper uses

The detection battery is standard and we adopt it without modification, which is the point: the artefact is visible to the tools a careful analyst would already use. The single-break test with an unknown change point is the Andrews sup-F, which takes the sequence of Chow F-statistics over candidate break fractions and reports its supremum over a trimmed interval [5]. Multiple breaks are estimated by the Bai and Perron global procedure and, in the sequential form used here, by binary segmentation, which locates the dominant break, splits the sample there, and recurses [6, 7, 8]. Constancy is cross-checked by the cumulative-sum test on ordinary-least-squares residuals in the Brown, Durbin and Evans and Ploberger and Krämer formulations [9, 10]. All of these are implemented as in the standard structural-change tooling [11]. None of this literature conditions on the schema history of the measurement instrument; the tests assume a fixed observation scheme and ask whether the process changed within it. That assumption is exactly what an administrative field birthday violates, and the contribution here is not a new test but the demonstration that the existing tests, correctly applied, certify a change that the register's own documentation shows did not occur.

### 2.2 Forecasting under structural breaks and real-time data

The forecasting literature treats structural breaks as first-order for out-of-sample accuracy. Pesaran and Timmermann show that when a break has occurred the optimal estimation window is not the full sample but a post-break window, and derive rules that trade the bias of pre-break data against the variance of a short window [1]. Rossi surveys the wider problem of forecasting under instability, where detected breaks drive window selection, discounting and model averaging [2], and Clements and Hendry locate deterministic shifts as the dominant source of forecast failure [3]. Every one of these procedures takes the location of a detected break as an input; none asks whether that break is an artefact of the measurement instrument rather than of the economy. A break at a field's administrative birthday is therefore not a harmless nuisance but an input error at the exact point these procedures are most sensitive to, which is what Section 5.6 quantifies.

A separate literature, on real-time data, is the closest methodological neighbour and defines the delta. Croushore and Stark build the real-time data set that shows published macroeconomic series are revised repeatedly after first release, so the value in a cell at forecast time differs from its final value [12], and Orphanides and van Norden show that decisions taken on real-time values can be sharply wrong because of those revisions [13]. That literature is a value-side account of measurement: the cell exists and its number changes across vintages. The field-birthday pathology is the schema-side complement: the number does not change, the cell itself does not exist before a schema event, and a naive pool of the register manufactures a value where there was no cell. The two problems are orthogonal and additive, and a forecaster on administrative microdata is exposed to both.

### 2.3 Schema evolution and data quality

The database and information-systems literature has long documented that operational schemas drift: fields are added, renamed, redefined and retired over the life of a system, and downstream consumers must reconcile versions [14]. Quantifying schema evolution and cleaning the resulting data are established problems [15]. That literature characterises schema change as an engineering and integration cost. It does not connect schema drift to econometric break detection, and it does not ask what a schema event does to a published statistical finding computed on the pooled register. The bridge between the two, that a documented schema addition is sufficient to manufacture a statistically significant structural break in a downstream time series, is the gap this paper occupies.

### 2.4 The nearest neighbours and the delta

Three works sit closest to this one, and we state the delta to each explicitly.

The first is the antecedent within this programme, which established the field-birthday pathology on one register and one panel and framed an administrative field's population history as a measurement instrument [4]. The delta is threefold. That study was a single-register result; this is a cross-register, cross-country replication on four registers with a measured forecasting cost. That study read population history as the dating instrument; this study shows, through its own second attack, that population history alone is defeated by backfill in three of five registers and redefines the tool as a join of population history to release documentation. And that study used the mortgage payment-deferral field as its exemplar; the present classification discipline reclassifies that field as phenomenon-linked and removes it from the clean set, which is a correction of the antecedent as much as an extension of it.

The second is the structural-break testing literature itself [5, 6, 7, 8, 9, 10], described in Section 2.1. Its methods are the instruments that detect the manufactured breaks. The delta is that this literature supplies detection conditional on a fixed measurement scheme and never conditions on the schema history of the series; the manufactured breaks are true positives of those tests and false positives about the world, and no test in the battery can separate the two without the external schema chronology this paper assembles.

The third is the schema-evolution and data-quality literature [14, 15], described in Section 2.3. The delta is that this literature documents schema drift as an integration problem and never links it to break detection or to a downstream published finding; the present paper measures the econometric and forecasting consequence that the database literature does not, and the register-documentation record, which records single events register by register, quantifies no cross-register effect and runs no break test at all.

The novelty therefore rests on the forecasting-cost demonstration, the cross-register replication, and the redefined audit method, not on discovering any documented schema change, all of which are public record. Consistent with the programme's novelty discipline, we do not claim the break-coincidence census that would require a downstream-literature series inventory; that remains future work.

## 3 Data

Five registers were targeted. Four were computed on their full contents or full-register aggregations; the fifth is documented but blocked user-side. Table 1 in Section 5 gives the cross-register chronology. Provenance is in Table D1. No accounts were created, no walls were bypassed, and no new bulk data was downloaded beyond the small mortgage-application files; the mortgage-performance and energy-certificate registers were read from disk and the French register was queried through its open aggregation API.

The Freddie Mac Single-Family Loan-Level Dataset was read as 27 origination-year vintages, one third-quarter file per year from 1999 to 2025, comprising 725,256,288 loan-months on disk. The monthly performance records carry a fixed core schema onto which reporting fields have been added over successive releases [16]. The UK Energy Performance Certificate domestic register for England and Wales, published as an open-data service [17], was read as 15 lodgement-year files, 2012 to 2026, comprising 23,568,263 certificates on a uniform 93-column schema. The Home Mortgage Disclosure Act public Loan/Application Register was read for the District of Columbia for 2017 and 2018, 62,272 records, under the national reporting schema set by the 2015 Regulation C rule [18], and chosen as a small state deliberately: the schema census is national by construction because the reporting schema is national, while the populated shares are District-of-Columbia shares. The France DPE register published by ADEME was queried through the data-fair aggregation API [19] for both generations, the pre-July-2021 register and the post-July-2021 register, covering 27,413,222 records with no row-level sampling; original French field names are retained throughout with a translation mapping (key terms: date_etablissement_dpe, the date the certificate was established; surface_habitable_logement, habitable floor area of the dwelling; surface_thermique_lot, thermal floor area of the lot).

The Netherlands EP-Online register was probed and returned HTTP 401 without an API key. The NTA 8800 methodology switch of 1 January 2021 is documented by the responsible agency [20] but nothing about it was computed here. The key is free, instant and self-service, but creating it is an account action the programme reserves to the user. This paper is therefore a four-register, three-country demonstration with a documented fourth country contingent on that key.

## 4 Methods

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the pipeline before any break test was run: the manufactured-break magnitude. For one clean upgrade-born field per cleared register, pre-named from the field matrices and the schema chronology, it is the apparent structural change a naive analyst would report at the field's documented birth date in the standard pooled series, missing coalesced to absent, against a documented true change of zero. Writing $p_t$ for the populated or active share of the field at period $t$ and $t^{\*}$ for the documented schema event, the manufactured jump is

$$ \Delta = \bar p_{\text{post}} - \bar p_{\text{pre}}, \qquad \bar p_{\text{pre}} = \frac{1}{|\mathcal{T}_{\text{pre}}|}\sum_{t < t^{\*}} p_t, \quad \bar p_{\text{post}} = \frac{1}{|\mathcal{T}_{\text{post}}|}\sum_{t \ge t^{\*}} p_t, $$

with the true change $\Delta_{\text{true}} = 0$ established from register documentation and, wherever a sibling field predates the birth, witnessed within the register. The order is deliberate: the statistic and its least favourable cut are named before the attacks are applied to it, which is what prevents the demonstration from being a specification search.

### 4.2 The detection battery

Each cleared monthly register is subjected to a global battery and a local battery. For a single break at fraction $\tau$ of the sample the Chow statistic is

$$ F(\tau) = \frac{\big(SSR_0 - SSR_1(\tau)\big)/q}{SSR_1(\tau)/(T - 2q)}, $$

where $SSR_0$ is the residual sum of squares under no break, $SSR_1(\tau)$ that under a mean shift at $\tau$, $q$ the number of shifted parameters and $T$ the series length. The single-break statistic is the supremum over a trimmed interval,

$$ \sup\text{-}F = \sup_{\tau \in [\tau_0,\,1-\tau_0]} F(\tau), $$

reported with its arg-max month; trimming is set at 15 per cent throughout, following Andrews, and applied consistently to the global, binary-segmentation and local calls. The single-shift sup-F and the CUSUM are computed on the full sample and identify the dominant break. Multiple breaks are located by binary segmentation: the dominant break is found by $\sup\text{-}F$, the sample is split there, and the procedure recurses. Because the F statistics at different recursion levels are computed on different residual scales and are not comparable across levels, the binary-segmentation breaks are reported in detection order, root split first, and never ranked against one another by F. Constancy is cross-checked by the ordinary-least-squares CUSUM,

$$ W(t) = \frac{1}{\hat\sigma\sqrt{T}} \sum_{s=1}^{\lfloor tT \rfloor} \hat e_s, \qquad t \in [0,1], $$

with test statistic $\sup_t |W(t)|$ and its arg-max month, where $\hat e_s$ are the residuals about the series mean and $\hat\sigma$ their standard deviation. A local sup-F on the 72 months around each documented event locates and sizes the birthday break even where it is only a secondary break globally. Significance is assessed by a seeded permutation null that treats the series as exchangeable under the hypothesis of no break, drawing 9,999 permutations and reporting the p-value with a floor of 0.0001. The permutation p is reported as an illustrative floor, not as the weight of evidence; the weight is the manufactured jump measured in residual standard deviations and, for the two persistent series, the serial-correlation-robust Wald check of Section 6.3. Because only three break-tested registers feed the headline, multiple-testing arithmetic is trivial and a Bonferroni correction across the three leaves them all at the floor. The Home Mortgage Disclosure register has one pre-year and one post-year file on disk, so its series is two annual points; a break battery cannot run on two points, and the demonstration statistic there is the two-point discontinuity magnitude with a Wilson interval.

### 4.3 Schema chronology and witness logic

Every candidate event from the field matrices was classified from register documentation alone, before the break tests, into one of four categories. A reporting_only event is a schema change with no coincident change in the recorded phenomenon; these are headline-eligible. A phenomenon_linked event is a field created because the phenomenon it records appeared or surged in the window it records, in which case a break at its population start is partly real; these are excluded. A lifecycle_mechanical onset is a population start driven by loan seasoning after the window opens rather than by a schema event; these are excluded and treated as a census refinement. An undocumented event is a population movement for which no dating documentation was found; these are measured and marked, never inferred into the chronology. The classification is recorded with citations and quotations release by release.

The true-change-of-zero claim is witnessed within each register wherever a sibling field predates the birth and measures the same phenomenon under an older name or an older representation. The witness is same-construct identification for the two energy-certificate registers, where an older field measures exactly the quantity the new field renames, and it is a corroborating proxy rather than an identifying witness for the mortgage-performance register, where the older field measures distress and not the assistance flag itself. A witness series is held to the same battery as the demonstration series and its movements are reported rather than hidden; at these sample sizes every movement is statistically significant, so the comparison metric is magnitude, and for any null claim the minimum detectable effect at 80 per cent power is reported against the observed witness movement.

### 4.4 Backfill tests

Each demonstration field is tested for retro-population before its birth date is asserted, because backfill can both create and erase a birthday. The test for a manufactured birthday is that the pre-birth periods carry structural zeros in the current release, or, in the vintage-file design of the mortgage-performance register, that the first populated calendar month is identical across all vintages originated before the horizon at cohort ages ranging from zero to fifteen years, which a calendar disclosure event predicts and a cohort or lifecycle artefact contradicts. The test for an erased birthday is applied to documented schema additions and asks whether the population history shows the field present long before its documented addition, which indicates full backfill. Determinism is enforced throughout with a fixed seed; the only stochastic element is the permutation battery, and the headline script reproduced identical output on a second run.

## 5 Results

### 5.1 Finding 1: every cleared register manufactures its break on cue

Table 1 gives the headline. In all four cleared registers the naive pooled series breaks at the documented schema event and nowhere nearby, and the manufactured jump runs from +0.23 to +97.9 percentage points against a documented true change of zero.

Table 1. The manufactured-break demonstration, one clean upgrade-born field per cleared register. The detected break is the location returned by the battery of Section 4.2; the manufactured jump is the naive post-birth minus pre-birth share of Section 4.1 against a documented true change of zero; perm p is the seeded permutation p-value at its 0.0001 floor, reported as an illustrative floor. The Home Mortgage Disclosure register has two annual points and hosts a two-point discontinuity with a Wilson 95 per cent interval rather than a break battery.

| Register | Demonstration field | Documented event | Detected break | Manufactured jump | Perm p |
|---|---|---|---|---:|---:|
| Freddie SFLLD | borrower_assistance_status_code | Release 25 backfill horizon 2014-01 | 2014-02 (local sup-F 760.5), a strong secondary break; the dominant break is the 2020 COVID surge | +0.23 pp from exact zero | 0.0001 |
| HMDA LAR (DC) | applicant_age_above_62 | Reg C 2015 rule, effective 2018-01-01 | 2018 (two-point discontinuity) | +15.25 pp [Wilson 95: 14.86, 15.65] | n/a |
| UK EPC | mains_gas_flag | RdSAP 9.92 go-live 2014-12-08 | 2014-12 exactly, the dominant break under every detector | +71.21 pp | 0.0001 |
| France DPE | surface_habitable_logement | re-versioning 2021-07-01 | 2021-07 exactly, the dominant break under every detector | +97.86 pp | 0.0001 |

In two of the three monthly registers the event break is the dominant break in the series under every standard detector: the Energy Performance Certificate global single-shift sup-F is 7,406 at 2014-12, with the CUSUM peaking at 2014-12 and the binary-segmentation root split at 2014-12; the France DPE global single-shift sup-F is 148,628 at 2021-07, with the CUSUM peaking at 2021-06 and the root split at 2021-07. The Freddie register is the honest exception, developed in Finding 5: there the birthday is a strong secondary break and the dominant break is the genuine 2020 assistance surge. The true change at each event is zero by documentation and, in three of the four registers, by an internal witness.

For Freddie, 0 of 308,661,711 loan-months from 2000-01 to 2013-12 carry an assistance code, a zero whose Wilson 95 per cent upper bound is $1.2 \times 10^{-8}$, and then 0.23 per cent of loan-months carry one from 2014-02, against 2,469,037 assistance loan-months in total after the horizon. The witness here is corroborating rather than identifying: the ninety-days-past-due share is a distress proxy, not the same construct as the assistance flag, and it says the distress was old and declining at the birthday, standing at 1.52 per cent in 2014-01 and falling by 1.03 percentage points across the local window, with its own local break at 2013-10 rather than the birthday, while the modification-flag share ran between 1.9 and 2.5 per cent throughout. The naive series reports borrower assistance beginning in 2014; the truth is that recorded assistance incidence was declining through a decade-old distress cycle. The Freddie birthday is therefore identified by the release documentation and the structural zero, with the witness confirming that distress was not rising at the birthday.

For the Energy Performance Certificate register the flag's monthly population goes 0.11 per cent in November 2014, 58.0 per cent in December, and 92.1 per cent in January 2015, dating the documented 8 December 2014 go-live to the month independently of the documentation, with the December value the within-month mixture the go-live date implies. The witness, mains gas named in the main-heating description and populated from 2012, moves from a 2013 mean of 82.3 per cent to a 2015 mean of 80.5 per cent, and is same-construct: gas penetration did not jump 71 points, the instrument did.

For France DPE the naive exact-name share is 0.000 in June 2021 and 0.806 in July 2021, reaching 0.955 by August, while the witness, floor area recorded under either generation's field name, is between 96 and 100 per cent throughout and is same-construct. Dwellings did not acquire floor areas in July 2021; the field name changed from surface_thermique_lot to surface_habitable_logement.

For the Home Mortgage Disclosure register no within-register witness exists before 2018, which is precisely the pathology, so the true-change-of-zero claim rests on the rule's 2015 adoption date. The share of applicants aged 62 or over was not 0 in 2017 and 15.25 per cent in 2018; the field was.

The least favourable cut is the abstract's number and is stated in full in Finding 5 below and in Section 6.

### 5.2 Finding 2: the Freddie births are backfill horizons of one 2020 disclosure

The antecedent reading dated the assistance and deferral fields to 2014 and 2016 from their population starts. The register's own release notes date the schema event differently [16]. Release 25, of September 2020, added in a single release the disclosure of delinquency due to disaster, of the borrower payment-relief option, and of a deferred-payment-plan flag, with values backfilled to fixed horizons of 2014-04, 2014-01 and 2016-11 respectively; Release 21, of October 2018, added Estimated Loan-to-Value calculated for cycles on or after April 2017. The population starts every user sees are therefore backfill horizons of disclosure events dated years later. No release documentation from 2014 dates the 2014 break, because nothing happened to the register in 2014. A naive analyst cannot rescue the birthday reading by consulting contemporaneous documentation; the chronology has to be assembled release by release. The cross-vintage identity confirms that the horizon is a calendar fact of the published file rather than a cohort effect: all 15 vintages originated before the 2014-01 horizon first populate the assistance field in exactly 2014-01, at cohort ages from zero to fifteen years.

### 5.3 Finding 3: the full Energy Performance Certificate file dates the event to the month and triples its field count

The full-file census of 23,568,263 certificates across all 93 columns, which replaces the sampled subset used at the identification stage, finds five fields born at the RdSAP 9.92 go-live [21, 22], three of them invisible to the sample: mains_gas_flag, photo_supply, glazed_area and glazed_type, all 0.0 per cent in 2012 and 2013, 3.3 per cent in 2014 and 86 to 89 per cent from 2015, and heat_loss_corridor, which is conditional on flats and plateaus near 19 per cent. The monthly series dates the event to 2014-12 exactly, agreeing with the documented go-live of 8 December 2014 [23], and the sampled shares for the two previously known fields reproduce on the full file to 0.1 percentage points. The backfill of the Unique Property Reference Number is quantified on the full file: 98.7 per cent of 2012 lodgements carry a reference number although the field entered the published extract in November 2021 [17]. Energy assessors began populating reference numbers from AddressBase in September 2020, which is an earlier and distinct fact from the date the field entered the published extract; either way the population history precedes the documented addition, which is Finding 2's pathology in the opposite direction and is developed as an attack exhibit in Section 6.

### 5.4 Finding 4: explicit versioning helps at the seam and fails inside the version

The France DPE re-versioning [24] is total: a 22-field schema is replaced by a 230-field schema, of which 219 are queryable through the existence endpoint and 11 description fields are rejected by the API and recorded as unqueryable rather than as unpopulated. Seven field names survive the transition, of which four are platform housekeeping identifiers and only three are substantive (the certificate number, the establishment date and the construction year). The register declares the seam in its own dataset titles, which is the best disclosure design in the set, and the demonstration break is nonetheless manufactured the moment a user pools by exact field name across generations, which published splices of the register do.

Explicit versioning at reform time does not prevent silent births inside the new version. The census finds six fields born silently after the 2021 re-versioning with no schema annotation: numero_dpe_immeuble_associe (associated building certificate number), facteur_couverture_solaire_n1 (solar-coverage factor), cop_generateur_n1_ecs_n1 (coefficient of performance of the primary hot-water generator) and type_energie_climatisation (cooling energy type) in 2022, surface_totale_capteurs_pv (total photovoltaic collector area) in 2024, and nombre_module (module count) in 2026. The six were screened at a 1 per cent populated-share threshold, the same threshold as the Energy Performance Certificate census, and are measured and marked undocumented, never inferred into the chronology. Register design mitigates but user practice still decides. The register's volume series is separately contaminated at the seam by a real anticipation phenomenon, 194,360 old-register lodgements in June 2021 against 104,714 pooled lodgements in July, so volume breaks at the seam are partly genuine, which is why the demonstration uses a field-presence share and why seam-month volume series should never enter a break test at all.

### 5.5 Finding 5: the Home Mortgage Disclosure register is the cleanest natural experiment and the least testable

Fifty-nine fields are born at a stroke on 2018-01-01 under a rule adopted in October 2015 [18]: 46 code fields in 2017 become 99 in 2018, with 5 deaths and 30 renames conservatively classified as continuations, so 59 is a floor [25]. The full-field matrix shows the partial-exemption regime stamped into the birth cohort, with a 2.11 per cent share of Exempt tokens in most new financial fields and none in the applicant-age field [26]. Populated shares of the new fields at birth run from zero, for the fourth and fifth repeat-ethnicity slots which are structurally rare, through 20 to 66 per cent for the priced-loan fields, to 100 per cent for applicant age, so the birth is not one event but a population spectrum that any birthday audit must record field by field. The limitation is structural: with annual files and one pre-year on disk, the District-of-Columbia series is two points, so the demonstration is a discontinuity with a Wilson interval rather than a break test, and the 15.25-percentage-point jump is a District-of-Columbia number, not a national one.

The least favourable cut, which is the abstract's statistic, follows from Finding 1. The smallest clean manufactured jump is Freddie's +0.23 percentage points, and on the Freddie full window no standard detector ranks the birthday as the dominant break. Single-shift sup-F selects the genuine COVID-era assistance surge, at 2020-04 with F = 146.6; the ordinary-least-squares CUSUM peaks at 2020-03; and the root split of binary segmentation also selects 2020-04. All three agree the dominant Freddie break is the 2020 surge, not the 2014 birthday. The F = 1,280 that a naive reader quotes for the birthday is a child-segment statistic computed on the pre-COVID subsample, whose residual standard deviation of 0.044 percentage points is about thirteen times smaller than the 0.559-point full-sample residual standard deviation the root split runs on; F values from different recursion levels sit on different residual scales and are not comparable, so ranking them against each other is a residual-variance artefact rather than a finding. Held to its own scale the birthday is a strong secondary break, with a local sup-F of 760.5 at 2014-02. The honest headline statement is therefore that in four of four cleared registers the naive series contains a statistically detected break at the documented schema event, at a permutation p-value of 0.0001 at the floor in the three testable registers, with manufactured jumps from +0.23 to +97.9 percentage points against documented true changes of zero, and that in one register the spurious birthday shares its window with a genuine 2020 break that dominates it under every standard detector, which is precisely why a schema chronology and not a break statistic is the instrument that tells them apart. This strengthens rather than weakens the thesis: even when the manufactured break is not the loudest signal in the series, the population-history reading still places it exactly on the schema date, and no detector separates manufactured from genuine without the release documentation.

### 5.6 Finding 6: the artefact corrupts a real-time forecast

The four demonstrations establish that the artefact exists and is detected. Finding 6 measures what it costs a forecaster. The target is a genuine forecastable series, the Freddie serious-delinquency share, defined as the share of loan-months ninety or more days past due, and not the degenerate born field. Forecasts are direct h-step ordinary-least-squares autoregressions,

$$ y_{t+h} = \alpha + \sum_{i=0}^{p-1} \beta_i\, y_{t-i} + \varepsilon_{t+h}, $$

with the lag order $p$ chosen by the Akaike criterion over $\{1,2,3,4\}$ at each origin in real time, an expanding window, and evaluation over the pre-COVID target dates 2014-02 to 2019-12 so that the genuine 2020 break is excluded from the evaluation. The analyst monitors the naive borrower-assistance share, the born field, for breaks. A real-time sup-F on that predictor puts its largest break at 2014-01 or 2014-02 at every origin from 2014 to 2019, with F between 1,293 and 5,249, because the genuine 2020 surge is not yet observed in real time, so a real-time analyst reacts to the 2014-02 artefact. Two pipelines then differ in one thing only. The schema-naive analyst applies a textbook estimation-window reset at the detected break, discarding pre-2014-02 history in the manner Pesaran and Timmermann prescribe for a genuine break [1]; the schema-aware analyst, told by the field-birthday audit that 2014-02 is a 2020 backfill horizon at which nothing changed, does not reset.

With a post-crisis estimation start of 2011-01, where the discarded history is drawn from the same calm regime as the forecast period, the spurious reset raises the one-step root mean squared forecast error by 17.4 per cent, from 0.0264 for the aware pipeline to 0.0310 for the naive one over 64 forecasts, and the mean absolute forecast error by 8.5 per cent. The Diebold and Mariano statistic for equal predictive accuracy is 1.58, a one-sided p of about 0.06 [27], computed as

$$ DM = \frac{\bar d}{\sqrt{\widehat{\operatorname{Var}}(\bar d)}}, \qquad d_t = e_{1t}^2 - e_{2t}^2, $$

on the squared-error loss differential $d_t$ between the two pipelines. The loss is largest immediately after the reset, with a 2014-15 root-mean-squared-error ratio of 1.28, and decays as the truncated window regrows but never closes, because the discarded 2011 to 2013 information is not recovered. The effect is robust to the horizon, at plus 14.7 per cent for three-step forecasts, and to the estimation start, at plus 17.5 per cent for a 2012-01 start at one step.

We report the boundary of the result honestly. For a plain first-order autoregression the reset is roughly neutral, because persistence forgives the data loss; the harm appears once the model is rich enough, at second order or above as the Akaike criterion selects on the full window, that the truncated sample can no longer support it. A crisis-spanning estimation window can reverse the sign: with a 2008-01 start at a six-step horizon the reset helps by about 52 per cent, because dropping the 2008 to 2010 crisis data genuinely aids the long-horizon forecast, which is a disclosed confound and is why the headline uses a post-crisis same-regime start where the discard is pure information loss. The danger is therefore specific to two conditions, both met here: an artefact break that dominates the monitored predictor in real time before any genuine later break enters the sample, and a target whose discarded history is drawn from the same regime as the forecast period. Where both hold, a field-birthday audit that suppresses the spurious reset is worth 17.4 per cent of one-step forecast error.

![Figure 1. The forecasting cost of an artefact break.](../figures/fig_forecasting_demo.png)

Figure 1. The forecasting cost of an artefact break. Pseudo-real-time direct h-step forecasts of the Freddie serious-delinquency (ninety-days-or-more past due) share, evaluated 2014-02 to 2019-12. The schema-naive pipeline resets its estimation window at the 2014-02 artefact break in the monitored borrower-assistance predictor; the schema-aware pipeline, told by the field-birthday audit that 2014-02 is a 2020 backfill horizon, does not. One-step root mean squared forecast error rises 17.4 per cent under the naive reset, from 0.0264 to 0.0310, largest immediately after the reset and never closing. Estimation start 2011-01, a post-crisis same-regime window.

## 6 Robustness: the two pre-specified attacks and the weakened verdict

Both attacks were fixed before the break tests were run.

### 6.1 Attack 1: genuine-change contamination

The first attack is that a field is often born because the phenomenon it records appeared, in which case a break at the birthday is partly real. Every candidate event was classified from register documentation alone into the four categories of Section 4.3, producing 12 classification rows.

Five documented events are classified reporting_only and headline-eligible: the Freddie borrower-assistance and Estimated-Loan-to-Value fields, the Home Mortgage Disclosure 2018 expansion, the RdSAP-9.92 Energy Performance Certificate go-live, and the France DPE re-versioning, recorded as seven clean-set classification rows because the go-live spans three rows (mains_gas_flag; photo_supply; the glazed_area, glazed_type and heat_loss_corridor bundle). All four demonstrations sit in this clean set. A sixth reporting_only event, the Netherlands NTA 8800 switch, is documented but data-blocked and so cannot enter a computed headline, which is why the clean set is seven rows and not eight.

Two events are classified phenomenon_linked and are excluded. The Freddie payment-deferral flag records a deferred-payment plan that is itself a servicing solution rolled out in the window it records, disaster relief from 2017 and COVID deferral in 2020, so a break at its population start is partly real. This field was the antecedent paper's exemplar; it does not survive its own programme's classification discipline and is out of the headline here, which is the real cost of the attack. The Freddie delinquency-due-to-disaster field has material population beginning with the 2017 hurricane season, and the naive series conflates the 2020 disclosure backfill horizon with a recurring phenomenon, so it too is excluded, conservatively.

One bundle is classified lifecycle_mechanical and is a census refinement. The 14 Freddie fields first populated in 2000 and 2001, being liquidation outcomes, expenses and modification costs, are loan seasoning after the 1999 window opened rather than schema events. A field-birthday audit that read population histories without a lifecycle model would report 18 of the register's 32 fields as mid-window births, whereas the documented schema events number four releases.

Two events are classified undocumented and are measured but not inferred into the chronology: the Energy Performance Certificate tenure field, a 26-to-100 per cent ramp over 2012 to 2015 for which no dating document was found, and the six DPE silent births of Finding 4.

The effect on the headline is that all four demonstration fields survive, because each was pre-named from the clean set, but the Freddie clean set shrinks from four candidate instrument births to two: the payment-deferral and disaster fields leave it. Two of the classified events are phenomenon-linked, one is an undocumented ramp, and one is a lifecycle bundle.

### 6.2 Attack 2: backfill in both directions

The second attack is that retro-population defeats the birth-date reading. Each demonstration field passes. The Freddie assistance field shows the identical first populated month of 2014-01 across all 15 pre-horizon vintages, which a calendar disclosure predicts and a vintage artefact contradicts. The mains-gas flag has structural zeros across 2012 and 2013 on the full file, which full backfill would have erased. The France DPE habitable-floor-area field is structurally absent from the frozen old-register schema, so no retro-population is possible. The 2018 Home Mortgage Disclosure fields are structurally absent from the 2017 schema.

But the attack lands hard on the general method in three registers, and this is where population history alone fails. Table 2 gives the exhibits.

Table 2. Backfill breaks the population-history reading in three registers. In each case a documented schema event is invisible in, or is contradicted by, the population history, so the birth date cannot be read from population alone.

| Exhibit | Documented event | What population history shows |
|---|---|---|
| EPC uprn, uprn_source | added to the extract 2021-11 | 97 to 99 per cent populated in every lodgement year back to 2012 |
| DPE old-register latitude, longitude, geo_adresse | publication-time geocoding | flat 0.82 share across 2014 to 2021 lodgement years |
| Freddie zero_balance_removal_upb, delinquent_accrued_interest (Release 24, 2020-04), current_month_modification_cost (Release 28, 2021-07) | columns added 2020 to 2021, fully backfilled | population onsets 1999 to 2000; the schema events are invisible and a naive reading misdates them by two decades |

Partial backfill manufactures a false birthday, as the mid-ramp population of an enrichment field would if read naively; full backfill erases a true one, as the three Freddie columns show by appearing to be born two decades before their documented addition. The four demonstration breaks survive because each was screened against both failure modes, but the general population-history reading is broken by backfill in three of five registers, so the audit tool must join population histories to release documentation. This is a design requirement, not a caveat.

### 6.3 The verdict, stated plainly

The verdict on the named statistic is that it survives both attacks unchanged: all four pre-named demonstrations are clean, unbackfilled, reporting_only births, and the manufactured jumps of Table 1 stand. The verdict on the paper's census around that statistic is weakened, in three specific ways that the abstract carries. First, two of the four Freddie instrument births, including the antecedent paper's exemplar, are phenomenon-linked and leave the clean set. Second, population history alone cannot date schema events in three of five registers, so the audit tool is redefined as a join of population history to release documentation. Third, the Netherlands register remains data-unverified, so the cross-country claim is three countries, not four. The overall recorded outcome is weakened, not overturned: the demonstrations hold and the census shrinks. Table 3 records the scorecard.

Table 3. What survived and what weakened. Each claim is graded against the pre-specified attacks and the corrected detector reading.

| Claim | Status | Basis |
|---|---|---|
| Manufactured-break magnitude, one clean field per register | Survives | Table 1; both attacks passed |
| Forecasting cost of an artefact break (+17.4 per cent one-step RMSFE) | Survives | Finding 6; results/forecasting_demo.json |
| Same-construct within-register witnesses for EPC and DPE | Survives | Findings 1, 3 and 4 |
| Freddie birthday as the dominant break | Withdrawn | Secondary under every detector; identified by documentation and the structural zero |
| Population-history-alone dating | Weakened | Backfill breaks it in three of five registers; redefined as a join |
| Freddie clean instrument-birth count | Weakened | Four candidates reduce to two; two are phenomenon-linked |
| Four-country reach | Weakened | Netherlands blocked; three countries computed |
| Break-coincidence census rate (RQ2) | Deferred | Future work; series inventory not yet built |
| Generality framing | Recast | Four replications across a disclosure-design gradient, not a census |

The weight of the demonstration rests on magnitude, not on the permutation p-value, which is reported as an illustrative floor rather than as evidence. For the two persistent large-jump series the manufactured jumps are 71 and 98 percentage points against residual standard deviations of about 4 and 2 points, so the shifts are roughly 17 and 44 residual standard deviations. Because a permutation of raw values is exchangeable only under independent errors and is anti-conservative for persistent share series, a serial-correlation-robust check is added: a Newey-West heteroskedasticity-and-autocorrelation-consistent Wald test on a shift dummy at the documented break date, the asymptotic sup-F-at-a-known-break machinery of Andrews that the battery already cites [5]. The HAC Wald statistics are 10,085.6 for the Energy Performance Certificate mains-gas flag and 51,090.1 for the France DPE floor-area field, against a chi-square-with-one-degree-of-freedom five per cent threshold of 3.841, three to four orders of magnitude above it, so the break conclusion is independent of the serial-correlation assumption. Freddie is treated separately, because its manufactured jump is small and its permutation p is not serial-correlation-robust: the warrant for the Freddie birthday is not a break-test p at all but the structural zero, no active-assistance loan-month in 308,661,711 loan-months from 2000-01 to 2013-12, a Wilson 95 per cent upper bound of $1.2 \times 10^{-8}$, against 2.47 million assistance loan-months afterwards. The minimum detectable effect at 80 per cent power for a birthday jump in the ninety-days-past-due witness is 0.17 percentage points against the observed 1.03-point decline, so the witness is powered for the claim made of it.

## 7 Discussion and policy implications

### 7.1 How to date an administrative field birth

The operational lesson is that a field's first populated period is not its birth date and cannot be treated as one. The reliable procedure joins two sources. The first is the computed population history, field by field and period by period, which locates candidate discontinuities and, in a vintage-file register, permits the cross-vintage identity test that distinguishes a calendar disclosure from a cohort effect. The second is the register's release documentation, assembled release by release, which dates the schema event and reveals the backfill horizon that the population history cannot. Neither alone suffices: population history alone is defeated by backfill in both directions, as Section 6.2 shows, and documentation alone misses silent mid-version births and undocumented ramps, as Finding 4 and the tenure ramp show. The join is the instrument, and it is reusable across registers because both inputs are properties any published administrative register exposes.

### 7.2 Register-design lessons

The registers examined span a disclosure-design gradient, and the gradient has a clear reading. Silent mid-panel introductions, as in the mortgage-performance register, are the worst case: a field appears with no annotation and its backfill horizon is discoverable only from release notes dated years later. A documented one-stroke expansion, as in the mortgage-application register, is the best-behaved for detection because the schema break is announced, dated in advance by regulation, and total, so a user who consults the schema cannot mistake it. Explicit re-versioning, as in the French energy-certificate register, declares the seam in the dataset titles themselves, which is the strongest disclosure in the set, yet it neither prevents users from pooling by exact field name across generations nor prevents silent births inside the new version. The design implication for register operators is specific: annotate every field with its introduction date and its backfill horizon in machine-readable metadata, and never silently backfill a newly added column onto historical rows without a flag, because a fully backfilled column misdates its own birth by the length of the register.

### 7.3 A pre-flight checklist for forecasters

For anyone about to run a structural-break test or a break-triggered window reset on a series built from an administrative register, the following steps should be completed first, in order. They are a pre-registration protocol for the series, not a post-hoc robustness check.

1. Enumerate every field the series depends on, including every flag combined into a state variable, because a combined state inherits the start date of its latest-born flag.
2. Compute each field's population history period by period, on the current release and, where vintage files exist, across vintages.
3. Join the population history to the register's release documentation, release by release, and record for each field its documented introduction date and any backfill horizon.
4. Run the cross-vintage identity test where vintage files exist, to separate a calendar disclosure event from a cohort or lifecycle onset.
5. Classify each candidate event as reporting_only, phenomenon_linked, lifecycle_mechanical or undocumented, before any break test, and carry the classification with citations.
6. Where the phenomenon has an older same-construct representation in the register, carry it as a witness series and compare magnitudes, since at administrative sample sizes every movement is significant.
7. Only then admit the series to a break test or allow a detected break to reset an estimation window, down-weight history or trigger a regime signal, and use field-presence shares rather than record volumes at a re-versioning seam, because seam-month volume carries genuine anticipation effects.

A break detected near a schema event that has not cleared these steps must be reconciled with the chronology before it is acted on, because otherwise a measurement event is mistaken for an economic one, and Finding 6 shows the mistake carries an out-of-sample forecast cost.

## 8 Conclusion

A structural-break test locates when a process changed; it cannot see whether the data existed to be measured. On four administrative registers in three countries, a naive series that pools a register across the introduction of one of its own fields manufactures a break at the field's documented birth date, and the standard battery certifies it: manufactured jumps of +0.23, +15.25, +71.21 and +97.86 percentage points against documented true changes of zero, at a permutation p-value of 0.0001 at the floor in the three testable registers. We then show the cost is not confined to inference: a forecaster who monitors a born field and resets an estimation window at its artefact break raises one-step out-of-sample forecast error for the serious-delinquency rate by 17.4 per cent, an error a field-birthday audit removes. All four demonstrations survive both pre-specified attacks. The census around them does not survive intact, and we report it at its weakened outcome: two of four instrument births in the mortgage-performance register, including the field an antecedent paper used as its exemplar, are phenomenon-linked and leave the clean set; population history alone cannot date schema events in three of five registers, because backfill manufactures false birthdays and erases true ones, so the audit tool is a join of population history to release documentation; and the Netherlands arm is documented but unverified, so the reach is three countries, not four. On the mortgage-performance register the birthday is not even the dominant break, since every standard detector ranks the genuine 2020 assistance surge first, so only a schema chronology separates the manufactured break from the real one. The pre-registered break-coincidence census is not delivered and is not claimed. What is delivered is a measured forecasting cost, a cross-register demonstration that administrative field histories generate the structural change forecasters detect, and a stated method for dating those births that joins population history to release documentation rather than relying on the population history alone that its own second attack defeats.

## References

[1] Pesaran, M. H., and Timmermann, A. (2007). Selection of estimation window in the presence of breaks. Journal of Econometrics, 137(1), 134-161. DOI 10.1016/j.jeconom.2006.03.010.

[2] Rossi, B. (2013). Advances in forecasting under instability. In G. Elliott and A. Timmermann (eds.), Handbook of Economic Forecasting, Volume 2B, 1203-1324. Elsevier. DOI 10.1016/B978-0-444-62731-5.00021-X.

[3] Clements, M. P., and Hendry, D. F. (1998). Forecasting Economic Time Series. Cambridge University Press. DOI 10.1017/CBO9780511599286.

[4] Zhane, K. (2026). Administrative field population histories as a measurement instrument: the field-birthday pathology in a mortgage-performance panel. Working paper (this programme), reference UK-M4.

[5] Andrews, D. W. K. (1993). Tests for parameter instability and structural change with unknown change point. Econometrica, 61(4), 821-856. DOI 10.2307/2951764.

[6] Bai, J., and Perron, P. (1998). Estimating and testing linear models with multiple structural changes. Econometrica, 66(1), 47-78. DOI 10.2307/2998540.

[7] Bai, J., and Perron, P. (2003). Computation and analysis of multiple structural change models. Journal of Applied Econometrics, 18(1), 1-22. DOI 10.1002/jae.659.

[8] Bai, J. (1997). Estimating multiple breaks one at a time. Econometric Theory, 13(3), 315-352. DOI 10.1017/S0266466600005831.

[9] Brown, R. L., Durbin, J., and Evans, J. M. (1975). Techniques for testing the constancy of regression relationships over time. Journal of the Royal Statistical Society, Series B, 37(2), 149-163. DOI 10.1111/j.2517-6161.1975.tb01532.x.

[10] Ploberger, W., and Krämer, W. (1992). The CUSUM test with OLS residuals. Econometrica, 60(2), 271-285. DOI 10.2307/2951597.

[11] Zeileis, A., Leisch, F., Hornik, K., and Kleiber, C. (2002). strucchange: An R package for testing for structural change in linear regression models. Journal of Statistical Software, 7(2), 1-38. DOI 10.18637/jss.v007.i02.

[12] Croushore, D., and Stark, T. (2001). A real-time data set for macroeconomists. Journal of Econometrics, 105(1), 111-130. DOI 10.1016/S0304-4076(01)00072-0.

[13] Orphanides, A., and van Norden, S. (2002). The unreliability of output-gap estimates in real time. Review of Economics and Statistics, 84(4), 569-583. DOI 10.1162/003465302760556422.

[14] Sjøberg, D. (1993). Quantifying schema evolution. Information and Software Technology, 35(1), 35-44. DOI 10.1016/0950-5849(93)90027-Z.

[15] Rahm, E., and Do, H. H. (2000). Data cleaning: Problems and current approaches. IEEE Data Engineering Bulletin, 23(4), 3-13. http://sites.computer.org/debull/A00dec/A00DEC-CD.pdf.

[16] Freddie Mac (2026). Single-Family Loan-Level Dataset: General User Guide and Release Notes, January 2026 edition. https://www.freddiemac.com/fmac-resources/research/pdf/release_notes.pdf (retrieved 2026-07-24).

[17] Ministry of Housing, Communities and Local Government. Energy Performance of Buildings Data: England and Wales, open data service; UPRN fields added to the published extract November 2021. https://get-energy-performance-data.communities.gov.uk/guidance (retrieved 2026-07-24).

[18] Consumer Financial Protection Bureau (2015). Home Mortgage Disclosure (Regulation C) final rule, 80 FR 66128, 28 October 2015. https://www.federalregister.gov/documents/2015/10/28/2015-26607/home-mortgage-disclosure-regulation-c

[19] ADEME. Diagnostics de performance énergétique, open data: DPE Logements avant juillet 2021 (https://data.ademe.fr/datasets/dpe-france) and DPE Logements existants depuis juillet 2021 (https://data.ademe.fr/datasets/dpe03existant), data-fair API (retrieved 2026-07-23/24).

[20] Rijksdienst voor Ondernemend Nederland (RVO). NTA 8800: energy labels registered from 1 January 2021 calculated under NTA 8800 in kWh/m2/yr; earlier labels under EI/EPC methodologies. https://www.rvo.nl/onderwerpen/wetten-en-regels-gebouwen/energielabel-woningen/verschillen-overgang-tussen-nen-7120-en

[21] BRE (2013). SAP 2012: The Government's Standard Assessment Procedure for Energy Rating of Dwellings, version 9.92. https://files.bregroup.com/SAP/SAP-2012_9-92.pdf (retrieved 2026-07-24).

[22] BRE (2015, 2016). RdSAP Conventions for RdSAP 9.92, version 8.1 (August 2015) and version 9.0 (August 2016). https://files.bregroup.com/bre-co-uk-file-library-copy/filelibrary/SAP/2012/RdSAP-Conventions.pdf (retrieved 2026-07-24).

[23] London EPC. Changes to the EPC process, 8 December 2014 (extra measurements and photographs mandatory). https://www.london-epc.co.uk/changes-epc-process/ (retrieved 2026-07-24; secondary source, the computed monthly series dates the go-live independently).

[24] République française (2021). Arrêté du 31 mars 2021 relatif aux méthodes et procédures applicables au diagnostic de performance énergétique, JORF, applicable 1 July 2021. https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043353381

[25] Federal Financial Institutions Examination Council and Consumer Financial Protection Bureau. Public LAR data fields documentation (2018 onwards schema). https://ffiec.cfpb.gov/documentation/publications/loan-level-datasets/lar-data-fields

[26] Consumer Financial Protection Bureau. Regulation C, 12 CFR Part 1003, partial exemptions under the Economic Growth, Regulatory Relief, and Consumer Protection Act (2018), reflected as Exempt tokens in the public LAR. https://www.consumerfinance.gov/rules-policy/regulations/1003/

[27] Diebold, F. X., and Mariano, R. S. (1995). Comparing predictive accuracy. Journal of Business and Economic Statistics, 13(3), 253-263. DOI 10.1080/07350015.1995.10524599.

## Appendix

### Appendix A. Schema chronology

Table A1 gives the documented schema events, their computed population starts, and the classification of Section 4.3. Freddie population starts are backfill horizons of disclosure events dated years later, identical across all 27 vintages.

Table A1. Documented schema events and computed population starts by register.

| Register | Event and documentation | Fields | Computed population start | Class |
|---|---|---|---|---|
| Freddie SFLLD | Release 25, September 2020: disclosure of disaster delinquency, borrower payment-relief option and deferred-payment-plan flag, backfilled | delinquency_due_to_disaster; borrower_assistance_status_code; payment_deferral_flag | 2014-04; 2014-01; 2016-11 | reporting_only (assistance); phenomenon_linked (deferral, disaster) |
| Freddie SFLLD | Release 21, October 2018: Estimated LTV for cycles on or after April 2017 | estimated_loan_to_value | 2017-04 | reporting_only |
| Freddie SFLLD | Release 24, April 2020: Removal UPB and Delinquent Accrued Interest amounts, fully backfilled | zero_balance_removal_upb; delinquent_accrued_interest | 1999; 2000 | backfill exhibit (event invisible) |
| Freddie SFLLD | Release 28, July 2021: monthly modification cost, fully backfilled | current_month_modification_cost | 2000 | backfill exhibit (event invisible) |
| HMDA LAR | Regulation C final rule, 80 FR 66128, adopted 2015-10, effective 2018-01-01 | 59 fields born 2018 (incl. applicant_age_above_62) | 2018 | reporting_only |
| UK EPC | RdSAP 2012 (9.92) go-live, 8 December 2014 | mains_gas_flag; photo_supply; glazed_area; glazed_type; heat_loss_corridor | 2014-12 | reporting_only |
| UK EPC | UPRN added to published extract, November 2021, backfilled | uprn; uprn_source | populated from 2012 | backfill exhibit (event invisible) |
| UK EPC | undocumented ramp | tenure | ramp 2012-2015 | undocumented |
| FR DPE | re-versioning, arrêté 2021-03-31, applicable 2021-07-01 | 22-field schema replaced by 230-field schema | 2021-07 | reporting_only |
| FR DPE | six silent births after the 2021 re-versioning, no schema annotation | numero_dpe_immeuble_associe, facteur_couverture_solaire_n1, cop_generateur_n1_ecs_n1, type_energie_climatisation (2022); surface_totale_capteurs_pv (2024); nombre_module (2026) | 2022-2026 | undocumented |
| NL EP-Online | NTA 8800 methodology switch, 2021-01-01 (documented; data blocked) | methodology switch | 2021-01 | reporting_only (blocked) |

### Appendix B. Field-matrix summary

Table B1 summarises the full-file and full-register field counts.

Table B1. Field-matrix summary by register.

| Register | Fields (schema) | Mid-window population onsets | Documented schema births | Notes |
|---|---:|---:|---:|---|
| Freddie SFLLD | 32 | 18 | 4 releases | 14 of the 18 onsets are lifecycle_mechanical (2000-2001 liquidation and cost fields) |
| UK EPC | 93 | 5 full-file births | 5 (one RdSAP 9.92 event) | mains_gas_flag, photo_supply, glazed_area, glazed_type, heat_loss_corridor |
| HMDA LAR (DC) | 46 (2017) to 99 (2018) | 59 born, 5 die | 59 (one rule) | 30 renames conservatively counted as continuations, so 59 is a floor |
| FR DPE | 22 to 230 | 6 silent post-2021 births | 1 re-versioning | 219 queryable, 11 description fields unqueryable; 3 substantive names survive |

### Appendix C. Per-register detector rankings

Table C1 gives the global battery for the three monthly registers. The Home Mortgage Disclosure register has two annual points and hosts no battery.

Table C1. Global detection battery by register. Binary-segmentation breaks are reported in detection order, root split first; the F for each is computed on its own subsample and is not comparable across recursion levels, so no cross-level ranking is given. The CUSUM column gives the statistic and its arg-max month.

| Register | Binseg breaks in detection order (F on own subsample, month) | Single-shift sup-F (month) | OLS-CUSUM (stat, arg-max) | Dominant break |
|---|---|---|---|---|
| Freddie SFLLD | root 146.6 (2020-04); then 1280.1 (2014-02, on the pre-COVID child subsample); 257.3 (2021-08) | 146.6 (2020-04) | 4.03 (2020-03) | 2020-04 COVID surge; the 2014-02 birthday is a secondary break (local sup-F 760.5) |
| UK EPC | root 7405.9 (2014-12); then 21.4 (2014-05); 28.8 (2016-09) | 7405.9 (2014-12) | 5.05 (2014-12) | 2014-12 birthday |
| France DPE | root 148628.1 (2021-07); then 4.5 (2024-07) | 148628.1 (2021-07) | 6.08 (2021-06) | 2021-07 birthday |

The local batteries, on windows centred on each documented event, give sup-F 760.5 at 2014-02 (Freddie, 2011-01 to 2016-12), sup-F 4878.7 at 2014-12 (EPC, 2012-04 to 2017-11) and sup-F 35527.6 at 2021-07 (DPE, 2018-07 to 2024-06), each at a permutation p of 0.0001. Witness batteries on the same local windows give sup-F 303.0 with a 1.03-point decline breaking at 2013-10 (Freddie ninety-days-past-due), sup-F 254.1 with a 0.67-point rise (Freddie modification flag), sup-F 57.8 with a 3.26-point decline breaking at 2016-07 (EPC mains gas in the main-heating description) and sup-F 119.6 with a 1.79-point decline breaking at 2022-10 (DPE floor area under either name). The Freddie single-shift sup-F, the CUSUM and the binary-segmentation root split all select the genuine 2020 assistance surge rather than the 2014 birthday; the birthday is a secondary break, and the release documentation, not any detector, is what identifies it.

### Appendix D. Provenance

Table D1. Data provenance. No accounts were created and no walls were bypassed; the 2 GB per-paper cap was not touched.

| Register | Country | Access | Extent | Retrieved |
|---|---|---|---|---|
| Freddie Mac SFLLD | US | on disk | 27 vintages, 725,256,288 loan-months | on disk (2006Q3 identification vintage re-run cross-vintage at G1) |
| UK EPC domestic | UK | on disk | 15 year files, 23,568,263 certificates | on disk |
| HMDA LAR (DC) | US | open download | 2017 and 2018, 62,272 records | 2026-07-23 |
| France DPE (ADEME) | FR | open aggregation API | both generations, 27,413,222 records | 2026-07-23/24 |
| NL EP-Online | NL | blocked user-side | HTTP 401 without a free API key | probed 2026-07-23 |
