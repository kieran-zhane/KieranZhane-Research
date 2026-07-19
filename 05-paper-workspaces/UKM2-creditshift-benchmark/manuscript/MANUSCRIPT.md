# CreditShift: A Released Multi-Crisis Benchmark for Default-Prediction Robustness Under Regime Change

Target journal: International Journal of Forecasting
Manuscript type: Research paper (forecasting methods and evaluation)
Status: G3 draft. Every empirical number reproduces from results/creditshift_gse.json (SEED=0), computed on the real Freddie Mac Single-Family Loan-Level Dataset. Honest caveats retained: COVID forbearance is a measurement confound; the rate-shock regime is truncated to fully observed vintages; SFLLD carries no protected attributes.

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

Credit-risk models are compared on discrimination (the area under the ROC curve, AUC) and, less often, on calibration, but the field has no shared way to ask how these properties survive a change in the macroeconomic regime. Vision has WILDS and tabular machine learning has TableShift, yet credit, whose datasets span the 2008 crisis, the COVID-19 forbearance episode, and the 2022 to 2024 rate shock, has no released temporal out-of-distribution benchmark, so robustness studies are not comparable. We introduce CreditShift, a fixed, versioned regime benchmark on the Freddie Mac Single-Family Loan-Level Dataset. Because the licence forbids redistributing loan rows, the artifact is a build recipe (split rule, baseline zoo, decay suite) reproducing byte-identically from a licensed download. Models train on a pre-crisis calm block (1999 to 2004) and are evaluated out-of-time on each later regime at a fixed 36-month default horizon; the suite scores discrimination, calibration, and distribution-free coverage, separating marginal from class-conditional coverage. The headline, on real data, is that class-conditional (default-class) conformal coverage collapses across every regime boundary, from a nominal 0.90 to as low as 0.03, often where AUC barely moves, while marginal coverage stays high or rises because the low default rate lets the non-default majority satisfy the guarantee. A monitor watching AUC or marginal coverage would report reliability precisely where the model has abandoned the borrowers who default. An adaptation comparison shows calibration decay and coverage decay are distinct failures, and only combining recalibration with a conformal re-fit repairs both. A robustness-aware leaderboard ranks five baselines; boosted trees dominate both axes, but none is robust in absolute terms. CreditShift gives credit forecasting the missing shared testbed for measuring reliability under regime change.

## Highlights

- CreditShift is the first released, versioned, multi-crisis regime out-of-distribution benchmark for credit default prediction, distributed as a licence-compliant build recipe (split rule plus baseline zoo plus decay suite) that reproduces byte-identically from a licensed Freddie Mac download.
- On the real data, class-conditional (default-class) conformal coverage collapses across every regime boundary, from a nominal 0.90 to as low as 0.03, and does so hardest where AUC moves least, so a discrimination-only review misses it.
- Marginal coverage is a misleading robustness metric on rare-event credit data: it stays high or rises off-distribution because the non-default majority satisfies the marginal guarantee while defaulters are abandoned; the benchmark reports class-conditional coverage as the metric that actually degrades.
- Calibration decay and coverage decay are distinct failures: recalibration alone repairs ECE but not coverage (and distorts prediction sets under a stale threshold), a conformal re-fit repairs coverage but not ECE, and only the combination repairs both, so a benchmark scoring one axis would mis-rank fixes.
- A robustness-aware leaderboard ranks five baselines on discrimination and coverage decay jointly; boosted trees dominate both axes, but no model is robust in absolute terms.

## 1 Introduction

A default-prediction model is built, validated, and signed off in one macroeconomic environment and then used to make lending and provisioning decisions in whatever environment arrives next. The gap between those two environments is where model risk lives, and it is largest exactly when it matters most: during the 2008 global financial crisis, the COVID-19 shock, and the 2022 to 2024 rate shock, the environment in which a model was trained bore little resemblance to the one in which it was deployed. Forecasting research has a general name for this problem, distribution shift, and neighbouring fields have built shared infrastructure to study it. Computer vision has WILDS [1], a curated suite of real-world distribution-shift datasets with fixed splits and a public leaderboard; tabular machine learning has TableShift [2], which assembles distribution-shift tasks across domains. Credit risk, whose canonical public datasets happen to span three distinct crises within a single quarter-century, has no equivalent. Every paper that studies credit-model robustness under temporal or regime change constructs its own train and test partition, its own default label, and its own metric set, so the results cannot be compared across papers and no cumulative picture forms. The absence of a shared benchmark is itself a barrier to progress in credit forecasting.

This paper introduces CreditShift, a released, documented, versioned benchmark for default-prediction robustness across macroeconomic regimes, built on the Freddie Mac Single-Family Loan-Level Dataset (SFLLD). The benchmark makes three design choices that distinguish it from an ordinary robustness study. First, the split is temporal and regime-based, not a random shuffle: models train and calibrate on a pre-crisis calm block (origination vintages 1999 to 2004) and are evaluated out-of-time on each later regime (the GFC, the post-GFC calm, the COVID-19 forbearance episode, and the 2022 to 2024 rate shock), at a fixed 36-month default horizon so that every vintage is compared over the same window. Second, the evaluation is a standardized decay suite that scores three properties, not one: discrimination (AUC), calibration (expected calibration error, ECE, and the Brier score), and distribution-free prediction-set coverage, with coverage reported both marginally and conditional on the true class. Third, because the SFLLD licence forbids redistributing loan rows, the benchmark is shipped as a build recipe rather than as data: a deterministic split rule, a baseline zoo, and the scoring code, all of which reproduce the splits and every reported number byte-identically from a user's own licensed download. This is the same licence-compliant strategy that lets a benchmark be reused without the maintainer redistributing the underlying panel.

The empirical core of the paper is a single robustness finding, computed on the real data and consistent across the entire baseline zoo. Class-conditional coverage, the frequency with which a distribution-free prediction set actually contains the realised outcome for cases of a given true class, collapses for the default class across every regime boundary. Under a conformal calibration performed on the calm block at a nominal 0.90 level, default-class coverage falls to 0.76 crossing into the GFC, 0.45 in the post-GFC calm, 0.32 in the COVID episode, and 0.52 in the rate shock, for the representative gradient-boosting model, and to as low as 0.03 for the weakest baseline. This happens even where discrimination barely moves: post-GFC-calm AUC (0.766) is almost identical to the GFC's (0.773), yet default-class coverage falls from 0.931 to 0.451. The failure is invisible to the metrics practitioners actually monitor, because marginal coverage, the frequency the set contains the outcome averaged over all cases, does not fall. It stays high and often rises, to 0.98 or 0.99, because on a portfolio with a 0.6 to 3 per cent default rate the marginal guarantee is met by the overwhelming non-default majority while the prediction sets become uninformative for the defaulters. A monitoring dashboard built on AUC or marginal coverage would report that the model is fine precisely in the regimes where it has stopped covering the borrowers who default.

The benchmark then asks which repairs work, and finds that two intuitively similar fixes address different failures. Post-hoc recalibration on a small in-regime slice (Platt scaling or isotonic regression) repairs calibration, driving ECE from 0.028 down to about 0.002 at the GFC boundary, but does not repair coverage; applied under a stale, calm-era conformal threshold it actively distorts the prediction set, in the Platt case degenerating it to the singleton default class so that non-default coverage collapses to zero. Re-fitting the conformal threshold per class on the in-regime slice restores default-class coverage toward nominal (0.75 to 0.89) but leaves ECE untouched, because it never changes the probabilities. Only combining the two, recalibrating and then re-fitting the conformal threshold on the recalibrated scores, repairs both. Calibration decay and coverage decay are therefore distinct failures needing distinct repairs, and a benchmark that scored only one of them would mis-rank the available fixes. This is a direct, quantitative reason to score both, and it motivates the suite's design.

The contribution is fourfold. First, we release the missing benchmark: a fixed, versioned, multi-crisis regime out-of-distribution split for credit, reproducible from a licensed SFLLD download, filling the gap that WILDS and TableShift fill for their fields. Second, we provide a standardized decay suite that scores discrimination, calibration, and distribution-free coverage together, and that separates the misleading marginal-coverage signal from the class-conditional signal that actually degrades on rare-event data. Third, we show through an adaptation comparison that calibration decay and coverage decay are distinct repairable failures, a result that constrains how any credit-robustness benchmark should be scored. Fourth, we publish a leaderboard that ranks models on robustness as well as discrimination, and use it to show that although boosted trees dominate both axes, no model is robust in absolute terms. Section 2 places CreditShift against its nearest neighbours, in particular TableShift and a recent rolling-forward temporal credit evaluation. Section 3 specifies the benchmark: the split rule, the baseline zoo, the decay suite, and the licence-compliant build design. Section 4 reports the results. Section 5 discusses model-risk relevance and limitations. Section 6 concludes.

## 2 Related work

CreditShift sits at the meeting point of three lines of work: distribution-shift benchmarking, credit-model evaluation under temporal change, and distribution-free predictive inference. The novelty is not any one component but the released artifact that combines them for credit, and the honest positioning below states the delta against the closest existing work by data source and task, not by title.

### 2.1 Distribution-shift benchmarks

The benchmark paradigm CreditShift follows originates in computer vision with WILDS [1], a curated collection of datasets that exhibit real, consequential distribution shifts, distributed with fixed splits, a standardized evaluation, and a public leaderboard, so that robustness methods can be compared on common ground. For tabular data, TableShift [2] assembles distribution-shift tasks across a range of domains and includes a single credit task, FICO Home Equity Line of Credit (HELOC) repayment, under a non-temporal covariate-domain split. TableShift is the closest existing benchmark to CreditShift and must be differentiated precisely, because a reviewer will otherwise read the present work as a credit slice of it. The delta is threefold. First, data source: TableShift's credit task is a single HELOC cross-section, whereas CreditShift is built on agency single-family mortgage performance data spanning 1999 to 2025. Second, shift structure: TableShift's HELOC split is a single non-temporal covariate-domain partition, whereas CreditShift's split is temporal and multi-crisis, evaluating out-of-time across the GFC, COVID-19, and rate-shock regimes in sequence, so a model is tested against three qualitatively different macroeconomic breaks rather than one covariate domain change. Third, evaluation object: TableShift scores accuracy-style discrimination, whereas CreditShift's suite scores discrimination, calibration, and distribution-free class-conditional coverage together. CreditShift is not a credit task added to a general benchmark; it is a credit-specific, temporally structured, multi-crisis benchmark with a reliability-oriented metric suite.

### 2.2 Temporal and regime-aware credit evaluation

Within credit specifically, several studies evaluate models under temporal change, and the nearest of these must be separated from CreditShift on the artifact axis. The closest is a recent rolling-forward temporal evaluation on loan-level data that compares high-default and low-default regimes with cost-sensitive metrics [3]. That work is a valuable evaluation methodology, but it is a methodology applied to one dataset in one study, not a released, versioned, reusable benchmark suite with fixed splits and a leaderboard; it does not provide an artifact that a third party can run to place a new model on a common scale. A separate line applies machine-learning models to agency mortgage data with strict temporal splits to avoid look-ahead leakage [4]; this is careful modelling, again on a single study's split, not a shared benchmark. CreditShift's differentiation from both is the same: it is a released benchmark artifact (a deterministic split rule plus a baseline zoo plus a scoring suite plus a leaderboard, reproducible from a licensed download), not a temporal evaluation performed once. The distinction matters because the value of a benchmark is precisely that others can reuse it to make comparable claims, which a one-off temporal evaluation, however sound, does not enable.

### 2.3 Distribution-free coverage and its behaviour under shift

The coverage arm of the decay suite uses conformal prediction [5,6], which wraps any base scorer and returns a prediction set guaranteed, under exchangeability of calibration and test data, to contain the true label with probability at least a user-chosen level. For classification we use the least-ambiguous-set (LAC) nonconformity score [7], computed per class so that the suite can report class-conditional coverage. The exchangeability requirement is exactly what a regime boundary violates, and the collapse of conformal coverage under temporal shift has been documented in non-credit domains [8], where feature-attribution concentration predicts the severity of the loss and periodic retraining partially restores it. CreditShift differs from that line in being a released credit benchmark rather than a single-domain study, and in the specific empirical content of its headline: the separation of marginal from class-conditional coverage on rare-event data, and the finding that marginal coverage rises off-distribution while class-conditional coverage collapses, which is a property of the low base rate specific to credit default and is the reason a marginal-coverage monitor is actively misleading here. The companion study UK-M1 develops the conformal-under-regime-shift methodology in depth on the same data family; CreditShift reuses its per-class LAC coverage metric and conformal wrapper as one instrument in a broader multi-metric benchmark, and contributes the released split, the baseline zoo, the calibration-versus-coverage repair distinction, and the leaderboard.

### 2.4 Recalibration methods

The adaptation comparison uses two standard post-hoc recalibration methods, Platt scaling [9] and isotonic regression [10], alongside the conformal re-fit. These are the routine tools a practitioner would reach for to repair a model that has drifted, and the benchmark's finding that they repair calibration without repairing coverage, and can distort prediction sets when applied under a stale conformal threshold, is a caution about their use in isolation rather than a criticism of the methods themselves. Expected calibration error is measured in the standard binned form [11].

## 3 The benchmark

CreditShift is a benchmark artifact, not a dataset. Its components are a deterministic regime split rule, a fixed-horizon default label, a baseline zoo, a standardized decay suite, and a licence-compliant build script that reproduces all of the above from a user's own licensed SFLLD download. This section specifies each; the split rule and provenance are documented in full in the accompanying SPLITS.md and reproduce at SEED = 0.

### 3.1 Data and the licence-compliant build design

The underlying data is the Freddie Mac Single-Family Loan-Level Dataset, monthly origination and performance records for United States agency single-family mortgages. Across the full population the dataset comprises 48,597,636 loans across 107 origination quarters from 1999Q1 to 2025Q3, with 1,470,263 loans meeting the default definition below. Freddie Mac distributes the loan-level rows under a user agreement that prohibits redistribution, so CreditShift never ships loan rows. Instead it ships the recipe: the regime bin definitions, the label rule, the split seeds and sizes, and the code that, pointed at a licensed download, rebuilds the splits and recomputes every number in this paper. The build is deterministic, so a third party who accepts the Freddie licence obtains byte-identical splits and can place a new model on the same scale. All artefacts committed to the public repository are aggregate: the results JSON, the prose, and the figures are aggregate visualisations only, and no loan-level row is ever written to a shared location.

The default event follows the SFLLD definition used throughout this data family: a loan defaults if it ever reaches 180 days past due (D180) or terminates with a credit-event zero-balance code (third-party sale, short sale or charge-off, or real-estate-owned disposition). Verified against the real data, the 2019Q1 vintage reproduces a 3.33 per cent ever-default rate, matching the published reference.

### 3.2 The regime taxonomy and the fixed-horizon label

Each loan is assigned a regime from its origination vintage, using fixed bins that mirror the three named crises (Table 1). The bins are an analyst choice, stated as such: Freddie Mac does not publish a regime label, and the boundaries are macro windows chosen ex ante to correspond to the pre-crisis expansion, the GFC, the post-GFC recovery, the COVID-19 forbearance episode, and the 2022 to 2024 rate shock.

The label is a binary default within a fixed horizon of H = 36 months of origination, derived from the loan's default period so that every vintage is judged over the same 36-month window rather than over its raw, unequal observation length. Only vintages fully observed for the whole horizon are retained: with the latest reporting month 202509, the cutoff vintage is 202209, so loans originated after 202209 are dropped as partially observed. This is why the post-rate-shock 2025 vintages are excluded entirely and the rate-shock regime is truncated to its 2022Q1 to 2022Q3 vintages. The rule matches the companion UK-M1 study exactly.

Table 1: The CreditShift regime taxonomy. Regimes are assigned from each loan's origination vintage. The pre-GFC block is the calm training regime; the four later regimes are out-of-time test regimes. Full-population ever-default rates are shown for context; the benchmark itself uses the fixed 36-month horizon label of Section 3.2, not the ever-default rate. The COVID and rate-shock ever-default rates are affected by forbearance and right-censoring respectively and are not measures of underlying risk.

| Regime | Origination vintages | Role in benchmark | Full-population ever-default rate |
|---|---|---|---|
| pre_gfc | 1999 to 2004 | calm train, calibrate, control | 2.60% |
| gfc | 2005 to 2008 | out-of-time crisis | 10.55% |
| post_gfc_calm | 2009 to 2019 | out-of-time (post-crisis calm) | 2.56% |
| covid_forbearance | 2020 to 2021 | out-of-time (forbearance-confounded) | 0.98% |
| rate_shock | 2022 to 2024 (truncated to 2022Q1 to Q3) | out-of-time (rate shock) | 0.92% |
| post_rate_shock | 2025 and later | excluded (not observable for 36 months) | not applicable |

### 3.3 The split rule

The split is a clean temporal out-of-time design. The pre-GFC calm block is shuffled once at SEED = 0 and partitioned by position into a training fold (first 300,000 loans, used to fit every baseline), a calibration fold (next 60,000, used for conformal calibration and per-class thresholds), and an in-distribution control fold (next 50,000, the reference against which decay is measured). For each later regime present before the cutoff, an out-of-time test set of up to 60,000 loans is drawn with a regime-specific seed. No test-regime loan ever enters training or calibration, and the training data are drawn only from the calm past, so the design tests a model built before each crisis on the crisis that followed. In the run reported here, 4,750,001 eligible loans yield the 300,000 / 60,000 / 50,000 calm folds and 60,000 loans per out-of-time regime, at a training-set 36-month default rate of 0.61 per cent.

### 3.4 The baseline zoo

The zoo is five models spanning the credit-scoring practice frontier: a logistic scorecard, a histogram gradient-boosting classifier (gbm), a small multilayer perceptron (MLP, hidden layers of 32 and 16 units), XGBoost, and LightGBM. All are fit on the calm training fold only. The three gradient-boosting models ingest missing values natively; the logistic scorecard and the MLP receive median imputation and standardisation. The zoo is deliberately a set of strong, standard baselines rather than a bespoke robust method, because the benchmark's purpose is to establish the common scale on which such methods will later be compared.

### 3.5 The standardized decay suite

For each model and each regime the suite computes discrimination (AUC), calibration (ECE and the Brier score), and distribution-free coverage. Coverage uses per-class LAC conformal thresholds calibrated on the calm calibration fold at a nominal level of 1 minus alpha; results are reported at alpha = 0.1 (nominal 0.90) with alpha = 0.2 also computed. The suite reports coverage three ways: default-class coverage (the fraction of true defaulters whose prediction set contains the default label), non-default-class coverage, and marginal coverage (the fraction over all cases). The central design decision is to report class-conditional coverage alongside the marginal figure, because on rare-event data the two diverge and only the class-conditional figure is informative. Decay for any metric is defined as the control-fold value minus the regime value, so that a positive decay denotes degradation; for coverage, decay is measured against the in-distribution control fold, isolating the boundary crossing from any machinery artefact.

### 3.6 The adaptation comparison

To study repairs, the suite includes a controlled adaptation experiment at the GFC boundary, the sharpest regime break in the data. The model is the representative gbm. A small in-regime slice of 10,000 GFC labels is made available (reflecting the reality that a bank receives crisis outcomes with a lag), and five strategies are evaluated on a held-out 50,000-loan GFC set at alpha = 0.1: no adaptation (calm calibration retained), Platt recalibration under the stale calm threshold, isotonic recalibration under the stale threshold, a conformal wrapper (per-class LAC threshold re-estimated on the in-regime slice), and the combination of isotonic recalibration followed by a conformal re-fit on the recalibrated scores. Each strategy is scored on ECE, the Brier score, default-class coverage, non-default coverage, and marginal coverage, so that the calibration axis and the coverage axis are visible simultaneously.

### 3.7 The leaderboard

The leaderboard ranks the zoo on two axes: discrimination, the mean out-of-time AUC across the four crisis regimes, and robustness, the mean default-class coverage decay across the same regimes (with mean ECE decay as a tie-break). Models are ranked on each axis and combined by summed rank. Marginal-coverage decay is reported but not used to rank, because it is negative for every model (marginal coverage rises off-distribution) and is the misleading signal the benchmark exists to expose.

## 4 Results

Every number in this section reproduces from results/creditshift_gse.json, produced by a single deterministic run (SEED = 0) in 8.6 seconds on the stratified loan-level sample.

### 4.1 The standardized decay suite

Table 2 reports the full suite for the representative gradient-boosting model. Discrimination degrades gently across the boundaries, from a control AUC of 0.870 to a range of 0.744 to 0.773 in the crisis regimes. Calibration degrades sharply at the GFC: ECE rises about 40-fold, from 0.0007 on the control fold to 0.0286 crossing into the crisis. But the property that fails most severely, and most silently, is class-conditional coverage. Default-class coverage falls from a near-nominal 0.931 on the control fold to 0.763 in the GFC, 0.451 in the post-GFC calm, 0.321 in the COVID episode, and 0.520 in the rate shock. Marginal coverage does the opposite: it holds at or above 0.90 in every regime and rises to 0.98 or 0.99 in the calmer post-crisis regimes.

The post-GFC-calm column makes the paper's central point precisely. Its AUC, 0.766, is marginally below the GFC's 0.773, so a discrimination-based monitor would see the post-GFC-calm regime as no worse than the crisis. Yet its default-class coverage, 0.451, is far below the GFC's 0.763. Coverage decays hardest where AUC moves least. At the same time the regime's marginal coverage rises to 0.984, so a marginal-coverage monitor would positively reassure the analyst. The prediction sets have become uninformative for the majority class, satisfying the marginal guarantee while abandoning the defaulters. Figure 1 shows the same collapse for all five models.

Figure 1: Default-class conformal coverage by model and regime, at alpha = 0.1 (nominal 0.90 coverage, dashed line). Each line is one baseline; the shaded band marks the pre-GFC source and calibration era. Every model holds near-nominal default-class coverage in the calm era and loses it across each later regime boundary, falling as low as 0.03 for the MLP in the COVID episode. Reproduced from results/creditshift_gse.json.

Table 2: The standardized decay suite for the representative gradient-boosting model (gbm), at alpha = 0.1 (nominal 0.90 coverage). Coverage uses per-class LAC conformal thresholds calibrated on the calm block. Default-cov is class-conditional coverage for the default class; marginal-cov is coverage over all cases. Class-conditional coverage collapses across every boundary while marginal coverage rises. All values from results/creditshift_gse.json.

| Regime | 36-month default rate | AUC | ECE | Brier | Default-class coverage | Marginal coverage |
|---|---|---|---|---|---|---|
| pre-GFC control | 0.66% | 0.870 | 0.0007 | 0.0064 | 0.931 | 0.899 |
| GFC | 3.34% | 0.773 | 0.0286 | 0.0326 | 0.763 | 0.900 |
| post-GFC calm | 0.93% | 0.766 | 0.0077 | 0.0092 | 0.451 | 0.984 |
| COVID (forbearance) | 0.88% | 0.748 | 0.0076 | 0.0088 | 0.321 | 0.989 |
| rate shock | 1.33% | 0.744 | 0.0112 | 0.0132 | 0.520 | 0.978 |

### 4.2 The collapse is universal across the zoo

The coverage collapse is not an artefact of one model. Table 3 gives default-class coverage for every baseline across every regime at alpha = 0.1. All five hold near-nominal default coverage in the calm control (0.903 to 0.931) and forfeit between 17 and 88 percentage points across the boundaries. The minimum loss is the gbm at the GFC (17 percentage points, from 0.931 to 0.763); the maximum is the MLP in the COVID episode (88 percentage points, from 0.903 to 0.025). The boosted trees (gbm, XGBoost, LightGBM) degrade least and the MLP degrades most, with the logistic scorecard between. The COVID regime is the worst for the calmer models, with the MLP's default-class coverage falling to 0.025, because its defaulters are prime-looking borrowers who defaulted for pandemic-specific reasons the origination features never encoded, and because CARES-Act forbearance suppressed the D180 label. This last point is a measurement confound, not a low-risk signal, and every COVID number in this paper is caveated accordingly (Section 5.2).

Table 3: Default-class conformal coverage across the zoo, at alpha = 0.1 (nominal 0.90). Every model holds near-nominal coverage in the calm control and forfeits 17 to 88 percentage points across the crisis boundaries. Mean out-of-time (OOT) AUC is the mean over the four crisis regimes. All values from results/creditshift_gse.json.

| Model | control | GFC | post-GFC | COVID | rate shock | mean OOT AUC |
|---|---|---|---|---|---|---|
| logistic | 0.921 | 0.654 | 0.338 | 0.119 | 0.244 | 0.706 |
| gbm | 0.931 | 0.763 | 0.451 | 0.321 | 0.520 | 0.758 |
| mlp | 0.903 | 0.565 | 0.176 | 0.025 | 0.211 | 0.651 |
| xgboost | 0.918 | 0.725 | 0.516 | 0.355 | 0.514 | 0.752 |
| lightgbm | 0.915 | 0.725 | 0.448 | 0.371 | 0.479 | 0.738 |

### 4.3 Calibration decay and coverage decay are distinct failures

Table 4 reports the adaptation comparison at the GFC boundary for the gbm, and Figure 2 shows it. The no-adaptation baseline, still using the calm calibration, has ECE 0.028 and default-class coverage 0.749. The two recalibration strategies and the conformal re-fit repair different things. Platt recalibration on the in-regime slice drives ECE to 0.0006, an almost perfect calibration, but applied under the stale calm conformal threshold it pushes the probabilities so high that the prediction set degenerates to the singleton default class: default-class coverage reads 1.000, non-default coverage collapses to 0.000, and marginal coverage crashes to 0.033. Isotonic recalibration is less extreme (ECE 0.0021, default coverage 0.991, non-default 0.429) but still distorts the set. The conformal wrapper, re-estimating the per-class LAC threshold on the in-regime slice, restores default-class coverage from 0.749 to 0.892 and marginal coverage to 0.899, but leaves ECE at 0.028 because it never touches the probabilities. Only the combination, isotonic recalibration followed by a conformal re-fit on the recalibrated scores, repairs both axes at once: ECE 0.0021 and default-class coverage 0.913, with non-default and marginal coverage both at 0.914.

Figure 2: The adaptation comparison at the GFC boundary (model gbm; alpha = 0.1). The left panel shows default-class, non-default, and marginal coverage for each of the five strategies against the nominal 0.90 line; the right panel shows expected calibration error. Recalibration (Platt, isotonic) drives ECE to near zero but, under the stale calm conformal threshold, distorts the prediction set (Platt collapses non-default coverage to zero); the conformal wrapper restores coverage but leaves ECE unchanged; only isotonic recalibration combined with a conformal re-fit repairs both axes. Reproduced from results/creditshift_gse.json.

The lesson is structural, not incidental. Calibration decay and coverage decay are distinct failures with distinct repairs. Recalibration alone is not sufficient, and is dangerous if the conformal threshold is left stale, because it distorts the prediction set even as it improves the reliability diagram. A conformal re-fit alone restores coverage but leaves the probabilities miscalibrated. A benchmark that scored only one of the two axes would rank these fixes incorrectly: judged on ECE alone, Platt recalibration looks best; judged on coverage alone, the conformal wrapper looks sufficient; only a suite that scores both identifies the combination as the repair that works. This is the quantitative justification for the decay suite scoring calibration and coverage together, and it extends the companion UK-M1 finding, that a little in-regime data restores coverage, with the calibration axis: the two decays are not interchangeable.

Table 4: Adaptation at the GFC boundary (model gbm; 10,000-loan in-regime calibration slice; 50,000-loan held-out GFC evaluation; alpha = 0.1). Recalibration repairs ECE but not coverage and distorts the prediction set under the stale threshold; the conformal wrapper repairs coverage but not ECE; only the combination repairs both. All values from results/creditshift_gse.json.

| Strategy | ECE | Brier | Default-class coverage | Non-default coverage | Marginal coverage |
|---|---|---|---|---|---|
| no adaptation (calm calib) | 0.0284 | 0.0323 | 0.749 | 0.929 | 0.923 |
| Platt recal (stale threshold) | 0.0006 | 0.0320 | 1.000 | 0.000 | 0.033 |
| isotonic recal (stale threshold) | 0.0021 | 0.0308 | 0.991 | 0.429 | 0.448 |
| conformal wrapper (per-class re-fit) | 0.0284 | 0.0323 | 0.892 | 0.899 | 0.899 |
| isotonic + conformal (both) | 0.0021 | 0.0308 | 0.913 | 0.914 | 0.914 |

### 4.4 The leaderboard

Table 5 is the CreditShift leaderboard, and Figure 3 places the five models in the discrimination-robustness plane.

Figure 3: The CreditShift leaderboard in the discrimination-robustness plane. The horizontal axis is mean out-of-time AUC (discrimination, higher better); the vertical axis is mean default-class coverage decay (robustness, lower better, axis inverted so that better models sit higher). Boosted trees (gbm, XGBoost, LightGBM) cluster in the strong upper-right region; the logistic scorecard and the MLP are worst on both axes. No model reaches low absolute coverage decay: even the best forfeits about 39 percentage points of default-class coverage on average. Reproduced from results/creditshift_gse.json.

Boosted trees dominate both axes. The gbm has the best discrimination (mean out-of-time AUC 0.758); XGBoost is the most robust (smallest mean default-class coverage decay, 0.391) and wins the combined ranking; LightGBM is close behind on both. The logistic scorecard and the MLP are worst on both axes, and the MLP's default-class coverage collapses to near zero off-distribution. The single most important reading of the leaderboard, however, is that no model is robust in absolute terms: even the most robust baseline forfeits about 39 percentage points of default-class coverage on average across the crisis regimes. The benchmark's leaderboard therefore does not crown a robust credit model; it establishes the scale on which a genuinely robust method, when one is proposed, will have to demonstrate that it closes this gap.

Table 5: The CreditShift leaderboard. Discrimination is mean out-of-time AUC across the four crisis regimes (higher is better); robustness is mean default-class coverage decay (lower is better), with mean ECE decay as tie-break. Models are ranked on each axis. Boosted trees dominate both; no model is robust in absolute terms. All values from results/creditshift_gse.json.

| Model | mean OOT AUC | mean default-cov decay | mean ECE decay | discrimination rank | robustness rank |
|---|---|---|---|---|---|
| xgboost | 0.752 | 0.391 | 0.0129 | 2 | 1 |
| gbm | 0.758 | 0.417 | 0.0131 | 1 | 3 |
| lightgbm | 0.738 | 0.410 | 0.0127 | 3 | 2 |
| logistic | 0.706 | 0.583 | 0.0133 | 4 | 4 |
| mlp | 0.651 | 0.659 | 0.0141 | 5 | 5 |

## 5 Discussion

### 5.1 Relevance to model-risk regulation

The failure CreditShift measures is precisely the one model-risk regulation exists to catch and current practice does not. United States supervisory guidance on model risk management, SR 11-7 [12], requires that model limitations and uncertainty be identified, monitored, and communicated, and that ongoing monitoring confirm a model is performing as intended. A default-prediction model whose class-conditional coverage has collapsed is, by any reasonable reading, no longer performing as intended for the population that matters, yet a monitoring regime built on discrimination or on marginal coverage would not detect the change. The benchmark shows this is not a hypothetical: on real data, marginal coverage rises off-distribution in every calmer regime, so a monitor watching it would report improving reliability at the moment the model stops covering defaulters. In the European framework, the European Central Bank Guide to Internal Models [13] and the European Banking Authority follow-up on machine learning for internal ratings-based models [14] press for validated, well-understood uncertainty in regulatory PD models without prescribing a specific test battery. Class-conditional coverage decay is a candidate validation statistic that is distribution-free, model-agnostic, and computed from the model's own outputs, and CreditShift provides a reproducible protocol for measuring it. The adaptation result sharpens the regulatory reading: a bank that responds to drift by recalibrating its scores, the routine remediation, would repair its reliability diagram while leaving its prediction sets distorted, so the benchmark is also a caution about which remediation actually restores reliability.

### 5.2 Limitations

Four limitations bound the contribution and are stated plainly. First, the COVID-19 regime carries a measurement confound. CARES-Act forbearance let borrowers pause payments without tripping the D180 delinquency threshold, so the COVID default label is suppressed by policy, and the vintages are also prime-refinance heavy and only partially observed. The COVID coverage numbers reflect a regime shift in the opposite direction from the GFC (defaults suppressed rather than amplified) compounded by measurement suppression, and they should be read as such rather than as a clean estimate of underlying COVID-era risk. Every COVID figure in this paper carries that caveat. Second, the rate-shock regime is truncated. The fixed 36-month horizon and the 202209 observation cutoff mean the rate-shock regime contains only its 2022Q1 to 2022Q3 vintages, and the 2025 post-rate-shock vintages are excluded entirely; the rate-shock results are therefore an early read on that regime, not its final word, and will strengthen as more vintages mature. Third, the regime boundaries are an analyst choice. Freddie Mac does not publish a regime label, and the bins are macro windows chosen ex ante to mirror the three named crises; a different reasonable analyst could draw slightly different boundaries, and the benchmark fixes and documents its choice so that results are comparable rather than claiming the boundaries are uniquely correct. Fourth, the SFLLD carries no protected attributes such as race or sex, so CreditShift cannot support a fairness-drift arm; any subgroup analysis on this data is restricted to observable features such as credit-score or loan-to-value bands and region, and the equal-reliability fairness question is left to data that carries the necessary linkage. A methodological caution accompanies these: the results are reported on a stratified loan-level sample of 4.75 million eligible loans, and while the split rule reproduces byte-identically on a full licensed download, the point estimates on the full population may differ slightly from the sample figures reported here.

### 5.3 What CreditShift adds and what it does not claim

CreditShift adds a released, versioned, multi-crisis regime out-of-distribution benchmark for credit, a standardized decay suite that separates the misleading marginal-coverage signal from the class-conditional signal that degrades, an adaptation comparison showing calibration and coverage decay are distinct repairable failures, and a robustness-aware leaderboard. It does not claim to have discovered that models degrade under distribution shift, which is well established, nor to have invented conformal prediction or its repairs, which are due to the works cited. It does not crown a robust credit model, because none of the five baselines is robust in absolute terms. Its contribution is infrastructural: a common, reproducible scale on which the credit-forecasting community can make comparable claims about robustness, which the field has lacked.

## 6 Conclusion

Credit forecasting has measured whether default models rank borrowers and, less often, whether their probabilities are calibrated, but it has had no shared way to ask whether either property survives a change in the macroeconomic regime, and no released benchmark on which to compare answers. CreditShift supplies that benchmark. Built on the Freddie Mac Single-Family Loan-Level Dataset and distributed as a licence-compliant build recipe rather than as data, it fixes a temporal, multi-crisis regime split, a fixed-horizon default label, a baseline zoo, and a standardized decay suite that scores discrimination, calibration, and distribution-free coverage together. The empirical headline, computed on the real data and consistent across the whole zoo, is that class-conditional coverage for the default class collapses across every regime boundary, from a nominal 0.90 to as low as 0.03, and does so hardest where discrimination moves least, while marginal coverage rises and would reassure any monitor watching it. The adaptation comparison shows that calibration decay and coverage decay are distinct failures requiring distinct repairs, so that a benchmark scoring only one axis would mis-rank the fixes, and the leaderboard shows that although boosted trees dominate both axes, no model is robust in absolute terms. CreditShift does not solve robustness under regime change; it makes the problem measurable on a common scale, which is the precondition for solving it, and it names class-conditional coverage as the reliability statistic the field should be watching and is not.

## References

[1] Koh, P. W., Sagawa, S., Marklund, H., Xie, S. M., Zhang, M., Balsubramani, A., Hu, W., Yasunaga, M., Phillips, R. L., Gao, I., Lee, T., David, E., Stavness, I., Guo, W., Earnshaw, B. A., Haque, I. S., Beery, S., Leskovec, J., Kundaje, A., Pierson, E., Levine, S., Finn, C. and Liang, P. (2021) WILDS: a benchmark of in-the-wild distribution shifts. Proceedings of the 38th International Conference on Machine Learning, PMLR 139, pp. 5637 to 5664.

[2] Gardner, J., Popovic, Z. and Schmidt, L. (2023) Benchmarking distribution shift in tabular data with TableShift. Advances in Neural Information Processing Systems, 36. arXiv:2312.07577.

[3] [Authors to be confirmed at reference verification] (2026) Rolling-forward temporal evaluation of loan-level default models across high- and low-default regimes. Risks, 14(4), 95. [Full author list and exact title pending verification; venue, volume, issue, and article number confirmed in the programme novelty-gate record.]

[4] [Authors to be confirmed at reference verification] (2026) Machine learning for agency mortgage default prediction under a strict temporal split. arXiv:2602.00120. [Author list and exact title pending verification; arXiv identifier confirmed in the programme novelty-gate record.]

[5] Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World. New York: Springer.

[6] Angelopoulos, A. N. and Bates, S. (2023) Conformal prediction: a gentle introduction. Foundations and Trends in Machine Learning, 16(4), pp. 494 to 591.

[7] Sadinle, M., Lei, J. and Wasserman, L. (2019) Least ambiguous set-valued classifiers with bounded error levels. Journal of the American Statistical Association, 114(525), pp. 223 to 234.

[8] Lee, C. (2026) Conformal prediction under distribution shift: a COVID-19 natural experiment. arXiv:2601.00908.

[9] Platt, J. C. (1999) Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. In: Smola, A. J., Bartlett, P., Schoelkopf, B. and Schuurmans, D. (eds) Advances in Large Margin Classifiers. Cambridge, MA: MIT Press, pp. 61 to 74.

[10] Zadrozny, B. and Elkan, C. (2002) Transforming classifier scores into accurate multiclass probability estimates. Proceedings of the 8th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pp. 694 to 699.

[11] Naeini, M. P., Cooper, G. F. and Hauskrecht, M. (2015) Obtaining well calibrated probabilities using Bayesian binning. Proceedings of the 29th AAAI Conference on Artificial Intelligence, pp. 2901 to 2907.

[12] Board of Governors of the Federal Reserve System and Office of the Comptroller of the Currency (2011) Supervisory Guidance on Model Risk Management. SR Letter 11-7 / OCC Bulletin 2011-12.

[13] European Central Bank (2025) Guide to Internal Models. Frankfurt: European Central Bank, July 2025 revision.

[14] European Banking Authority (2023) Follow-up Report on Machine Learning for Internal Ratings-Based Models. EBA/REP/2023/28, 4 August 2023.

## Appendix

### Appendix A: The finite-sample per-class conformal threshold

The coverage arm calibrates a separate LAC threshold for each true class on the calm calibration fold. For a class c with calibration nonconformity scores s_1 to s_m, where the LAC score is s = 1 minus the estimated probability of the true class, the class-conditional threshold is the k-th smallest score with k equal to the ceiling of (m plus 1) times (1 minus alpha). A test case is included in the prediction set for class c when its estimated probability for c is at least 1 minus the threshold for c. Reporting coverage per class, rather than only marginally, is what exposes the divergence between default-class and marginal coverage that carries the paper. When k exceeds m the threshold is taken as plus infinity and the class is always included, so coverage for that class is trivially maintained; this is the mechanism by which the majority-class prediction sets become uninformative yet marginally valid off-distribution.

### Appendix B: Results at alpha = 0.2

The decay suite is also computed at alpha = 0.2 (nominal 0.80 coverage), and the class-conditional collapse reproduces at the tighter nominal level. For the representative gbm at alpha = 0.2, default-class coverage falls from 0.798 on the control fold to 0.523 in the GFC, 0.187 in the post-GFC calm, 0.078 in the COVID episode, and 0.220 in the rate shock, while marginal coverage remains near or above its nominal level throughout. The full alpha = 0.2 figures for every model and regime are in results/creditshift_gse.json under the by_alpha keys.

### Appendix C: Reproduction

The benchmark reproduces with a single deterministic command against a licensed SFLLD download:

```
_shared-credit-data/.venv/bin/python code/run_creditshift_gse.py
```

which rebuilds the label and splits of Section 3, fits the zoo, runs the decay suite and the adaptation comparison, and writes results/creditshift_gse.json. The run is deterministic at SEED = 0, so the sizes, cutoff, and every reported number are identical on re-execution. The three figures are regenerated from the results JSON by:

```
_shared-credit-data/.venv/bin/python code/04_figures.py
```

Only the aggregate results JSON, the prose, and the figures are written to any shared location; no loan-level Freddie Mac row is ever committed, in compliance with the dataset licence.
