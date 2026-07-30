# Structural Breaks with Birthdays: A Five-Register Demonstration That Administrative Field Histories Manufacture Detected Regime Change, a Dating Method, and a Measured Forecast Cost
Target journal: International Journal of Forecasting (ladder: Data & Policy, Journal of Official Statistics)
Manuscript type: Full-length research article (measurement for forecasting)
Status: Draft for submission. Every reported figure is produced by a deterministic seeded pipeline on the full on-disk registers and live open aggregation APIs and is frozen in the project results file. The two attacks were pre-specified; their outcome is reported at its true, weakened value, and the pre-registered census claim is withdrawn rather than restated.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

A structural-break test asks when a data-generating process changed; it cannot ask whether the data existed. When an administrative register gains a field mid-panel and an analyst pools it by field name, coalescing pre-birth missingness to absent manufactures a level shift that sup-F, CUSUM and binary segmentation all certify. We demonstrate this on five registers in four countries, computed at full file or full register (725,256,288 mortgage loan-months; 23,568,263 English and Welsh, 27,413,222 French and 6,185,693 Dutch energy certificates; 62,272 mortgage applications). For one field per register, pre-named before any test, the apparent change at the documented schema date runs from +0.23 percentage points, the least favourable cut, to +97.86, against a documented true change of zero witnessed within the register. Two attacks were pre-specified and both bite. The demonstrations survive: each is a reporting-only birth and none is backfilled. The Dutch register lets the classification be tested rather than merely documented, because it stamps the calculation method on every certificate and its transition month carries both methods at once: the born fields' populated share equals the month's new-method share in all 120 months to a maximum absolute deviation of 0.0000 percentage points, so the birth is a function of the instrument and not of the dwelling. It also supplies the paper's only field death, two performance indices retired by the same event that births ten others. The census around them is weakened. Two of four candidate births in the mortgage register, including this programme's own antecedent's exemplar, are phenomenon-linked and leave the clean set; backfill defeats population-history dating in three of five registers, in both directions, so the audit tool is redefined as a join of population history to release documentation; and in the least favourable register no detector ranks the birthday first, the dominant break being the genuine 2020 pandemic surge. We price the artefact out of sample: resetting an estimation window at it raises one-step forecast error by 17.4 per cent, a difference not significant at conventional levels (Diebold-Mariano 1.58, one-sided p about 0.06) and sign-reversing when the discarded window spans the 2008 crisis. The pre-registered break-coincidence census is not delivered and is not claimed.

## 1 Introduction

A structural-break test asks when the data-generating process changed. It cannot ask whether the data existed. Applied econometrics on administrative panels routinely runs the first test while assuming an answer to the second, and the assumption is that the columns of the register are older than the behaviour they record. When that assumption fails, when a field is introduced to a register partway through the calendar window and the analyst pools the register into a single long series by field name, the pre-introduction rows are missing rather than zero, and the near-universal pipeline convention of coalescing missing to absent turns the field's administrative birth into a level shift. A sup-F test, a cumulative-sum test, or a binary-segmentation search will find a break at that date and place it correctly to the month. The break is real in the series and absent in the world.

This matters for forecasting specifically, and not only for inference. Forecasting models locate breaks in order to reset estimation windows, to down-weight pre-break data, and to signal that a new regime has begun. The classical window-selection rule trades the bias of pre-break data against the variance of a short window [1]; the modern refinements choose the window by cross-validated out-of-sample criteria or by optimally weighting pre-break observations rather than discarding them [2, 3]; the wider survey of forecasting under instability treats detected breaks as the input to window selection, discounting and model averaging [4]; and deterministic shifts remain the dominant identified source of systematic forecast failure [5]. Every one of these procedures takes the location of a detected break as an input. None of them asks whether the break is a property of the economy or of the measurement instrument. A break at a field's administrative birthday is therefore not a harmless nuisance but an input error at precisely the point where these procedures are most sensitive.

The general idea that break detection must be conditioned on the instrument's documented history is not new, and we do not claim it. Climate homogenization has, for two decades, joined statistical changepoint detection to station metadata so that instrument swaps, relocations and observing-practice changes are attributed rather than interpreted as climate [6]. Official statistics has an equally mature programme that models a survey redesign as an explicit intervention and estimates the discontinuity the instrument change injects into the published series [7]. What has not been done, and what this paper supplies, is the administrative-register case, in which the difficulty is not that a series shifts level at a documented instrument event but that the series does not exist before it. The cell is absent, the pipeline invents a value for it, and the manufactured contrast is therefore measured against a documented true change of exactly zero rather than against an unknown true level shift. That distinction changes the identification problem, the dating problem and the remedy, and it is the axis on which this paper's contribution turns.

An antecedent study in this programme established the pathology on a single mortgage-performance panel, showing that an administrative field's population history is itself a measurement instrument and that any state variable built by combining flags inherits the start date of its latest-born flag [8]. This paper replicates and extends that finding across registers and countries, prices it in out-of-sample forecast loss, and converts an informal check into a stated method. We make three contributions and claim no more than three. The first is a forecasting-cost demonstration: in a pseudo-real-time exercise on the mortgage-performance panel, an artefact break in a monitored predictor triggers a textbook estimation-window reset that raises one-step out-of-sample forecast error for the serious-delinquency rate by 17.4 per cent against an analyst warned by a field-birthday audit, with the significance and the sign-reversal conditions disclosed. The second is five independent replications of the underlying artefact across a disclosure-design gradient, four break-tested registers and one two-point discontinuity, in four countries, each with a documented schema event whose true effect on the recorded phenomenon is zero and a naive pooled series that manufactures a break at the event, with magnitudes from +0.23 to +97.86 percentage points. The third is a redefined audit method for dating administrative field births, and it is the honest residue of the paper after its own pre-specified attacks: not population history alone, which backfill defeats in both directions, but a join of computed population histories to release documentation.

We are explicit from the outset about what the attacks cost, because the cost is the finding. The pre-registered census claim, a break-coincidence rate across all detected breaks in user-facing register series, is not delivered here and is not claimed anywhere in this paper; it is deferred, and its multiple-testing arithmetic is specified but not executed. Two of the four candidate instrument births in the mortgage-performance register, including the field the antecedent paper leaned on, turn out to be linked to the phenomenon they record and are removed from the clean set. Population history alone misdates schema events in three of the five registers examined, in both directions, which is the negative result that forces the method claim. The Dutch register, the one leg not published under an open licence, is analysed and reported as aggregates only. And in the least favourable register the manufactured break is not the loudest signal in the series: every standard detector ranks a genuine pandemic-era surge above it, so only the release chronology separates the two. These are stated in the abstract and carried through every section.

The paper proceeds as follows. Section 2 positions the work against the instrument-event literatures it joins rather than claims, the break-testing literature it uses, the forecasting-under-breaks literature it contributes an input error to, the schema-evolution and documentation literature it bridges, and the finance term whose name it borrows and whose mechanism it does not share. Section 3 documents the five computed registers, with the international provenance and the French translation mapping. Section 4 fixes the abstract-carrying statistic, the detection battery, the classification discipline and the forecasting design, all before any test is run. Section 5 reports the results, with the two pre-specified attacks and their weakened verdict placed immediately after the headline rather than buried in a robustness annex. Section 6 draws the dating, register-design and forecasting lessons and states the limitations. Section 7 concludes.

## 2 Related work and position

### 2.1 Instrument events and their measured discontinuities: the literatures this paper joins

The claim that a documented change in the measurement instrument can produce what looks like a change in the phenomenon is well established in at least four literatures, and an earlier draft of this paper wrongly asserted that no literature conditions break detection on the instrument's history. That assertion is false and is withdrawn. We position this work as the administrative-register counterpart to those programmes, and we state the delta to each.

Climate homogenization is the mature case. Pairwise-comparison homogenization detects documented and undocumented changepoints in station temperature series and attributes or corrects them by joining statistical break detection to station metadata: instrument swaps, relocations, changes in observing practice [6]. The logic is exactly this paper's redefined tool: break detection is not trustworthy without the instrument's documented history, and the documentation shortens the search window for the break. A blind benchmarking exercise then evaluated homogenization algorithms against series carrying known inserted inhomogeneities, which is a controlled census of detector performance against a ground-truth event chronology [9]. Our detector battery, run against a documented schema chronology, is the register analogue. The delta is that the climate inhomogeneities are level shifts in a series that exists on both sides of the event; in a register, the observation does not exist before the event, so the pre-period value is not mismeasured but fabricated by the pipeline.

Official statistics supplies the second case and the closest twin of the headline. Intervention analysis with state-space models measures the discontinuity that a survey redesign puts into a published series, separating instrument effect from real change [7], and the programme is live: a current-decade study quantifies the discontinuity injected by a change in data-collection mode on a national passenger survey, with parallel-run and time-series machinery [10]. The agenda of measuring the instrument event rather than the phenomenon is publishing in journals of record, which raises rather than lowers the bar for novelty here. The delta is twofold. Their series exists on both sides of the event, and their event date is known and exogenous; our cell does not exist before the event, and our event date is itself contested, because backfill can erase it or manufacture a false one.

The third case is the interrupted-time-series literature on coding transitions in health data. The change from the ninth to the tenth revision of the clinical modification of the international classification of diseases, on 1 October 2015, produces artefactual jumps in injury-hospitalisation trends, and analyses spanning the transition do not reflect real change [11]. A companion demonstration shows an immediate uptick in drug-overdose case capture attributable to code-set expansion rather than to any change in overdose incidence [12], which is the closest published statement of this paper's core mechanism outside the register-schema framing: more fields at a stroke means more measured phenomenon. That is the same event class as the 2018 mortgage-application expansion and the July 2021 French re-versioning studied here. The delta is that those studies treat a single event in a single domain, with the event date known a priori; they make no attempt to date the event from the data, run no backfill test, and price nothing out of sample.

The fourth case is health informatics. Temporal-variability analysis detects abrupt shifts in a large electronic health record over seven years and attributes them to documented administrative and process interventions rather than to clinical change [13], and an open-source tool now ships that plots per-variable distributions over calendar time to expose dataset shifts before reuse [14]. That tool is the closest existing artefact to the field-birthday audit proposed here, and it is already released, documented and cited. The delta is precise and is forced by this paper's own second attack: a population-history plot alone is exactly what backfill defeats in three of five registers, so the audit we propose is a join of population history to release documentation, not a population-history plot. Separately, the canonical statement that the presence and timing of a measurement, independent of its value, carries predictive signal because it encodes the recording process rather than the patient [15] is the general form of this paper's structural-zero argument: no assistance code appears in 308,661,711 loan-months, and the zero encodes the register's disclosure history rather than borrower behaviour.

Finally, the theory of register-based statistics gives this work a formal home. A two-phase measurement-error framework for registers and data integration [16] supplies the vocabulary in which the register is an instrument with its own error structure rather than a window onto the population, which is the assumption every naive pooled series violates.

### 2.2 The break-testing battery this paper uses

The detection battery is standard and we adopt it without modification, which is the point: the artefact is visible to, and certified by, the tools a careful analyst would already use. The single-break test with an unknown change point is the Andrews sup-F, which takes the sequence of Chow statistics over candidate break fractions and reports the supremum over a trimmed interval [17]. Multiple breaks are estimated by the global procedure of Bai and Perron and, in the sequential form used here, by binary segmentation, which locates the dominant break, splits the sample there and recurses [18, 19, 20]. Constancy is cross-checked by the cumulative-sum test on ordinary-least-squares residuals in the formulations of Brown, Durbin and Evans and of Ploberger and Krämer [21, 22]. All of these are implemented as in the standard structural-change tooling [23]. These tests assume a fixed observation scheme and ask whether the process changed within it. The manufactured breaks reported below are true positives of those tests and false positives about the world, and no test in the battery can separate the two without an external chronology.

### 2.3 Forecasting under breaks and real-time data

The forecasting literature treats structural breaks as first-order for out-of-sample accuracy, and it is here that the artefact does damage rather than merely mislead. The optimal estimation window in the presence of a break is not the full sample [1]; window length can be chosen by cross-validation for out-of-sample forecasting with time-varying parameters [2]; and pre-break observations can be optimally weighted rather than discarded [3]. Real-time machinery exists for declaring that a forecasting model has broken down [24], which is exactly the decision a schema-naive analyst makes when the artefact fires. A parallel strand treats forecasting when the observed data mismeasure the state [25]. All of this is value-side: the series exists, and its values are wrong, noisy, revised or regime-shifted. None of it entertains a cell that did not exist, and none prices a false break in forecast loss. Section 5.8 does exactly that, and it is why the paper is aimed at a forecasting journal rather than a data-quality one.

The real-time-data literature is the closest methodological neighbour on the measurement side and defines the complement. Real-time data sets show that published macroeconomic series are revised repeatedly after first release, so the value in a cell at forecast time differs from its final value [26], and decisions taken on real-time values can be sharply wrong because of those revisions [27]. That is a value-side account of measurement: the cell exists and its number changes across vintages. The field-birthday pathology is the schema-side complement: the number does not change, the cell itself does not exist before a schema event, and a naive pool of the register manufactures a value where there was no cell. The two problems are orthogonal and additive, and a forecaster working on administrative microdata is exposed to both.

### 2.4 Schema evolution, data validation and dataset documentation

The database and information-systems literature has documented for three decades that operational schemas drift: fields are added, renamed, redefined and retired over the life of a system, and downstream consumers must reconcile versions [28]. The modern form of that work measures schema births and deaths across real long-lived databases, literally in birth-and-death language, and characterises the statistical regularities of attribute addition [29, 30]. Cleaning and integrating the resulting data is an established problem [31], and production machine-learning systems now ship continuous data-validation components that compare each new batch against an inferred schema and raise anomalies, including newly appearing and disappearing features [32]. The documentation literature argues in parallel that a dataset must ship its provenance, in a standard machine-readable form, so that a downstream user can see how it was collected and how it has changed [33]. This body of work characterises schema change as an engineering, integration and governance cost. It does not connect schema drift to econometric break detection, and it does not ask what a schema event does to a published statistical finding or to an out-of-sample forecast computed on the pooled register. That bridge is the one this paper builds, and the documentation literature is the natural home for its policy recommendation in Section 6.3.

### 2.5 Backfill: the same word, a different mechanism

The second attack in this paper is named backfill, and the word is already owned in finance with a different mechanism, so we state the distinction before using it. Backfill or instant-history bias in fund databases arises when a fund enters the database and the vendor retro-populates its prior track record, so the observed history is not the history that was observable, and the surviving record is selected [34, 35]. That is selective retro-population of rows, and it biases a level. What this paper calls backfill is complete retro-population of a column: the register adds a field and fills it for every historical row, or fails to, and the consequence is not a biased level but a fabricated or erased event date. The mortgage register's Releases 24 and 28 add columns in 2020 and 2021 that population history dates to 1999 and 2000, a misdating of two decades; the English and Welsh certificate register adds a property-reference field to its published extract in November 2021 and 98.7 per cent of 2012 lodgements already carry one. A credit or finance referee who reads the finance mechanism into this paper's usage will look for a selection bias that is not there.

### 2.6 The registers' own data-quality literatures and their downstream users

Two of the registers audited here already have data-quality literatures, and a referee will expect them. The measurement error on English and Welsh certificate ratings has been quantified at assessor and software level, with the assessment-methodology version named as one source of variation [36], and an independent audit catalogues errors in the certificate database [37]. Neither computes field population histories, neither dates a schema go-live from the data, and neither runs a break test, which is the space this paper occupies on that register.

The French register likewise has current downstream users whose estimation windows straddle the July 2021 re-versioning: hedonic valuation of energy-efficiency labels in the French housing market [38] and work on label misreporting and heuristic hedonic models [39]. These are the concrete instances of the practice this paper warns about, namely pooling by field name across register generations, and they are evidence that the audited literature is real and current rather than hypothetical. We state plainly that we have not examined their variable construction and do not assert that either made the specific error; they establish that the exposure exists.

### 2.7 The delta, stated as five claims

What survives the scan above, and what this paper claims, is five-fold.

First, non-existence rather than bias. In every neighbour above, the series exists on both sides of the instrument event and the event shifts its level. Here the cell does not exist before the birthday, so the coalesce-to-absent that dataframe and SQL pipelines perform by default fabricates the pre-period value. This is why the manufactured jump can be measured against a documented true change of exactly zero and witnessed within the register: the older distress and modification flags in the mortgage register, the naming of mains gas in the older main-heating description field, the floor area recorded under either French generation's field name. It is also why the sharpest single contrast in the paper is an event-study of zero assistance loan-months in 308,661,711 against 2,469,037 afterwards, a contrast no homogenization or intervention-analysis design can construct because it requires the pre-period observation to be absent rather than merely different.

Second, the negative result that nobody else has needed. Every neighbour assumes the event date is exogenously known from metadata. We tested whether the data can date the event and report that in three of five registers it cannot, in both directions: full backfill makes two documented mortgage-register releases invisible and misdates them by two decades, while partial or publication-time enrichment manufactures false birthdays in the English and Welsh property-reference field and in the French geocoding fields. That converts the artefact into a method claim, and it is what differentiates the proposed audit from an existing dataset-shift plotting tool [14], which is a population-history plot and is therefore exactly what this attack defeats.

Third, a pre-specified reverse-timing discipline with a cost actually paid. The neighbours do not need such a discipline because coding transitions and survey redesigns are exogenous by construction. A register field, by contrast, is often born because the phenomenon it records appeared. We classified every candidate event from documentation alone before any test, excluded two phenomenon-linked mortgage fields and a fourteen-field lifecycle bundle, and thereby collapsed a naive count of 18 mid-window births among 32 fields to four documented releases. The discipline cost us our own antecedent's exemplar, and that self-correction is evidence that the discipline binds rather than decorates.

Fourth, the artefact is priced out of sample. No neighbour prices a false break in forecast loss. The window-selection literature takes the detected break as a true input [1, 2, 3]. We show that a real-time analyst reacting to a manufactured 2014 break loses 17.4 per cent of one-step root mean squared forecast error and 8.5 per cent of mean absolute forecast error against a schema-aware analyst, robust to horizon and estimation start, with the significance and the sign-reversal conditions disclosed. That is the forecasting anchor and it is unoccupied.

Fifth, scale and least-favourable honesty. Five registers, four countries, computed at full file or full register rather than sampled, and an abstract that carries the worst case rather than the best. In that worst case, the mortgage register, no standard detector ranks the birthday first; the dominant break under all three detectors is the genuine 2020 pandemic assistance surge. We treat that as the strongest form of the thesis rather than as a weakness to hide: when a manufactured break and a genuine break share a window, no ranking of F statistics can tell them apart, and only the release chronology can.

Relative to the antecedent within this programme [8], the delta is threefold: that study was a single-register result and this is a five-register, four-country replication with a measured forecasting cost; that study read population history as the dating instrument and this study shows, through its own attack, that population history alone is defeated by backfill; and that study used the mortgage payment-deferral field as its exemplar, which the present classification discipline reclassifies as phenomenon-linked and removes from the clean set. The novelty rests on the forecasting cost, the cross-register replication and the redefined audit method, and never on discovering a documented schema change, all of which are public record. Consistent with the programme's novelty discipline, we do not claim the break-coincidence census that would require a downstream-literature series inventory.

## 3 Data

Five registers were targeted and all five were computed on their full contents or full-register aggregations. Provenance is in Table D1. No accounts were created, no walls were bypassed, and no new bulk data was downloaded beyond the two small mortgage-application files: the mortgage-performance and energy-certificate registers were read from disk and the French register was queried through its open aggregation API.

The Freddie Mac Single-Family Loan-Level Dataset was read as 27 origination-year vintages, one third-quarter file per year from 1999 to 2025, comprising 725,256,288 loan-months on disk. The monthly performance records carry a fixed core schema onto which reporting fields have been added over successive releases, documented in the register's own release notes [40]. The full-quarter file set would add nothing to calendar coverage, and the vintage list is recorded in the machine-readable outputs. This is the silent-mid-panel-introduction end of the disclosure-design gradient: fields appear with no annotation in the data and their true introduction dates are recoverable only from release notes published years later.

The United Kingdom Energy Performance Certificate domestic register for England and Wales, published as an open-data service [41], was read as 15 lodgement-year files covering 2012 to 2026, comprising 23,568,263 certificates on a uniform 93-column schema. The register changes with the assessment methodology rather than with a single announced reform, and it also carries publication-time enrichments applied retrospectively to historical certificates, which makes it the paper's cleanest example of backfill in the birthday-manufacturing direction.

The Home Mortgage Disclosure Act public Loan/Application Register was read for the District of Columbia for 2017 and 2018, 62,272 records in total, under the national reporting schema set by the 2015 Regulation C final rule [42]. The District was chosen as a small jurisdiction deliberately. The schema census is national by construction, because the reporting schema is national, while the populated shares are District-of-Columbia shares, and we label them as such throughout. This is the documented-one-stroke-expansion end of the gradient: dozens of fields are born on a single date fixed by regulation years in advance.

The France DPE register published by ADEME was queried through its data-fair aggregation API [43] for both generations, the register in force before July 2021 and the register in force since, covering 27,413,222 records with no row-level sampling: 10,728,950 records and 22 fields in the old generation, and 15,280,141 existing-dwelling plus 1,404,131 new-build records on a 230-field schema in the new one. This is the explicit-re-versioning end of the gradient, and the best disclosure design in the set: the register declares the seam in its own dataset titles. Original French field names are retained throughout, with a translation mapping recorded in the machine-readable outputs. The key terms used in this paper are date_etablissement_dpe, the date the certificate was established; surface_habitable_logement, the habitable floor area of the dwelling; and surface_thermique_lot, the thermal floor area of the lot, which is the older generation's name for the same underlying quantity. Field names for the six silent post-reform births in Section 5.6 translate as the associated building certificate number, the solar-coverage factor of the primary generator, the coefficient of performance of the primary domestic-hot-water generator, the cooling energy type, the total photovoltaic collector area and the module count.

The Netherlands EP-Online register, the national register of energy labels operated for the Ministry of the Interior, was read as the monthly complete file published on 1 July 2026: 6,185,693 certificates on a 42-column schema over 120 registration months from July 2016. Access requires a free, instantly issued personal key, which is held outside the repository and read at run time, and the register is published under no open licence, so its rows are analysed and reported as aggregates and derived statistics and are never redistributed; readers who require strictly open provenance should discount this leg accordingly. The NTA 8800 methodology switch of 1 January 2021, under which labels registered from that date are calculated on a new basis while earlier labels rest on the previous methodologies, is documented by the responsible agency [44]. This register sits at a fifth position on the disclosure-design gradient and it is the best of the five: it does not merely announce its methodology change, it stamps the calculation method and release used on every individual certificate, so the instrument version travels with the observation. Two properties of the file bound the analysis. It is a current-label snapshot, superseded certificates having been purged, so a pre-event month contains only the certificates still current at retrieval and monthly counts before the event are attenuated survivors; every Dutch measurement in this paper is therefore a within-month populated share and never a count. And the register carries one documented schema event rather than a sequence, so it supplies a demonstration and a classification test but no chronology of its own.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the pipeline before any break test was run: the manufactured-break magnitude. For one clean upgrade-born field per cleared register, pre-named from the field matrices and the schema chronology, it is the apparent structural change a naive analyst would report at the field's documented birth date in the standard pooled series, with missing coalesced to absent, against a documented true change of zero. Writing $p_t$ for the populated or active share of the field in period $t$ and $t^{*}$ for the documented schema event, the manufactured jump is

$$ \Delta \;=\; \bar p_{\text{post}} - \bar p_{\text{pre}}, \qquad \bar p_{\text{pre}} = \frac{1}{|\mathcal{T}_{\text{pre}}|}\sum_{t \in \mathcal{T}_{\text{pre}}} p_t, \quad \bar p_{\text{post}} = \frac{1}{|\mathcal{T}_{\text{post}}|}\sum_{t \in \mathcal{T}_{\text{post}}} p_t, $$

with $\mathcal{T}_{\text{pre}} = \{t : t < t^{*}\}$ and $\mathcal{T}_{\text{post}} = \{t : t \ge t^{*}\}$ inside the local evaluation window, and with the true change $\Delta_{\text{true}} = 0$ established from register documentation and, wherever a sibling field predates the birth, witnessed within the register. The order is deliberate: the statistic and its least favourable cut were named before the attacks were applied to it, which is what prevents the demonstration from being a specification search.

### 4.2 The detection battery

Each cleared monthly register is subjected to a global battery and a local battery. For a single break at fraction $\tau$ of the sample the Chow statistic is

$$ F(\tau) \;=\; \frac{\big(SSR_0 - SSR_1(\tau)\big)/q}{SSR_1(\tau)\big/(T - 2q)}, $$

where $SSR_0$ is the residual sum of squares under no break, $SSR_1(\tau)$ that under a mean shift at $\tau$, $q$ the number of shifted parameters and $T$ the series length. The single-break statistic is the supremum over a trimmed interval,

$$ \sup\text{-}F \;=\; \sup_{\tau \in [\tau_0,\, 1-\tau_0]} F(\tau), \qquad \tau_0 = 0.15, $$

reported with its arg-max month. Trimming is set at 15 per cent throughout, following Andrews [17], and is applied consistently to the global, binary-segmentation and local calls; an earlier version of the pipeline used no trimming inside the binary-segmentation and local calls, and re-running at 15 per cent moves none of the substantively used break locations, because every one of them is well interior to its window.

The single-shift sup-F and the cumulative-sum test are computed on the full sample and identify the dominant break. Multiple breaks are located by binary segmentation: the dominant break is found by the sup-F, the sample is split there, and the procedure recurses. Because the F statistics at different recursion levels are computed on different subsamples with different residual scales, they are not comparable across levels; binary-segmentation breaks are therefore reported in detection order, root split first, each labelled with the subsample it was computed on and that subsample's residual standard deviation, and are never ranked against one another by F. This is not a technicality in this paper: it is the difference between correctly and incorrectly reading the least favourable register, as Section 5.2 shows.

Constancy is cross-checked by the ordinary-least-squares cumulative-sum statistic,

$$ W(u) \;=\; \frac{1}{\hat\sigma\sqrt{T}} \sum_{s=1}^{\lfloor uT \rfloor} \hat e_s, \qquad u \in [0,1], $$

with test statistic $\sup_u |W(u)|$ and its arg-max month, where $\hat e_s$ are residuals about the series mean and $\hat\sigma$ their standard deviation. A local sup-F on the 72 months around each documented event locates and sizes the birthday break even where it is only a secondary break globally.

Significance is assessed by a seeded permutation null that treats the series as exchangeable under the hypothesis of no break, drawing 9,999 permutations and reporting the p-value with a floor of 0.0001. We report the permutation p as an illustrative floor and not as the weight of evidence. A permutation of raw values is exchangeable only under independent errors and is anti-conservative for persistent share series, so the weight of evidence is carried by the manufactured jump measured in residual standard deviations and, for the two persistent large-jump series, by the serial-correlation-robust Wald check of Section 5.9. Because only five pre-named tests feed the headline, multiple-testing arithmetic is trivial and a Bonferroni correction across five leaves them all at the floor; the census battery around them reports F statistics rather than p-based counts. The mortgage-application register has one pre-year and one post-year file on disk, so its series is two annual points, a break battery cannot run on two points, and the demonstration statistic there is the two-point discontinuity magnitude with a Wilson 95 per cent interval.

### 4.3 Schema chronology, event classification and witness logic

Every candidate event from the field matrices was classified from register documentation alone, before the break tests, into one of four categories.

A reporting_only event is a schema change with no coincident change in the recorded phenomenon; these are headline-eligible. A phenomenon_linked event is a field created because the phenomenon it records appeared or surged in the window it records, in which case a break at its population start is partly real; these are excluded. A lifecycle_mechanical onset is a population start driven by loan seasoning after the observation window opens rather than by a schema event; these are excluded and treated as a census refinement. An undocumented event is a population movement for which no dating documentation could be found; these are measured and marked, and never inferred into the chronology. The classification is recorded release by release with citations and quotations, and produced 12 classification rows.

The true-change-of-zero claim is witnessed within each register wherever a sibling field predates the birth and measures the same phenomenon under an older name or an older representation. The witness is same-construct identification for the two energy-certificate registers, where an older field measures exactly the quantity the new field renames, and it is a corroborating proxy rather than an identifying witness for the mortgage-performance register, where the older fields measure distress and modification rather than the assistance flag itself. A witness series is held to the same battery as the demonstration series and its movements are reported rather than hidden. At administrative sample sizes every wobble is statistically significant, so the comparison metric is magnitude, and for any null claim the minimum detectable effect at 80 per cent power is reported against the observed witness movement.

### 4.4 Backfill tests

Each demonstration field is tested for retro-population before its birth date is asserted, because backfill can both create and erase a birthday.

The test for a manufactured birthday is that the pre-birth periods carry structural zeros in the current release, which full backfill would have erased, or, in the vintage-file design of the mortgage-performance register, that the first populated calendar month is identical across all vintages originated before the horizon, at cohort ages ranging from zero to fifteen years. A calendar disclosure event predicts that identity; a cohort or lifecycle artefact contradicts it. The test for an erased birthday is applied to documented schema additions and asks whether the population history shows the field present long before its documented addition, which indicates full backfill.

Determinism is enforced throughout with a fixed seed; the only stochastic element is the permutation battery, and the headline script reproduced identical output on a second run.

### 4.5 The forecasting design

The forecasting exercise contrasts two analysts who differ in exactly one belief. Both forecast a genuine, forecastable distress series, the share of mortgage loan-months ninety or more days past due, using direct h-step ordinary-least-squares autoregressions,

$$ y_{t+h} \;=\; \alpha \;+\; \sum_{i=0}^{p-1} \beta_i \, y_{t-i} \;+\; \varepsilon_{t+h}, $$

with the lag order $p$ selected by the Akaike criterion over $\{1,2,3,4\}$ at each origin in real time, an expanding window, and evaluation over the pre-pandemic target dates 2014-02 to 2019-12 so that the genuine 2020 break is excluded from the evaluation. Both monitor a predictor, the naive borrower-assistance share, for breaks by running a real-time sup-F at each origin. The schema-naive analyst treats a detected break as genuine and applies a textbook estimation-window reset, discarding history before the break in the manner the window-selection literature prescribes for a real break [1]. The schema-aware analyst, told by the field-birthday audit that the detected break is a backfill horizon of a disclosure dated six years later, does not reset. Predictive accuracy is compared by the Diebold and Mariano statistic [45],

$$ DM \;=\; \frac{\bar d}{\sqrt{\widehat{\operatorname{Var}}(\bar d)}}, \qquad d_t \;=\; e_{1t}^{2} - e_{2t}^{2}, $$

on the squared-error loss differential $d_t$ between the two pipelines. The design is pre-specified in the same sense as the rest of the paper: the target, the model class, the selection criterion, the evaluation span and the two pipelines were fixed before the losses were computed, and every robustness cut we ran is reported, including the two that go against us.

## 5 Results

### 5.1 Finding 1: every cleared register manufactures its break on cue

Table 1 gives the headline. In all five cleared registers the naive pooled series breaks at the documented schema event and nowhere nearby, and the manufactured jump runs from +0.23 to +97.86 percentage points against a documented true change of zero.

Table 1. The manufactured-break demonstration, one clean upgrade-born field per cleared register. The detected break is the location returned by the battery of Section 4.2; the manufactured jump is the naive post-birth minus pre-birth share of Section 4.1 against a documented true change of zero; perm p is the seeded permutation p-value at its 0.0001 floor and is reported as an illustrative floor rather than as the weight of evidence. The mortgage-application register has two annual points and hosts a two-point discontinuity with a Wilson 95 per cent interval rather than a break battery.

| Register | Demonstration field | Documented event | Detected break | Manufactured jump | Perm p |
|---|---|---|---|---:|---:|
| Freddie SFLLD (US) | borrower_assistance_status_code | Release 25 backfill horizon 2014-01 | 2014-02 (local sup-F 760.5), a strong secondary break; the dominant break is the genuine 2020 surge | +0.23 pp from exact zero | 0.0001 |
| HMDA LAR (US, DC) | applicant_age_above_62 | Regulation C 2015 rule, effective 2018-01-01 | 2018 (two-point discontinuity) | +15.25 pp [Wilson 95: 14.86, 15.65] | n/a |
| UK EPC (England and Wales) | mains_gas_flag | RdSAP 9.92 go-live 2014-12-08 | 2014-12 exactly, dominant under every detector | +71.21 pp | 0.0001 |
| France DPE | surface_habitable_logement | re-versioning 2021-07-01 | 2021-07 exactly, dominant under every detector | +97.86 pp | 0.0001 |
| NL EP-Online | Energiebehoefte | NTA 8800 mandatory from 2021-01-01 | 2021-01 exactly, dominant under every detector | +77.73 pp | 0.0001 |

In three of the four monthly registers the event break is the dominant break in the whole series under every standard detector. For the English and Welsh certificate register the global single-shift sup-F is 7,405.9 at 2014-12, the cumulative-sum statistic is 5.05 peaking at 2014-12, and the binary-segmentation root split is 2014-12. For the French register the global single-shift sup-F is 148,628.1 at 2021-07, the cumulative-sum statistic is 6.08 peaking at 2021-06, and the root split is 2021-07. For the Dutch register the global single-shift sup-F is 71,311.6 at 2021-01 on 120 months, the cumulative-sum statistic is 5.42 peaking at 2020-12, and the root split is 2021-01. The mortgage-performance register is the honest exception and is developed in Section 5.2.

The true change at each event is zero by documentation and, in four of the five registers, by an internal witness.

For the mortgage-performance register, 0 of 308,661,711 loan-months from 2000-01 to 2013-12 carry an assistance code, a zero whose Wilson 95 per cent upper bound is $1.24 \times 10^{-8}$, and then 0.23 per cent of loan-months carry one from 2014-02, against 2,469,037 assistance loan-months in total after the horizon. The witness here is corroborating rather than identifying, because the ninety-days-past-due share is a distress proxy and not the same construct as the assistance flag, and it says the distress was old and declining at the birthday: it stood at 1.52 per cent in 2014-01 and fell by 1.03 percentage points across the local window, with its own local break at 2013-10 rather than at the birthday (local sup-F 303.0), while the modification-flag share ran between 1.9 and 2.5 per cent throughout with its own local break at 2013-03 (local sup-F 254.1). The naive series reports borrower assistance beginning in 2014; the truth is that recorded assistance incidence was declining through a decade-old distress cycle. The minimum detectable effect at 80 per cent power for a birthday jump in the distress witness is 0.17 percentage points against an observed movement of 1.03 points, so the witness is powered for the claim made of it.

For the English and Welsh certificate register the flag's monthly population is 0.11 per cent in November 2014, 58.0 per cent in December and 92.1 per cent in January 2015, dating the documented 8 December 2014 go-live to the month independently of the documentation, with the December value the within-month mixture that a mid-month go-live implies. The witness, mains gas named in the main-heating description and populated from 2012, is same-construct and moves from a 2013 mean of 82.27 per cent to a 2015 mean of 80.52 per cent, with a local movement of 3.26 percentage points breaking at 2016-07. Gas penetration did not jump 71 points; the instrument did.

For the French register the naive exact-name share is 0.000 in June 2021, 0.806 in July 2021 and 0.955 by August, while the witness, floor area recorded under either generation's field name, is same-construct and lies between 96 and 100 per cent throughout, with a local movement of 1.79 percentage points breaking at 2022-10. Dwellings did not acquire floor areas in July 2021; the field name changed from surface_thermique_lot to surface_habitable_logement.

For the Dutch register the demonstration field's populated share is exactly 0.000 in every one of the 54 months before the event and 0.777 in January 2021, dating the documented 1 January 2021 switch to the month, with the January value the within-month mixture that a mid-transition go-live implies. The witness, the letter band itself, is same-construct and continuously populated, at a mean of 100.00 per cent before the event and 98.42 per cent after. The register measured dwelling performance throughout; dwellings did not acquire an energy demand on 1 January 2021, the method that reports it did. The same event runs the artefact in reverse on two other fields, the pre-NTA 8800 performance indices, which fall from 49.13 per cent populated to 0.04 per cent and are the paper's only field deaths. Their largest single-month fall lands at 2021-02 rather than 2021-01, because January still carried a tail of 1,065 old-method registrations out of 4,782, which is a general warning about dating a death from its largest fall rather than from its documentation.

For the mortgage-application register no within-register witness exists before 2018, which is precisely the pathology, so the true-change-of-zero claim rests on the rule's October 2015 adoption date. The share of applicants aged 62 or over was not 0 per cent in 2017 and 15.25 per cent in 2018; the field was.

The largest witness movement in any demonstration window is 3.26 percentage points, against manufactured jumps of 71.21, 77.73 and 97.86 points in the three registers where a same-construct witness exists. The exception is the mortgage-performance register, where the manufactured jump of 0.23 points is smaller than its corroborating witness's movement of 1.03 points; there the force of the demonstration is not the size of the jump but the exact zero it starts from.

### 5.2 The least favourable cut: where the birthday is not the dominant break

The abstract carries the smallest clean manufactured jump, +0.23 percentage points in the mortgage-performance register, and with it the least favourable detector result in the paper. On the full mortgage window no standard detector ranks the birthday first. The single-shift sup-F selects the genuine pandemic-era assistance surge at 2020-04 with F = 146.6; the ordinary-least-squares cumulative-sum statistic is 4.03 and peaks at 2020-03; and the root split of binary segmentation also selects 2020-04 with F = 146.6. All three agree that the dominant break is the 2020 surge, not the 2014 birthday.

The F = 1,280.1 that a careless reader would quote for the birthday is a child-segment statistic. It is computed on the pre-2020 subsample 2000-01 to 2020-03, whose residual standard deviation of 0.044 percentage points is about thirteen times smaller than the 0.559-point residual standard deviation of the full sample on which the root split runs. F statistics from different recursion levels sit on different residual scales, so ranking them against each other is a residual-variance artefact rather than a finding, and reporting the 1,280.1 as though it beat the root's 146.6 would be an error of exactly the kind this paper is about. Held to its own scale, the birthday is a well-detected but clearly secondary break, with a local sup-F of 760.5 at 2014-02 on the 2011-01 to 2016-12 window, a local jump of 0.231 points from a pre-mean of 0.002 to a post-mean of 0.233, a residual standard deviation of 0.036 points and a minimum detectable effect at 80 per cent power of 0.023 points.

The honest headline statement is therefore this. In five of five cleared registers the naive series contains a statistically detected break at the documented schema event, at a permutation p of 0.0001 at the floor in the four testable registers; the manufactured jumps run from +0.23 to +97.86 percentage points against documented true changes of zero; and in one register the spurious birthday shares its window with a genuine break that dominates it under every standard detector, so only a schema chronology, and no ranking of F statistics, surfaces the birthday and tells the two apart.

We read this as strengthening the thesis rather than weakening it. Even where the manufactured break is not the loudest signal in the series, the population-history reading still places a break exactly on the schema date, and no amount of detector sophistication separates manufactured from genuine without the release documentation. A detector battery is a ranking device, not an attribution device; attribution requires the chronology.

### 5.3 The two pre-specified attacks and the weakened verdict

Both attacks were fixed before any break test was run, and both bite. We report them here, immediately after the headline, rather than in a robustness appendix, because their outcome is the paper's second contribution.

#### 5.3.1 Attack 1: genuine-change contamination

The first attack is that a field is often born because the phenomenon it records appeared, in which case a break at the birthday is partly real. Every candidate event was classified from register documentation alone into the four categories of Section 4.3, producing 12 classification rows.

Six documented events are classified reporting_only and are headline-eligible: the mortgage-performance borrower-assistance and estimated-loan-to-value fields, the 2018 mortgage-application expansion, the RdSAP 9.92 certificate go-live, the French re-versioning and the Netherlands NTA 8800 switch. These are recorded as eight clean-set classification rows, because the certificate go-live spans three rows: mains_gas_flag; photo_supply; and the glazed_area, glazed_type and heat_loss_corridor bundle. All five demonstrations sit in this clean set.

The Netherlands row is the one case where the classification is not adjudicated from documentation alone, because that register permits a stronger test and it was run. EP-Online stamps the calculation method and release on every certificate, and the transition month carries both method families at once: January 2021 holds 4,782 certificates, of which 3,717 are under NTA 8800 and 1,065 under the older methods. A phenomenon that genuinely appeared on 1 January 2021 would be visible in both families. A reporting-only birth is visible in one, and the born field's populated share must therefore equal that month's new-method share exactly. It does, to an absolute difference of 0.000016 of a percentage point in the event month, and the identity holds across all 120 months with a maximum absolute deviation of 0.0000 percentage points for every one of the ten born fields. The population of these fields is a deterministic function of the calculation method, not of the calendar and not of the dwelling, which is what reporting_only means. It is worth stating plainly that the other four rows rest on documentation because their registers do not stamp the instrument on the record, and that the difference is a property of register design rather than of our diligence.

Two events are classified phenomenon_linked and are excluded. The payment-deferral flag records a deferred-payment plan that is itself a servicing solution rolled out in the window it records, disaster relief from 2017 and pandemic deferral in 2020, so a break at its population start is partly real. This field was the antecedent paper's exemplar. It does not survive its own programme's classification discipline and is out of the headline here, and that is the real cost of the attack. The delinquency-due-to-disaster field has material population beginning with the 2017 hurricane season, so the naive series conflates a 2020 disclosure backfill horizon with a recurring phenomenon; it too is excluded, conservatively.

One bundle is classified lifecycle_mechanical and is a census refinement rather than an exclusion of interest. The 14 mortgage-performance fields first populated in 2000 and 2001, being liquidation outcomes, expenses and modification costs, reflect loan seasoning after the 1999 window opened rather than schema events, because a loan must first liquidate or modify before those columns can carry a value. A field-birthday audit that read population histories without a lifecycle model would report 18 of the register's 32 fields as mid-window births; the documented schema events number four releases. That collapse, from 18 apparent births to four documented releases, is the anchor result of the census table and is the quantitative statement of why an audit tool cannot be a population-history plot.

Two events are classified undocumented, and are measured but never inferred into the chronology: the certificate register's tenure field, a ramp from 26 to essentially 100 per cent over 2012 to 2015 for which no dating document was found, and the six French silent births of Section 5.6.

The effect on the headline is that all five demonstration fields survive, because each was pre-named from the clean set, but the mortgage-performance clean set shrinks from four candidate instrument births to two.

#### 5.3.2 Attack 2: backfill, in both directions

The second attack is that retro-population defeats the birth-date reading. Each demonstration field passes. The assistance field shows an identical first populated month of 2014-01 across all 15 vintages originated before the horizon, at cohort ages from zero to fifteen years, which a calendar disclosure predicts and a vintage or lifecycle artefact contradicts. The mains-gas flag has structural zeros across 2012 and 2013 on the full file, which full backfill would have erased. The French habitable-floor-area field is structurally absent from the frozen old-generation schema, so no retro-population is possible. The 2018 mortgage-application fields are structurally absent from the 2017 schema.

But the attack lands hard on the general method, in three registers. Table 2 gives the exhibits.

Table 2. Backfill breaks the population-history reading in three of five registers. In each case a documented schema event is invisible in, or contradicted by, the population history, so the birth date cannot be read from population alone.

| Exhibit | Documented event | What population history shows |
|---|---|---|
| EPC uprn, uprn_source | added to the published extract 2021-11 | 97 to 99 per cent populated in every lodgement year back to 2012 (98.7 per cent of 2012 lodgements) |
| DPE old-generation latitude, longitude, geo_adresse | publication-time geocoding enrichment | flat at about 0.82 across the 2014 to 2021 lodgement years |
| Freddie zero_balance_removal_upb and delinquent_accrued_interest (Release 24, 2020-04); current_month_modification_cost (Release 28, 2021-07) | columns added in 2020 and 2021, fully backfilled | population onsets in 1999 and 2000; the schema events are invisible and a naive reading misdates them by two decades |

The two directions matter separately. Partial or publication-time enrichment manufactures a false birthday, because a field that was never a lodgement-time observation acquires a population history that looks like a ramp or a step. Full backfill erases a true one, as the three mortgage columns show by appearing to be born two decades before their documented addition. The five demonstration breaks survive because each was screened against both failure modes, but the general population-history reading is broken by backfill in three of five registers. The Netherlands joins the mortgage-application register as one of the two in which population history dates the schema event correctly on its own: its born field carries exact structural zeros across all 54 pre-event months and 2,695,634 certificates, a zero whose Wilson 95 per cent upper bound is $1.4 \times 10^{-6}$, as do nine of the ten fields born at that event. The tenth, BAGPandIDs, carries a trace population in 53 pre-event months, is therefore not a clean structural zero, and is excluded from the demonstration on that ground rather than quietly dropped. The audit tool must therefore join population histories to release documentation. This is a design requirement, not a caveat, and it is what distinguishes the proposed tool from an existing dataset-shift plotting tool [14].

We note again that this mechanism is not the finance term of the same name [34, 35]: theirs is selective retro-population of rows biasing a level, ours is complete retro-population of a column erasing or fabricating an event date.

#### 5.3.3 The verdict, stated plainly

The verdict on the named statistic is that it survives both attacks unchanged. All five pre-named demonstrations are clean, unbackfilled, reporting_only births, and the manufactured jumps of Table 1 stand.

The verdict on the paper's census around that statistic is weakened, in two specific ways that the abstract carries. First, two of the four mortgage-performance instrument births, including the antecedent paper's exemplar, are phenomenon-linked and leave the clean set, and a further fourteen apparent births are lifecycle-mechanical. Second, population history alone cannot date schema events in three of five registers, so the audit tool is redefined as a join of population history to release documentation. A third weakening carried by earlier drafts, that the Netherlands register was data-unverified so the reach was three countries and not four, is retired: that arm is computed and the reach is four countries. The recorded overall outcome is weakened, not overturned: the demonstrations hold and the census shrinks. Table 3 records the scorecard.

Table 3. What survived and what weakened. Each claim is graded against the pre-specified attacks and the corrected detector reading.

| Claim | Status | Basis |
|---|---|---|
| Manufactured-break magnitude, one clean field per register | Survives | Table 1; both attacks passed |
| Forecasting cost of an artefact break (+17.4 per cent one-step RMSFE) | Survives, with disclosed significance and sign-reversal conditions | Section 5.8 |
| Same-construct within-register witnesses for the two certificate registers | Survives | Sections 5.1, 5.5 and 5.6 |
| Birthday as the dominant break in the mortgage register | Withdrawn | Secondary under every detector; identified by documentation and the structural zero |
| Population-history-alone dating | Weakened | Backfill breaks it in three of five registers; redefined as a join |
| Clean instrument-birth count in the mortgage register | Weakened | Four candidates reduce to two; two are phenomenon-linked |
| Four-country reach | Held | Netherlands computed on the complete file; four countries, five registers |
| Break-coincidence census rate | Deferred and not claimed | Series inventory not yet built; multiple-testing arithmetic specified, not executed |
| Generality framing | Recast | Four replications across a disclosure-design gradient, not a census |

### 5.4 Finding 2: the mortgage births are backfill horizons of a single 2020 disclosure

The antecedent reading dated the assistance and deferral fields to 2014 and 2016 from their population starts. The register's own release notes date the schema events differently [40]. Release 25, of September 2020, added in a single release the disclosure of delinquency due to a natural disaster or national emergency, of the borrower payment-relief option covering forbearance, repayment plans and trial modifications, and of a deferred-payment-plan flag, with values backfilled to fixed horizons of 2014-04, 2014-01 and 2016-11 respectively. Release 21, of October 2018, added an estimated loan-to-value field calculated for cycles on or after April 2017.

The population starts that every user sees are therefore backfill horizons of disclosure events dated years later. No release documentation from 2014 dates the 2014 break, because nothing happened to the register in 2014. This has a sharp practical consequence: a naive analyst cannot rescue the birthday reading by consulting contemporaneous documentation, because the contemporaneous documentation is silent. The chronology has to be assembled release by release, forwards from the register's whole publication history rather than backwards from the date of the apparent break.

The cross-vintage identity confirms that the horizon is a calendar fact of the published file rather than a cohort effect: all 15 vintages originated before the 2014-01 horizon first populate the assistance field in exactly 2014-01, at cohort ages from zero to fifteen years, while vintages originated after the horizon start at their own origination, exactly as a calendar disclosure predicts.

### 5.5 Finding 3: the full certificate file dates the go-live to the month and triples its field count

The full-file census of 23,568,263 certificates across all 93 columns, which replaces the sampled subset used at the identification stage, finds five fields born at the RdSAP 9.92 go-live [46, 47], three of them invisible to the sample. Four of them, mains_gas_flag, photo_supply, glazed_area and glazed_type, are 0.0 per cent populated in 2012 and 2013, 3.3 per cent in 2014, and 86 to 89 per cent from 2015; the fifth, heat_loss_corridor, is conditional on flats and plateaus near 19 per cent. The monthly series dates the event to 2014-12 exactly, agreeing with the documented go-live of 8 December 2014 [48], and the previously sampled shares for the two known fields reproduce on the full file to within 0.1 percentage points.

The backfill of the Unique Property Reference Number is quantified on the same full file: 98.7 per cent of 2012 lodgements carry a reference number although the field entered the published extract in November 2021 [41]. Energy assessors began populating reference numbers from a national address database in September 2020, which is an earlier and distinct fact from the date the field entered the published extract; either way the population history precedes the documented addition by nearly a decade, which is Section 5.4's pathology running in the opposite direction and is the leading exhibit of Attack 2.

### 5.6 Finding 4: explicit versioning helps at the seam and fails inside the version

The French re-versioning [49] is close to total: a 22-field schema is replaced by a 230-field schema, of which 219 are queryable through the existence endpoint and 11 description fields are rejected by the API and are recorded as unqueryable rather than as unpopulated. Seven field names survive the transition, of which four are platform housekeeping identifiers and only three are substantive: the certificate number, the establishment date and the construction year. The register declares the seam in its own dataset titles, which is the best disclosure design in the set, and the demonstration break is nonetheless manufactured the moment a user pools by exact field name across generations, which published splices of the register do.

Explicit versioning at reform time does not prevent silent births inside the new version. The census finds six fields born silently after the 2021 re-versioning with no schema annotation: the associated building certificate number, the solar-coverage factor of the primary generator, the coefficient of performance of the primary domestic-hot-water generator and the cooling energy type, all in 2022; the total photovoltaic collector area in 2024; and the module count in 2026. The six were screened at a 1 per cent populated-share threshold, the same threshold as the certificate census, and are measured and marked undocumented, never inferred into the chronology. The answer to the register-design question is therefore both: register design mitigates the seam and user practice still decides, and no design observed here prevents silent mid-version births.

The register's volume series is separately contaminated at the seam by a real anticipation phenomenon, 194,360 old-generation lodgements in June 2021 against 104,714 pooled lodgements in July, so volume breaks at the seam are partly genuine. That is why the demonstration uses a field-presence share and why seam-month volume series should never enter a break test at all.

### 5.7 Finding 5: the mortgage-application register is the cleanest natural experiment and the least testable

Fifty-nine fields are born at a stroke on 2018-01-01 under a rule adopted in October 2015 [42]: 46 code fields in 2017 become 99 in 2018, with 5 deaths and 30 renames conservatively classified as continuations, so 59 is a floor [50]. The full-field matrix shows the partial-exemption regime stamped into the birth cohort, with a 2.11 per cent share of Exempt tokens in most new financial fields and none in the applicant-age field [51]. Populated shares of the new fields at birth run from zero, for the fourth and fifth repeat-ethnicity slots which are structurally rare, through 20 to 66 per cent for the priced-loan fields, to 100 per cent for applicant age, so the birth is not one event but a population spectrum that any birthday audit must record field by field rather than register by register.

The limitation is structural and we state it rather than work around it. With annual files and one pre-year on disk, the District-of-Columbia series is two points, so the demonstration is a discontinuity with a Wilson interval rather than a break test, and the 15.25-percentage-point jump is a District-of-Columbia number, not a national one. The schema census is national by construction; the populated shares are not. Extending to the national files and to later years is a cost decision against the programme's data cap rather than a methodological one.

### 5.8 Finding 6: the artefact corrupts a real-time forecast

The five demonstrations establish that the artefact exists and is detected. This finding measures what it costs a forecaster, and it is the reason the paper is addressed to a forecasting audience.

The target is a genuine forecastable series, the share of mortgage loan-months ninety or more days past due, and not the degenerate born field. The design is the direct h-step autoregression of Section 4.5, evaluated over 2014-02 to 2019-12. The analyst monitors the naive borrower-assistance share, the born field, for breaks. A real-time sup-F on that predictor puts its largest break at 2014-01 or 2014-02 at every origin from 2014 to 2019, with the statistic ranging from 1,292.5 at the 2019-12 origin to 7,525.5 at the 2015-06 origin, because the genuine 2020 surge is not yet observed in real time. A real-time analyst therefore reacts to the 2014-02 artefact, and the fact that the same artefact is only a secondary break in the full retrospective sample is no protection: in real time it is the only break there is.

With a post-crisis estimation start of 2011-01, where the discarded history is drawn from the same calm regime as the forecast period, the spurious reset raises the one-step root mean squared forecast error by 17.4 per cent, from 0.02638 for the aware pipeline to 0.03097 for the naive one over 64 forecasts, and the mean absolute forecast error by 8.5 per cent, from 0.01923 to 0.02086. The aware pipeline's real-time lag selection modes at second order and the naive pipeline's at first, which is the mechanism: the truncated sample can no longer support the model the criterion would otherwise choose. The Diebold and Mariano statistic is 1.577, a one-sided p of about 0.06 [45], so the two pipelines are not distinguishable at conventional significance levels on this sample of 64 monthly forecasts, and we say so rather than rounding it into significance. The loss is largest immediately after the reset, with a root-mean-squared-error ratio of 1.278 over 2014 to 2015, and decays to 1.145 over 2016 to 2017 and 1.128 over 2018 to 2019 as the truncated window regrows, but never closes, because the discarded 2011 to 2013 information is not recovered.

Table 4 gives every robustness cut that was run, including the two that go against the result.

Table 4. Forecasting robustness. Positive percentages are the increase in error suffered by the schema-naive pipeline relative to the schema-aware one; negative percentages mean the reset helped. All cuts evaluate the same target dates, 2014-02 to 2019-12.

| Cut | Estimation start | Horizon | Forecasts | RMSFE increase | MAFE increase | Diebold-Mariano |
|---|---|---:|---:|---:|---:|---:|
| Headline | 2011-01 | 1 | 64 | +17.4 per cent | +8.5 per cent | 1.58 |
| Longer horizon | 2011-01 | 3 | 60 | +14.7 per cent | +8.8 per cent | 0.89 |
| Alternative start | 2012-01 | 1 | 64 | +17.5 per cent | +8.3 per cent | 1.56 |
| Alternative start, longer horizon | 2012-01 | 3 | 60 | +22.9 per cent | +19.9 per cent | 1.27 |
| Crisis-inclusive window | 2008-01 | 1 | 64 | +3.9 per cent | -9.4 per cent | 0.27 |
| Crisis-inclusive window, long horizon | 2008-01 | 6 | 54 | -52.1 per cent | -57.1 per cent | -3.43 |

Three honest boundaries follow from Table 4 and from the pipeline's own diagnostics. For a plain first-order autoregression the reset is roughly neutral, because persistence forgives the data loss; the harm appears only once the model is rich enough that the truncated sample cannot support it. With a crisis-spanning estimation window the sign can reverse, decisively so at a six-month horizon, because dropping the 2008 to 2010 crisis data genuinely aids long-horizon forecasting; that is a disclosed confound and is why the headline uses a post-crisis same-regime start where the discard is pure information loss. And the effect, while consistent in sign across four of six cuts and across horizons and starts, is moderate and not significant at conventional levels on this sample.

The danger is therefore specific to two conditions, both met here and both stateable in advance. The first is an artefact break that dominates the monitored predictor in real time before any genuine later break has entered the sample, which a field born from a structural zero reliably produces because the jump is from nothing to something. The second is a target whose discarded history is drawn from the same regime as the forecast period, which makes the reset pure information loss. Where both hold, a field-birthday audit that suppresses the spurious reset is worth about 17 per cent of one-step forecast error.

![Figure 1. The forecasting cost of an artefact break.](../figures/fig_forecasting_demo.png)

Figure 1. The forecasting cost of an artefact break. Pseudo-real-time direct h-step forecasts of the mortgage serious-delinquency share, evaluated 2014-02 to 2019-12. The schema-naive pipeline resets its estimation window at the 2014-02 artefact break in the monitored borrower-assistance predictor; the schema-aware pipeline, told by the field-birthday audit that 2014-02 is a backfill horizon of a September 2020 disclosure, does not. One-step root mean squared forecast error rises 17.4 per cent under the naive reset, from 0.02638 to 0.03097, is largest immediately after the reset and never closes. Estimation start 2011-01, a post-crisis same-regime window.

### 5.9 Robustness of the break conclusion

The weight of the demonstration rests on magnitude, not on the permutation p-value, which we report as an illustrative floor. For the two persistent large-jump series the manufactured jumps are 71.21 and 97.86 percentage points against local residual standard deviations of 4.196 and 2.203 points, so the shifts are about 17 and 44 residual standard deviations.

Because a permutation of raw values is exchangeable only under independent errors, and is anti-conservative for persistent share series, a serial-correlation-robust check was added: a Newey-West heteroskedasticity-and-autocorrelation-consistent Wald test on a shift dummy at the documented break date, with a Bartlett kernel and an automatic lag of four, which is the asymptotic sup-F-at-a-known-break machinery of Andrews with a robust variance [17]. The estimated shift is 69.23 percentage points with a robust standard error of 0.69 points for the certificate register, giving a Wald statistic of 10,085.6, and 97.32 points with a robust standard error of 0.43 points for the French register, giving 51,090.1. Against a chi-square-with-one-degree-of-freedom five per cent threshold of 3.841, these are three to four orders of magnitude above the critical value, so the break conclusion for these two registers is independent of the serial-correlation assumption.

The mortgage-performance register is treated separately and honestly. Its manufactured jump is small at 0.23 points and its permutation p is not serial-correlation-robust, so a robust Wald test is not the warrant there. The warrant is the structural zero: no active-assistance loan-month in 308,661,711 loan-months from 2000-01 to 2013-12, a Wilson 95 per cent upper bound of $1.24 \times 10^{-8}$, against 2,469,037 assistance loan-months afterwards. That is an event-study contrast of non-existence against existence, and it does not require a break test to be believed.

Two further robustness notes. Trimming at 15 per cent, applied consistently across the global, binary-segmentation and local calls, moves none of the substantively used break locations, because every one of them is well interior to its window. And the pooled mortgage series combines 27 vintages with cohort weights that change over calendar time, which is an unavoidable property of the vintage-file design and is shared by any pooled read of that register; because the demonstration statistic is a share within observed loan-months, composition affects the level of the post-birth share and not the existence of the pre-birth zero.

## 6 Discussion

### 6.1 How to date an administrative field birth

The operational lesson is that a field's first populated period is not its birth date and cannot be treated as one. The reliable procedure joins two sources, and this paper's second attack is the evidence that neither alone suffices.

The first source is the computed population history, field by field and period by period, which locates candidate discontinuities and, in a vintage-file register, permits the cross-vintage identity test that distinguishes a calendar disclosure from a cohort or lifecycle effect. The second is the register's release documentation, assembled release by release, which dates the schema event and reveals the backfill horizon that population history cannot show. Population history alone is defeated by backfill in both directions, as Section 5.3.2 shows in three of five registers. Documentation alone misses silent mid-version births, as the six French post-reform fields show, and misses undocumented ramps, as the certificate tenure field shows. The join is the instrument, and it is reusable across registers because both inputs are properties that any published administrative register exposes.

The comparison with the neighbouring literatures is instructive here. Climate homogenization can lean on station metadata because the metadata is an inventory of the instrument, maintained for that purpose [6]. Survey-redesign intervention analysis can lean on the redesign date because the redesign is an event the statistical agency itself scheduled [7, 10]. Administrative registers publish neither an instrument inventory nor a scheduled-event calendar in machine-readable form; they publish release notes in prose, sometimes years after the fact and sometimes not at all. That gap, rather than any deficiency in the detection tools, is what makes the register case hard, and it is what the policy recommendation in Section 6.3 addresses.

### 6.2 The disclosure-design gradient

The registers examined span a disclosure-design gradient, and the gradient has a clear reading.

Silent mid-panel introduction, as in the mortgage-performance register, is the worst case. A field appears with no annotation, its backfill horizon is discoverable only from release notes dated years later, and in the fully backfilled cases the schema event leaves no trace in the data at all. Two of the four documented releases in that register are invisible to any population-history reading.

A documented one-stroke expansion, as in the mortgage-application register, is the best behaved for detection: the schema break is announced, dated in advance by regulation, and total, so a user who consults the schema cannot mistake it for behaviour. Its residual difficulty is the population spectrum, because the new fields are born with populated shares from zero to 100 per cent, which means the birth is not a single event for analytic purposes even though it is a single event for regulatory ones.

Explicit re-versioning, as in the French register, declares the seam in the dataset titles themselves, which is the strongest disclosure in the set. It nonetheless fails in two ways this paper measures: it does not prevent users from pooling by exact field name across generations, which is what manufactures the +97.86-point break, and it does not prevent silent births inside the new version, of which we count six. The register-design answer is therefore not that better disclosure solves the problem; it is that better disclosure moves the failure from the data to the user, and the user needs a tool.

### 6.3 Implications for register operators and for documentation standards

The specific recommendation for register operators is narrow and cheap. Annotate every field with its introduction date and its backfill horizon in machine-readable metadata shipped with the data, and never silently backfill a newly added column onto historical rows without a flag on the row or the column. A fully backfilled column misdates its own birth by the length of the register, and the misdating is invisible to every automated data-validation system we are aware of, because such systems compare a new batch against an inferred schema and see a column that has always been there [32]. The documentation literature already supplies the form this metadata should take, in the shape of a standard provenance record that ships with the dataset [33], and the theory of register-based statistics already supplies the reason it matters, namely that a register is an instrument with its own error structure rather than a window onto the population [16]. What is missing is a field-level chronology, and the chronology assembled here for five registers is offered as a template. The Netherlands register shows the cheaper alternative, and it is the recommendation we would put first: stamp the instrument version on every record, as EP-Online stamps the calculation method and release on every certificate, and a field-birthday audit collapses from an inference into a join.

### 6.4 A pre-flight checklist for forecasters

For anyone about to run a structural-break test, or to allow a detected break to reset an estimation window, on a series built from an administrative register, the following steps should be completed first, in order. They are a pre-registration protocol for the series, not a post-hoc robustness check.

1. Enumerate every field the series depends on, including every flag combined into a state variable, because a combined state inherits the start date of its latest-born flag.
2. Compute each field's population history period by period, on the current release and, where vintage files exist, across vintages.
3. Join that population history to the register's release documentation, release by release, and record for each field its documented introduction date and any backfill horizon. Neither input is sufficient alone.
4. Run the cross-vintage identity test where vintage files exist, to separate a calendar disclosure event from a cohort or lifecycle onset.
5. Classify each candidate event as reporting_only, phenomenon_linked, lifecycle_mechanical or undocumented, from documentation alone and before any break test, and carry the classification with citations.
6. Where the phenomenon has an older same-construct representation in the register, carry it as a witness series and compare magnitudes rather than significance, because at administrative sample sizes every movement is significant.
7. Only then admit the series to a break test or allow a detected break to reset an estimation window, down-weight history or trigger a regime signal. Use field-presence shares rather than record volumes at a re-versioning seam, because seam-month volume carries genuine anticipation effects.

A break detected near a schema event that has not cleared these steps must be reconciled with the chronology before it is acted on. Section 5.8 shows the mistake carries an out-of-sample forecast cost, and Section 5.2 shows that no ranking of detector statistics will catch it.

### 6.5 Limitations

We state the limits at their full extent.

The break-coincidence census rate, the fraction of all detected breaks in standard user-facing register series that coincide with schema events, is not computed in this paper and is not claimed anywhere in it. What is established is the per-register demonstration and the classification machinery a census would require. The census needs a downstream-literature series inventory, and its multiple-testing arithmetic is specified but not executed.

The Netherlands arm carries three limitations of its own. Its source is published under no open licence, so it is reported as aggregates only and does not meet the open-data standard of the other four. Its complete file is a current-label snapshot in which superseded certificates are purged, so monthly counts before the event are attenuated survivors and only within-month populated shares are used; survivorship cannot populate a field belonging to a method that did not yet exist, which is why the share is safe where a count would not be. And the register carries one documented schema event rather than a sequence, so it supplies a demonstration and a classification test but no chronology of its own and no independent forecasting exhibit.

The mortgage-application arm is one jurisdiction and two years, so its manufactured jump is a District-of-Columbia number and a two-point discontinuity rather than a break test.

The permutation null is anti-conservative for persistent share series, which is why the weight of evidence is carried by magnitude in residual standard deviations and by the robust Wald check for the two large-jump registers, and by the structural zero rather than any p-value for the mortgage register.

The forecasting result is moderate, is not significant at conventional levels on 64 monthly forecasts, and reverses sign under a crisis-spanning estimation window at long horizons. We report the conditions under which it holds rather than the conditions under which it is largest.

The eleven French description fields rejected by the existence endpoint are recorded as unqueryable rather than as unpopulated, and the six post-reform silent births were screened at a 1 per cent populated-share threshold, the same threshold used for the certificate census.

Finally, we have not examined the variable construction of the downstream studies whose estimation windows straddle the French re-versioning [38, 39], and we do not assert that either made the error this paper describes. They establish that the exposure is real and current.

## 7 Conclusion

A structural-break test locates when a process changed; it cannot see whether the data existed to be measured. On five administrative registers in four countries, computed at full file or full register, a naive series that pools a register across the introduction of one of its own fields manufactures a break at the field's documented birth date, and the standard battery certifies it: manufactured jumps of +0.23, +15.25, +71.21, +77.73 and +97.86 percentage points against documented true changes of zero, at a permutation p of 0.0001 at the floor in the four testable registers and at 17 and 44 residual standard deviations in the two where a robust variance can be computed. One register also runs the artefact in reverse, retiring two performance indices at the same event that births ten fields, so a naive reading manufactures a downward regime change of the same kind and for the same reason. We then price the artefact out of sample: a forecaster who monitors a born field and resets an estimation window at its artefact break raises one-step forecast error for the serious-delinquency rate by 17.4 per cent, a difference that is not significant at conventional levels on this sample and that reverses when the discarded window spans the 2008 crisis, with both facts disclosed.

The general idea that break detection must be conditioned on the measurement instrument's documented history is not ours, and we position this work as the administrative-register counterpart to climate homogenization, to survey-redesign discontinuity estimation, and to the interrupted-time-series treatment of coding transitions. What is ours is the case where the observation does not exist before the event, so that the pipeline fabricates the pre-period value and the manufactured contrast is measured against a documented zero; the negative result that the data cannot date its own schema events in three of five registers; a reverse-timing classification discipline that cost us our own antecedent's exemplar; the out-of-sample price of a false break; and an abstract that carries the worst case rather than the best.

All five demonstrations survive both pre-specified attacks. The census around them does not survive intact, and we report it at its weakened outcome rather than restating the pre-registration. Two of four instrument births in the mortgage-performance register, including the field an antecedent paper used as its exemplar, are phenomenon-linked and leave the clean set, and a naive population-history reading of that register would have reported 18 of 32 fields as mid-window births where the documented schema events number four releases. Population history alone cannot date schema events in three of five registers, because backfill manufactures false birthdays and erases true ones, so the audit tool is a join of population history to release documentation. And in the least favourable register the birthday is not even the dominant break, since every standard detector ranks the genuine 2020 assistance surge first, which is the strongest form of the thesis rather than a weakness: when a manufactured break and a genuine break share a window, only the release chronology tells them apart.

The pre-registered break-coincidence census is not delivered and is not claimed. What is delivered is a five-register demonstration that administrative field histories generate the structural change forecasters detect, a stated method for dating those births, and a measured forecast cost for ignoring them.

## References

[1] Pesaran, M. H., and Timmermann, A. (2007). Selection of estimation window in the presence of breaks. Journal of Econometrics, 137(1), 134-161. DOI 10.1016/j.jeconom.2006.03.010.

[2] Inoue, A., Jin, L., and Rossi, B. (2017). Rolling window selection for out-of-sample forecasting with time-varying parameters. Journal of Econometrics, 196(1), 55-67. DOI 10.1016/j.jeconom.2016.03.006.

[3] Pesaran, M. H., Pick, A., and Pranovich, M. (2013). Optimal forecasts in the presence of structural breaks. Journal of Econometrics, 177(2), 134-152. DOI 10.1016/j.jeconom.2013.04.002.

[4] Rossi, B. (2013). Advances in forecasting under instability. In G. Elliott and A. Timmermann (eds.), Handbook of Economic Forecasting, Volume 2B, 1203-1324. Elsevier. DOI 10.1016/B978-0-444-62731-5.00021-X.

[5] Clements, M. P., and Hendry, D. F. (1998). Forecasting Economic Time Series. Cambridge University Press. DOI 10.1017/CBO9780511599286.

[6] Menne, M. J., and Williams, C. N. (2009). Homogenization of temperature series via pairwise comparisons. Journal of Climate, 22(7), 1700-1717. DOI 10.1175/2008JCLI2263.1.

[7] van den Brakel, J., and Roels, J. (2010). Intervention analysis with state-space models to estimate discontinuities due to a survey redesign. The Annals of Applied Statistics, 4(2). DOI 10.1214/09-AOAS305.

[8] Zhane, K. (2026). What a multistate mortgage model can learn from public loan-level data, and what it cannot: instrument change, degenerate support and absent discrimination. Working paper (this programme), reference UK-M4.

[9] Venema, V. K. C., Mestre, O., Aguilar, E., Auer, I., Guijarro, J. A., Domonkos, P., et al. (2012). Benchmarking homogenization algorithms for monthly data. Climate of the Past, 8(1), 89-115. DOI 10.5194/cp-8-89-2012.

[10] Smith, P. A., van den Brakel, J., and Horsfield, G. (2024). Estimation of discontinuities from the introduction of tablet based data collection on the International Passenger Survey. Journal of Official Statistics, 40(4), 748-782. DOI 10.1177/0282423X241275836.

[11] Slavova, S., Costich, J. F., Luu, H., Fields, J., Gabella, B. A., Tarima, S., and Bunn, T. L. (2018). Interrupted time series design to evaluate the effect of the ICD-9-CM to ICD-10-CM coding transition on injury hospitalization trends. Injury Epidemiology, 5(1). DOI 10.1186/s40621-018-0165-8.

[12] Yang, H., Pasalic, E., Rock, P., Davis, J. W., Nechuta, S., and Zhang, Y. (2021). Interrupted time series analysis to evaluate the performance of drug overdose morbidity indicators shows discontinuities across the ICD-9-CM to ICD-10-CM transition. Injury Prevention, 27(Suppl 1), i35-i41. DOI 10.1136/injuryprev-2019-043522.

[13] Perez-Benito, F. J., Saez, C., Conejero, J. A., Tortajada, S., Valdivieso, B., and Garcia-Gomez, J. M. (2019). Temporal variability analysis reveals biases in electronic health records due to hospital process reengineering interventions over seven years. PLOS ONE, 14(8), e0220369. DOI 10.1371/journal.pone.0220369.

[14] Saez, C., Gutierrez-Sacristan, A., Kohane, I., Garcia-Gomez, J. M., and Avillach, P. (2020). EHRtemporalVariability: delineating temporal data-set shifts in electronic health records. GigaScience, 9(8). DOI 10.1093/gigascience/giaa079.

[15] Agniel, D., Kohane, I. S., and Weber, G. M. (2018). Biases in electronic health record data due to processes within the healthcare system: retrospective observational study. BMJ, 361, k1479. DOI 10.1136/bmj.k1479.

[16] Zhang, L.-C. (2012). Topics of statistical theory for register-based statistics and data integration. Statistica Neerlandica, 66(1), 41-63. DOI 10.1111/j.1467-9574.2011.00508.x.

[17] Andrews, D. W. K. (1993). Tests for parameter instability and structural change with unknown change point. Econometrica, 61(4), 821-856. DOI 10.2307/2951764.

[18] Bai, J., and Perron, P. (1998). Estimating and testing linear models with multiple structural changes. Econometrica, 66(1), 47-78. DOI 10.2307/2998540.

[19] Bai, J., and Perron, P. (2003). Computation and analysis of multiple structural change models. Journal of Applied Econometrics, 18(1), 1-22. DOI 10.1002/jae.659.

[20] Bai, J. (1997). Estimating multiple breaks one at a time. Econometric Theory, 13(3), 315-352. DOI 10.1017/S0266466600005831.

[21] Brown, R. L., Durbin, J., and Evans, J. M. (1975). Techniques for testing the constancy of regression relationships over time. Journal of the Royal Statistical Society, Series B, 37(2), 149-163. DOI 10.1111/j.2517-6161.1975.tb01532.x.

[22] Ploberger, W., and Krämer, W. (1992). The CUSUM test with OLS residuals. Econometrica, 60(2), 271-285. DOI 10.2307/2951597.

[23] Zeileis, A., Leisch, F., Hornik, K., and Kleiber, C. (2002). strucchange: an R package for testing for structural change in linear regression models. Journal of Statistical Software, 7(2), 1-38. DOI 10.18637/jss.v007.i02.

[24] Giacomini, R., and Rossi, B. (2009). Detecting and predicting forecast breakdowns. Review of Economic Studies, 76(2), 669-705. DOI 10.1111/j.1467-937X.2009.00545.x.

[25] Harrison, R., Kapetanios, G., and Yates, T. (2005). Forecasting with measurement errors in dynamic models. International Journal of Forecasting, 21(3), 595-607. DOI 10.1016/j.ijforecast.2005.03.002.

[26] Croushore, D., and Stark, T. (2001). A real-time data set for macroeconomists. Journal of Econometrics, 105(1), 111-130. DOI 10.1016/S0304-4076(01)00072-0.

[27] Orphanides, A., and van Norden, S. (2002). The unreliability of output-gap estimates in real time. Review of Economics and Statistics, 84(4), 569-583. DOI 10.1162/003465302760556422.

[28] Sjøberg, D. (1993). Quantifying schema evolution. Information and Software Technology, 35(1), 35-44. DOI 10.1016/0950-5849(93)90027-Z.

[29] Skoulis, I., Vassiliadis, P., and Zarras, A. V. (2015). Growing up with stability: how open-source relational databases evolve. Information Systems, 53, 363-385. DOI 10.1016/j.is.2015.03.009.

[30] Vassiliadis, P., Zarras, A. V., and Skoulis, I. (2015). How is life for a table in an evolving relational schema? Birth, death and everything in between. Lecture Notes in Computer Science (ER 2015), 453-466. DOI 10.1007/978-3-319-25264-3_34.

[31] Rahm, E., and Do, H. H. (2000). Data cleaning: problems and current approaches. IEEE Data Engineering Bulletin, 23(4), 3-13. http://sites.computer.org/debull/A00dec/A00DEC-CD.pdf

[32] Caveness, E., Suganthan G. C., P., Peng, Z., Polyzotis, N., Roy, S., and Zinkevich, M. (2020). TensorFlow Data Validation: data analysis and validation in continuous ML pipelines. Proceedings of the 2020 ACM SIGMOD International Conference on Management of Data, 2793-2796. DOI 10.1145/3318464.3384707.

[33] Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé, H., and Crawford, K. (2021). Datasheets for datasets. Communications of the ACM, 64(12), 86-92. DOI 10.1145/3458723.

[34] Fung, W., and Hsieh, D. A. (2000). Performance characteristics of hedge funds and commodity funds: natural vs. spurious biases. Journal of Financial and Quantitative Analysis, 35(3), 291. DOI 10.2307/2676205.

[35] Malkiel, B. G., and Saha, A. (2005). Hedge funds: risk and return. Financial Analysts Journal, 61(6), 80-88. DOI 10.2469/faj.v61.n6.2775.

[36] Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). Quantifying the measurement error on England and Wales EPC ratings. Energies, 12(18), 3523. DOI 10.3390/en12183523.

[37] Hardy, A., and Glew, D. (2019). An analysis of errors in the Energy Performance Certificate database. Energy Policy, 129, 1168-1178. DOI 10.1016/j.enpol.2019.03.022.

[38] Chareyron, S. (2026). The valuation of energy efficiency labels in the French housing market. Urban Studies, 63(9), 2054-2076. DOI 10.1177/00420980251410866.

[39] Lu, X., and Spaenjers, C. (2025). Energy labels, misreporting, and heuristic hedonic models. Real Estate Economics, 53(6), 1200-1222. DOI 10.1111/1540-6229.12535.

[40] Freddie Mac (2026). Single-Family Loan-Level Dataset: Release Notes, January 2026 edition. https://www.freddiemac.com/fmac-resources/research/pdf/release_notes.pdf (retrieved 2026-07-24).

[41] Ministry of Housing, Communities and Local Government. Energy Performance of Buildings Data: England and Wales, open data service; Unique Property Reference Number fields added to the published extract November 2021. https://get-energy-performance-data.communities.gov.uk/guidance/changes-to-the-format-and-methodology (retrieved 2026-07-24).

[42] Consumer Financial Protection Bureau (2015). Home Mortgage Disclosure (Regulation C) final rule, 80 FR 66128, 28 October 2015. https://www.federalregister.gov/documents/2015/10/28/2015-26607/home-mortgage-disclosure-regulation-c

[43] ADEME. Diagnostics de performance énergétique, open data: DPE Logements avant juillet 2021 (https://data.ademe.fr/datasets/dpe-france) and DPE Logements existants depuis juillet 2021 (https://data.ademe.fr/datasets/dpe03existant), data-fair aggregation API (retrieved 2026-07-23 and 2026-07-24).

[44] Rijksdienst voor Ondernemend Nederland. NTA 8800: energy labels registered from 1 January 2021 are calculated under NTA 8800; earlier labels under the previous methodologies. https://www.rvo.nl/onderwerpen/wetten-en-regels-gebouwen/energielabel-woningen/verschillen-overgang-tussen-nen-7120-en (retrieved 2026-07-24).

[45] Diebold, F. X., and Mariano, R. S. (1995). Comparing predictive accuracy. Journal of Business and Economic Statistics, 13(3), 253-263. DOI 10.1080/07350015.1995.10524599.

[46] BRE (2013). SAP 2012: The Government's Standard Assessment Procedure for Energy Rating of Dwellings, version 9.92. https://files.bregroup.com/SAP/SAP-2012_9-92.pdf (retrieved 2026-07-24).

[47] BRE (2015, 2016). RdSAP Conventions for RdSAP 9.92, version 8.1 (August 2015) and version 9.0 (August 2016). https://files.bregroup.com/bre-co-uk-file-library-copy/filelibrary/SAP/2012/RdSAP-Conventions.pdf (retrieved 2026-07-24).

[48] London EPC. Changes to the EPC process, 8 December 2014 (extra measurements and photographs mandatory). https://www.london-epc.co.uk/changes-epc-process/ (retrieved 2026-07-24; secondary source, and the computed monthly series dates the go-live independently).

[49] République française (2021). Arrêté du 31 mars 2021 relatif aux méthodes et procédures applicables au diagnostic de performance énergétique, JORF, applicable 1 July 2021. https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043353381

[50] Federal Financial Institutions Examination Council and Consumer Financial Protection Bureau. Public LAR data fields documentation, 2018 onwards schema. https://ffiec.cfpb.gov/documentation/publications/loan-level-datasets/lar-data-fields

[51] Consumer Financial Protection Bureau. Regulation C, 12 CFR Part 1003, partial exemptions under the Economic Growth, Regulatory Relief, and Consumer Protection Act (2018), reflected as Exempt tokens in the public register. https://www.consumerfinance.gov/rules-policy/regulations/1003/

## Appendix

### Appendix A. Schema chronology

Table A1 gives the documented schema events, their computed population starts, and the classification of Section 4.3. Mortgage-register population starts are backfill horizons of disclosure events dated years later, identical across all vintages originated before each horizon.

Table A1. Documented schema events and computed population starts by register.

| Register | Event and documentation | Fields | Computed population start | Class |
|---|---|---|---|---|
| Freddie SFLLD | Release 25, September 2020: disclosure of disaster delinquency, of the borrower payment-relief option, and of a deferred-payment-plan flag, backfilled to fixed horizons | delinquency_due_to_disaster; borrower_assistance_status_code; payment_deferral_flag | 2014-04; 2014-01; 2016-11 | reporting_only (assistance); phenomenon_linked (deferral, disaster) |
| Freddie SFLLD | Release 21, October 2018: estimated loan-to-value for cycles on or after April 2017 | estimated_loan_to_value | 2017-04 | reporting_only |
| Freddie SFLLD | Release 24, April 2020: removal unpaid principal balance and delinquent accrued interest, fully backfilled | zero_balance_removal_upb; delinquent_accrued_interest | 1999; 2000 | backfill exhibit (event invisible) |
| Freddie SFLLD | Release 28, July 2021: monthly modification cost, fully backfilled | current_month_modification_cost | 2000 | backfill exhibit (event invisible) |
| HMDA LAR | Regulation C final rule, 80 FR 66128, adopted 2015-10, effective 2018-01-01 | 59 fields born in 2018, including applicant_age_above_62 | 2018 | reporting_only |
| UK EPC | RdSAP 2012 (9.92) go-live, 8 December 2014 | mains_gas_flag; photo_supply; glazed_area; glazed_type; heat_loss_corridor | 2014-12 | reporting_only |
| UK EPC | property-reference fields added to the published extract, November 2021, backfilled | uprn; uprn_source | populated from 2012 | backfill exhibit (event invisible) |
| UK EPC | undocumented ramp | tenure | ramp 2012 to 2015 | undocumented |
| FR DPE | re-versioning, arrêté of 31 March 2021, applicable 1 July 2021 | 22-field schema replaced by 230-field schema | 2021-07 | reporting_only |
| FR DPE | publication-time geocoding enrichment of the old generation | latitude; longitude; geo_adresse | flat at about 0.82 across 2014 to 2021 | backfill exhibit (event invisible) |
| FR DPE | six silent births after the 2021 re-versioning, with no schema annotation | numero_dpe_immeuble_associe, facteur_couverture_solaire_n1, cop_generateur_n1_ecs_n1, type_energie_climatisation; surface_totale_capteurs_pv; nombre_module | 2022; 2024; 2026 | undocumented |
| NL EP-Online | NTA 8800 mandatory from 1 January 2021 [44] | methodology switch | 2021-01 (ten fields born, two retired) | reporting_only (documented and tested) |

### Appendix B. Field-matrix summary

Table B1 summarises the full-file and full-register field counts. The first row is the anchor of the census: a population-history reading without a lifecycle model would report 18 mid-window births in the mortgage register, where the documented schema events number four releases.

Table B1. Field-matrix summary by register.

| Register | Fields in schema | Mid-window population onsets | Documented schema births | Notes |
|---|---:|---:|---:|---|
| Freddie SFLLD | 32 | 18 | 4 releases | 14 of the 18 onsets are lifecycle_mechanical (2000 to 2001 liquidation and cost fields); 3 columns are fully backfilled and their events are invisible |
| UK EPC | 93 | 5 full-file births | 5 fields at one RdSAP 9.92 event | mains_gas_flag, photo_supply, glazed_area, glazed_type, heat_loss_corridor; the property-reference fields are a backfilled release event with no population signature |
| HMDA LAR (DC) | 46 (2017) rising to 99 (2018) | 59 born, 5 die | 59 fields at one rule | 30 renames conservatively counted as continuations, so 59 is a floor; Exempt-token share 2.11 per cent in most new financial fields |
| FR DPE | 22 rising to 230 | 6 silent post-2021 births | 1 re-versioning | 219 queryable, 11 description fields unqueryable; 3 substantive names survive the transition |
| NL EP-Online | 42 | 10 born and 2 retired at one event | 1 methodology switch | the only field deaths in the paper; 9 of the 10 births are exact structural zeros before the event, BAGPandIDs is not and is excluded from the demonstration |

### Appendix C. Per-register detector rankings

Table C1 gives the global battery for the four monthly registers. The mortgage-application register has two annual points and hosts no battery.

Table C1. Global detection battery by register. Binary-segmentation breaks are reported in detection order, root split first; the F for each is computed on its own subsample and is not comparable across recursion levels, so no cross-level ranking is given. The cumulative-sum column gives the statistic and its arg-max month.

| Register | Binary-segmentation breaks in detection order (F on own subsample, month) | Single-shift sup-F (month) | OLS-CUSUM (statistic, arg-max) | Dominant break |
|---|---|---|---|---|
| Freddie SFLLD | root 146.6 (2020-04, full sample, residual sd 0.559 pp); then 1,280.1 (2014-02, on the pre-2020 child subsample, residual sd 0.044 pp); then 257.3 (2021-08) | 146.6 (2020-04) | 4.03 (2020-03) | 2020-04 pandemic surge; the 2014-02 birthday is a secondary break (local sup-F 760.5) |
| UK EPC | root 7,405.9 (2014-12, residual sd 4.103 pp); then 21.4 (2014-05); then 28.8 (2016-09) | 7,405.9 (2014-12) | 5.05 (2014-12) | 2014-12 birthday |
| France DPE | root 148,628.1 (2021-07, residual sd 1.540 pp); then 4.5 (2024-07) | 148,628.1 (2021-07) | 6.08 (2021-06) | 2021-07 birthday |
| NL EP-Online | root 71,311.6 (2021-01, residual sd 2.033 pp); then 7.7 (2021-10, on the post-event child subsample, residual sd 2.609 pp) | 71,311.6 (2021-01) | 5.42 (2020-12) | 2021-01 birthday |

The local batteries, on windows centred on each documented event, give a sup-F of 760.5 at 2014-02 for the mortgage register on 2011-01 to 2016-12, a sup-F of 4,878.7 at 2014-12 for the certificate register on 2012-04 to 2017-11, and a sup-F of 35,527.6 at 2021-07 for the French register on 2018-07 to 2024-06, and a sup-F of 25,864.4 at 2021-01 for the Dutch register on 2018-01 to 2023-12, each at a permutation p of 0.0001. The Dutch local window gives a jump of 99.34 percentage points from a pre-mean of exactly zero, on a residual standard deviation of 2.62 points and a minimum detectable effect at 80 per cent power of 1.73 points.

Witness batteries on the same local windows give a sup-F of 303.0 with a 1.03-point decline breaking at 2013-10 for the ninety-days-past-due series, a sup-F of 254.1 with a 0.67-point rise breaking at 2013-03 for the modification flag, a sup-F of 57.8 with a 3.26-point decline breaking at 2016-07 for mains gas named in the main-heating description, and a sup-F of 119.6 with a 1.79-point decline breaking at 2022-10 for floor area recorded under either French generation's field name. Minimum detectable effects at 80 per cent power for these witness windows are 0.165, 0.117, 1.201 and 0.457 percentage points respectively.

### Appendix D. Provenance

Table D1. Data provenance. No accounts were created, no walls were bypassed, and the programme's per-paper download cap was not touched.

| Register | Country | Access | Extent | Retrieved |
|---|---|---|---|---|
| Freddie Mac SFLLD | United States | on disk | 27 origination-year vintages, 725,256,288 loan-months | on disk |
| UK EPC domestic (England and Wales) | United Kingdom | on disk | 15 lodgement-year files, 23,568,263 certificates, 93 columns | on disk |
| HMDA LAR (District of Columbia) | United States | open download | 2017 and 2018 files, 62,272 records, checksums in the project manifest | 2026-07-23 |
| France DPE (ADEME) | France | open aggregation API | both generations, 27,413,222 records, no sampling | 2026-07-23 and 2026-07-24 |
| NL EP-Online | Netherlands | complete file v20260701, 6,185,693 certificates, 42 columns, 120 registration months | free personal API key held outside the repository; no open licence, aggregates only | retrieved 2026-07-30 |
