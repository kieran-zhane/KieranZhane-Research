# Coverage Is Not Discrimination: Distribution-Free Default Prediction When the Macro Regime Moves

Target journal: European Journal of Operational Research
Manuscript type: Innovative Applications of O.R. / Decision Analytics
Status: G3 draft. Data-independent sections written to final quality. Every empirical regime-shift, lifetime-PD, and fairness headline is stated as a pre-registered hypothesis, because the Freddie Mac and Fannie Mae panel that will test it is registration-gated and has not been run. Section 6 reports machinery-validation numbers on synthetic and public data, labelled as such throughout.

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

Credit risk models are evaluated on discrimination (AUC, the Gini coefficient) and on point calibration, but almost never on coverage: the frequency with which a stated predictive set or interval actually contains the realised outcome. Conformal prediction supplies distribution-free, finite-sample coverage guarantees, yet those guarantees rest on exchangeability between calibration and deployment data, and exchangeability is exactly what a macroeconomic regime shift destroys. Loan portfolios violate exchangeability most severely at the moments (the 2008 financial crisis, the COVID-19 shock, the 2022 to 2024 rate shock) when a reliable uncertainty statement matters most. This paper sets out a decision-analytic framework and a pre-registered study for probability-of-default (PD) prediction under regime shift. We formalise the regime-conditional coverage gap as the statistic that carries the argument, specify split, Mondrian (group-conditional), covariate-shift-weighted, and adaptive conformal predictors, and extend the construction to a conformalised discrete-time survival band for lifetime PD under IFRS 9. The central empirical claim is stated here as a pre-specified hypothesis to be tested on the Freddie Mac and Fannie Mae Single-Family Loan Performance data (1999 to 2025): standard split-conformal PD sets calibrated before a regime boundary will lose marginal and regime-conditional coverage after it, and adaptive conformal inference will restore long-run coverage at a quantifiable set-size cost that we translate into a capital-buffer impact. No genuine GSE result is reported. To show the estimators are implemented correctly and behave as the theory predicts, we validate the full machinery on a controlled synthetic panel with known ground truth and on the UCI Taiwan credit-card cross-section: split conformal holds nominal coverage under exchangeability (Taiwan, 0.898 at a 0.90 target), loses it across a synthetic macro-shock boundary (0.811), and adaptive conformal inference restores it (0.900). These are method-validation figures with known ground truth, not empirical findings about any lender.

## Highlights

- Coverage, not AUC, is proposed as the governing reliability metric for probability-of-default models, and the regime-conditional coverage gap is named as the statistic that carries the argument.
- A pre-registered analysis plan specifies exactly what split, Mondrian, weighted, and adaptive conformal predictors will compute on the Freddie Mac and Fannie Mae panel across the 2008, COVID-19, and 2022 to 2024 regimes, with the hypotheses fixed before the data are seen.
- A conformalised discrete-time survival band extends distribution-free coverage from one-period PD to lifetime PD, matching the IFRS 9 accounting horizon.
- Group-conditional (Mondrian) conformal prediction is framed as an equal-reliability fairness object: equal coverage across borrower groups, distinct from parity of point predictions.
- All estimators are validated on synthetic data with known ground truth and on a public credit cross-section; the negative-then-repair result (coverage lost under shift, restored by adaptation) is reproduced in miniature before any confidential data are touched.

## 1 Introduction

A probability-of-default (PD) model that reports a single number, say a 3 per cent chance of default over the next year, tells a credit officer nothing about how much to trust that number. Two models can agree on the point estimate and disagree entirely on the width of the plausible range around it. The operational research and credit-scoring literatures have overwhelmingly evaluated PD models on their ability to rank borrowers, through the area under the ROC curve (AUC) or the Gini coefficient, and, less often, on point calibration through reliability diagrams or the Brier score. Neither answers the question a risk committee actually asks under stress: if the model states an interval or a discrete prediction set, how often does the realised outcome fall inside it, and does that frequency hold up when the economy turns.

Conformal prediction [1,2] answers exactly that question. Given any base classifier or regressor that emits a score, split-conformal prediction calibrates a threshold on a held-out set and returns, for each new case, a prediction set guaranteed to contain the true label with probability at least 1 minus a user-chosen level alpha. The guarantee is distribution-free and finite-sample: it needs no parametric assumption about the data-generating process and holds for any sample size. It has one requirement. The calibration data and the deployment data must be exchangeable, meaning their joint law is invariant to reordering. Under exchangeability, the rank of a new nonconformity score among the calibration scores is uniform, and the coverage guarantee follows from that single fact.

Exchangeability is precisely the assumption that a macroeconomic regime shift violates. A lending book originated and a conformal predictor calibrated in a calm period, and then deployed into a recession, faces test cases whose default behaviour is governed by a different conditional law. A systemic shock adds risk to every borrower profile at once, in a way no pre-crisis calibration set can anticipate. The consequence is not a subtle loss of statistical efficiency. It is a direct forfeiture of the coverage guarantee, and it occurs at the worst possible time, when the portfolio is losing money and the uncertainty statement is most consequential. Regulators have started to demand exactly the uncertainty quantification that conformal prediction offers and that regime shift undermines: the United States Federal Reserve model-risk guidance SR 11-7 [3] requires that model limitations and uncertainty be assessed and communicated, and the European Central Bank Guide to Internal Models [4] together with the European Banking Authority follow-up on machine learning for internal ratings-based models [5] press for explainable, validated uncertainty in regulatory PD models.

This paper makes coverage the governing reliability metric for PD prediction and studies what happens to it across regime boundaries. The honest and publishable core is a negative-then-repair result. Standard split conformal will lose coverage across a regime boundary; adaptive and reweighted variants will partially or fully restore it, at a measurable efficiency cost expressed in prediction-set size and, through a capital-impact translation, in required buffer. The primary object throughout is the regime-conditional coverage gap: the difference between the nominal coverage 1 minus alpha and the coverage realised within a named post-boundary regime. We name this statistic up front, before any modelling, and design the study to attack it against its two most obvious confounds (delayed-default label timing and origination-mix shift) rather than to confirm it.

The contribution is fourfold. First, we reframe PD reliability around coverage and define the regime-conditional coverage gap as its decision-relevant summary. Second, we will assemble a family of conformal predictors (split, Mondrian, covariate-shift-weighted, and adaptive) into a single evaluation on defined macroeconomic regime boundaries in United States agency mortgage data, an application setting where, to our knowledge, coverage across macro regimes has not previously been measured. Third, we extend the construction to lifetime PD through a conformalised discrete-time survival band, aligning distribution-free coverage with the multi-period horizon that IFRS 9 [6] impairment accounting requires. Fourth, we treat group-conditional coverage as an equal-reliability fairness object, distinct from parity of point predictions, and set out how it will be measured on group-linked data.

We are explicit about what this paper does and does not report. The empirical headline (coverage behaviour across the 2008, COVID-19, and 2022 to 2024 regimes in the Freddie Mac and Fannie Mae Single-Family Loan Performance data) requires data behind a user-registration wall that we have not cleared. Every regime-shift, lifetime-PD, and fairness claim in this manuscript is therefore stated as a pre-registered hypothesis with a fixed analysis plan (Section 5), not as a result. What we do report (Section 6) is a validation of the estimator machinery on a synthetic panel with known ground truth and on the public UCI Taiwan cross-section, whose only purpose is to demonstrate that the estimators are implemented correctly and behave as the theory predicts. Those numbers are method validation with known ground truth, and we label them as such wherever they appear. Section 2 places the work against the nearest existing literature, in particular a recent and closely related study of conformal coverage under temporal shift in non-credit data. Section 3 fixes notation. Section 4 specifies the methods. Section 5 is the pre-registered analysis plan. Section 6 is the machinery validation. Sections 7 and 8 discuss limitations, regulatory relevance, and conclusions.

## 2 Related work

The work sits at the intersection of three literatures that rarely meet: distribution-free predictive inference, credit-risk modelling, and the econometrics of structural breaks. We locate the contribution against the nearest neighbour in each, and we do so by data source and task rather than by title, because the freshness risk here is a methodologically similar paper on a different domain.

### 2.1 Conformal prediction and its behaviour under distribution shift

Conformal prediction originates with Vovk, Gammerman and Shafer [1]; the split (inductive) form and modern practice are surveyed by Angelopoulos and Bates [2]. For classification, the two nonconformity scores we use are the least-ambiguous-set (LAC) score of Sadinle, Lei and Wasserman [7], which produces small sets and exact marginal coverage but can under-cover in hard regions, and the adaptive prediction sets (APS) score of Romano, Sesia and Candes [8], which trades larger sets for better conditional coverage. The exchangeability requirement, and the difficulty of guaranteeing conditional rather than merely marginal coverage, are foundational limits: exact distribution-free conditional coverage is unattainable in general [9,10], which is why group-conditional (Mondrian) constructions and adaptive schemes are needed in practice.

Two method papers supply the repair machinery. Tibshirani, Foygel Barber, Candes and Ramdas [11] give weighted conformal prediction for covariate shift: when the covariate law changes between calibration and test but the conditional label law is stable, likelihood-ratio reweighting of the calibration scores restores coverage. Gibbs and Candes [12] give adaptive conformal inference (ACI), an online scheme that updates the miscoverage level after each observed outcome so that long-run coverage tracks the target under arbitrary, unmodelled drift. These are the two instruments we deploy against regime shift, and their contrasting reach is central to our argument: weighted conformal prediction can correct a shift in the covariate distribution but not a change in the conditional default law, whereas adaptive conformal inference can track the latter online at the cost of wider sets.

### 2.2 The nearest neighbour: conformal coverage under temporal shift

The single closest existing work is Lee [13], which studies the collapse of conformal coverage under temporal distribution shift, using the COVID-19 shock as a natural experiment across eight supply-chain forecasting tasks. Lee reports that the severity of coverage loss is predicted by the concentration of feature attributions (SHAP), and that quarterly retraining partially restores coverage for the attribution-concentrated, vulnerable tasks while leaving robust tasks unaffected. Lee establishes the methodological template that this paper shares: conformal coverage is lost under temporal shift, and a corrective step recovers part of it. The differentiation must therefore be stated precisely, because a reviewer will otherwise read the present work as an application of that template.

The delta is a matter of domain, regime structure, estimator comparison, and lifetime object, not of method novelty in the abstract. First, domain: Lee works on non-credit (supply-chain) data, whereas this paper studies United States agency single-family mortgage PD, where the coverage question is tied to impairment accounting and regulatory capital and where the cost of a coverage failure is a concrete buffer shortfall. Second, regime structure: Lee studies a single shift event, the COVID-19 shock, whereas we define an explicit multi-regime macroeconomic taxonomy (the 2008 financial crisis, the COVID-19 shock, and the 2022 to 2024 rate shock) and evaluate coverage conditional on each named regime, so the coverage gap is attributed to identifiable macro events across more than one crisis rather than to a single episode. Third, estimator comparison: Lee's corrective step is periodic retraining, whereas we set out to provide, to our knowledge, the first side-by-side coverage evaluation of split, Mondrian, weighted, and adaptive conformal prediction across defined macro-regime boundaries in this data. Fourth, lifetime object: we extend the comparison from one-period PD to a conformalised discrete-time survival band for lifetime PD, which Lee does not address. We claim neither the discovery that coverage fails under shift nor the invention of the repair; both are due to the works cited above. We claim the coverage question, the estimator comparison, and the survival extension for this regulated application and this data.

### 2.3 Conformal and machine-learning methods in credit risk

Within credit risk specifically, conformal prediction is nearly absent, and the intersection is the gap this paper occupies. The closest credit-specific conformal work couples a Cox proportional-hazards survival model with conformal intervals for default probability [14]; it targets survival-time uncertainty for individual borrowers, not coverage across macro regimes, and it does not pose the regime-conditional coverage question. Our survival arm differs in construction (a discrete-time pooled-logistic hazard rather than a continuous-time Cox model, chosen so the conformal band attaches to a realised multi-period default indicator) and in purpose (coverage across a regime boundary rather than individual survival-time intervals). We treat [14] as the nearest credit-specific antecedent; it reports a Brier score of 0.158 in a low-tier conference proceedings, and the absence of any higher-tier credit-specific conformal antecedent is itself part of the gap this paper occupies.

More broadly, machine-learning credit models have been evaluated under temporal and distributional shift. TableShift [15] assembles tabular distribution-shift benchmarks and includes a single credit task (FICO HELOC repayment) under a non-temporal covariate-domain split, which is neither agency mortgage data nor a multi-crisis temporal structure. Conformal calibration has been applied to market-risk value-at-risk under regime shift [16], a finance setting but a market-loss rather than a credit-default target. None of these measures conformal coverage of PD across macroeconomic regime boundaries, which is the object here.

### 2.4 Discrete-time survival and lifetime PD

The lifetime-PD arm builds on the discrete-time survival tradition of Allison [17] and Singer and Willett [18], in which survival data are expanded into person-period rows and a pooled logistic model estimates a discrete hazard with a piecewise-constant baseline. We place a conformal band around the cumulative default probability implied by that hazard. The novelty is not the hazard model, which is standard, but the distribution-free coverage guarantee on the realised multi-period default indicator and its behaviour across a regime boundary, which connects the accounting horizon of IFRS 9 [6] to the coverage framework of the rest of the paper.

## 3 Problem setup and notation

Consider loans indexed by i, each with a covariate vector x_i in R^d (origination and performance features) and a binary default label y_i in {0, 1}, where 1 denotes default. A base probabilistic classifier, trained on a proper-training set, produces an estimated class-probability vector p-hat(x) = (p-hat(0 | x), p-hat(1 | x)); for binary PD the quantity of interest is p-hat(1 | x), the estimated PD. Conformal prediction treats this base model as a black box and wraps it, so the coverage guarantee derives from calibration rather than from the base model being correct or well calibrated.

Time enters through a regime label. Each loan carries a regime r_i drawn from an ordered set of macroeconomic regimes, and a monotone date index. We partition the regimes into a source era (regimes strictly before a chosen boundary) and a target era (regimes at or after it). The data are split into three disjoint parts: a proper-training set and a calibration set, both drawn only from the source era, and a test set drawn from the target era. The split respects time. No target-era loan ever enters training or calibration. Within the source era, the proper-training and calibration partition is a uniform random split, which is legitimate because source-era loans are mutually exchangeable; this is not a cross-regime shuffle. We never shuffle across the boundary, because any accidental exchangeability there would silently manufacture the coverage the paper exists to test.

A nonconformity score s(x, y) measures how unusual a labelled case is under the base model; larger scores are more surprising. For a target level alpha in (0, 1), split conformal calibrates the finite-sample conformal quantile

$$\hat q = s_{(k)}, \qquad k = \lceil (n_{\text{cal}} + 1)(1 - \alpha) \rceil,$$

the k-th smallest of the n_cal calibration scores. If k exceeds n_cal the quantile is taken as plus infinity, so the prediction set contains every class and coverage is trivially maintained. The prediction set for a new case x is

$$C(x) = \{\, y : s(x, y) \le \hat q \,\}.$$

Under exchangeability of the calibration scores and the test score, this set satisfies the marginal coverage guarantee

$$\mathbb{P}\big(Y_{n+1} \in C(X_{n+1})\big) \ge 1 - \alpha,$$

with the probability taken over the joint draw of calibration and test data. The guarantee is finite-sample and distribution-free. It is also only marginal: it averages over the covariate space and over regimes, and it can hold marginally while failing badly within a subpopulation or a post-boundary regime. That gap between marginal and conditional coverage is the entire subject of the paper.

We report four quantities. Marginal coverage is the fraction of test cases whose true label lies in the prediction set. Regime-conditional coverage is the same fraction computed within a single regime; the regime-conditional coverage gap is the nominal level 1 minus alpha minus this quantity, and it is the statistic that carries the argument. Average set size is the mean cardinality of the prediction sets and measures efficiency: at equal coverage, smaller sets are more informative, so set size is the price paid for any coverage repair. Expected calibration error (ECE) summarises the point calibration of the base score and is reported as secondary context, since a conformal set can achieve coverage even when the underlying scores are poorly calibrated.

## 4 Methods

### 4.1 Nonconformity scores

For binary PD we use two scores. The LAC score [7] is s(x, y) = 1 minus p-hat(y | x); a class is included in the prediction set when its estimated probability is at least 1 minus q-hat. LAC yields the smallest sets consistent with marginal coverage. The APS score [8] accumulates sorted class probabilities down to and including the true class, with a uniform randomisation term that makes coverage exact rather than conservative; the induced set is a nested prefix of the classes ranked by probability. APS produces larger but more adaptive sets, with better conditional coverage in heterogeneous regions. Both scores are computed from the same base class-probability matrix, so switching between them changes only the geometry of the sets, not the base model.

### 4.2 Split conformal (baseline)

Split conformal calibrates a single q-hat from all source-era calibration scores and applies it to every test case. It carries the marginal coverage guarantee of Section 3 under exchangeability. It is the baseline whose coverage we expect to fail across a regime boundary, and every repair is measured against it at equal alpha.

### 4.3 Mondrian (group-conditional) conformal

Mondrian conformal prediction [9] calibrates a separate quantile q-hat_g for each group g, using only the calibration scores in that group, and applies the group-specific quantile to test cases in the same group. Groups with no calibration data fall back to the pooled quantile. When the grouping is a borrower attribute, Mondrian delivers coverage within each group, which is the equal-reliability fairness object of Section 4.7. When the grouping is the regime itself and some in-regime calibration data are available, Mondrian becomes a partial regime repair: it gives the target regime its own quantile rather than inheriting the source-era one.

### 4.4 Weighted conformal for covariate shift

When the covariate law shifts between source and target but the conditional label law P(y | x) is stable, weighted conformal prediction [11] restores coverage. A domain classifier g(x) estimating P(target | x) is fit on the pooled source and target covariates, and each calibration score is weighted by the likelihood ratio w(x) proportional to g(x) divided by 1 minus g(x). Each test case then receives its own weighted quantile, in which the calibration scores are reweighted toward the target covariate distribution and the test point contributes a point mass at plus infinity. Weighted conformal prediction repairs the covariate-shift component of a regime change. It cannot repair a change in the conditional default law itself, because reweighting the covariates leaves the conditional untouched; this limitation is deliberate and is what separates it from adaptive conformal inference in our results.

### 4.5 Adaptive conformal inference

Adaptive conformal inference (ACI) [12] targets long-run coverage under arbitrary, unmodelled drift. The test stream is processed in time order. The miscoverage level is updated after each observed outcome by

$$\alpha_{t+1} = \alpha_t + \gamma\,(\alpha - \text{err}_t), \qquad \text{err}_t = \mathbb{1}\{\, y_t \notin C_t \,\},$$

where C_t is the prediction set built from the fixed source-era calibration pool at the clipped level alpha_t, gamma is a step size, and err_t is the indicator that the realised label was not covered. When the target era is harder than calibration, coverage errors accumulate, alpha_t falls, the effective quantile rises, and the sets widen until realised coverage returns to the target. ACI recovers coverage that split conformal forfeits off-distribution, at the cost of larger sets and with the requirement that the test stream arrive in time order. It repairs both covariate and conditional shift, because it responds to realised miscoverage regardless of its cause.

### 4.6 Conformalised discrete-time survival for lifetime PD

IFRS 9 [6] impairment requires a lifetime PD, the cumulative probability of default over a multi-period horizon, not a one-period figure. We extend the coverage framework to this horizon with a conformalised discrete-time survival band.

Following the discrete-time survival tradition [17,18], each loan is expanded into person-period rows, one for each period the loan is at risk (alive at the start of the period). A pooled logistic model with a piecewise-constant baseline (one intercept per period plus a shared covariate effect) estimates the discrete hazard

$$h_t(x) = \mathbb{P}(\text{default in period } t \mid \text{survived to } t,\ x).$$

The lifetime PD over a horizon H is the cumulative default probability

$$\text{LPD}(x) = 1 - \prod_{t=0}^{H-1}\big(1 - h_t(x)\big).$$

The conformal band uses the absolute lifetime residual as its nonconformity score,

$$s_i = \big|\, D_i - \text{LPD}(x_i) \,\big|,$$

where D_i is the realised indicator that loan i defaults at any period within the horizon. Calibrating q-hat on this score with the same order-statistic quantile as the one-period case, the band

$$C(x) = \big[\, \text{LPD}(x) - \hat q,\ \text{LPD}(x) + \hat q \,\big], \text{ clipped to } [0, 1],$$

satisfies the finite-sample guarantee P(D in C(x)) at least 1 minus alpha for a fresh loan, under exchangeability of the lifetime residuals. Band width, U minus L, is the lifetime analogue of set size and measures efficiency. The three repair variants carry over: a weighted band [11] corrects the covariate component of a boundary crossing, a regime-conditional (Mondrian) recalibration gives the crisis vintage its own quantile once some in-crisis data exist, and an adaptive band [12] streams vintages in time order and adjusts alpha_t to restore long-run coverage. The exchangeability break has the same character as in the one-period case, but is sharper: a crisis adds a feature-independent term to the hazard of every profile for the periods that fall in the crisis, so a band calibrated on pre-crisis vintages systematically under-predicts lifetime default for any vintage whose horizon reaches into the crisis. This is a change in the conditional law, a lifetime concept shift, which is why covariate-shift weighting only partially repairs it while the adaptive band restores it.

### 4.7 The regime taxonomy

The regime label partitions the 1999 to 2025 observation window into macroeconomic eras defined ex ante by dated, publicly recorded events, not by any property of the loan data. The taxonomy has four regimes. A pre-crisis expansion runs from 1999 to mid-2007. The global financial crisis regime runs from the third quarter of 2007 through 2009, the boundary anchored on the onset of mortgage-market stress. A long recovery and low-rate regime runs from 2010 to early 2020. The COVID-19 regime begins in the first quarter of 2020, and the 2022 to 2024 rate-shock regime is delimited by the monetary-tightening cycle. Regime boundaries are fixed before any coverage number is computed, so the coverage gap is attributed to identifiable events rather than discovered by searching over candidate break dates. Where an analysis needs a single source-target split, the source era is the set of regimes strictly before the boundary of interest and the target era is the regime at or after it; the three headline boundaries are the entry into the 2008 crisis, the entry into COVID-19, and the entry into the 2022 rate shock.

### 4.8 Evaluation metrics

The headline metric is coverage, both marginal and regime-conditional, reported against the nominal level 1 minus alpha, with the regime-conditional coverage gap as the primary summary. Efficiency is average set size for one-period PD and mean band width for lifetime PD, reported at equal coverage so that a repair's cost is visible. Point calibration of the base score is reported as ECE for context. Discrimination (AUC) is reported only as a secondary check that the base model ranks sensibly; it is not the object of the study. Every coverage figure is accompanied by a within-source-era control, in which calibration and test are both drawn from the source era, so that a coverage loss can be attributed to the boundary crossing rather than to a defect in the machinery.

## 5 Analysis plan and experimental design

This section is pre-registered. It fixes, before the confidential data are seen, exactly what will be computed, on which splits, to test which hypotheses, and how the result will be translated into a capital-impact statement. No number in this section is a result. The plan exists so that the eventual empirical analysis cannot be steered by its own outcome.

### 5.1 Data

The empirical base is the Freddie Mac and Fannie Mae Single-Family Loan Performance data, monthly loan-level origination and performance records for United States agency single-family mortgages from 1999 to 2025. The data are public but behind a user-registration wall; access is a documented blocker, not worked around. Loans are aggregated to an annual default framing for the one-period arm and expanded to person-period rows for the survival arm. The default event follows the agency definition of serious delinquency progressing to default or credit event. Where borrower-group linkage is required for the fairness arm, the Home Mortgage Disclosure Act (HMDA) records are the intended linkage source, subject to match feasibility; this linkage is itself flagged as a dependency, and if it cannot be achieved at acceptable match rates the fairness arm will be reported on the agency-available group proxies only, with the limitation stated.

### 5.2 Splits

All splits are time-ordered with no cross-boundary leakage, using the regime-ordered split of Section 3. For each of the three headline boundaries (2008, COVID-19, 2022 rate shock), the source era comprises the regimes strictly before the boundary, partitioned at random into proper-training and calibration, and the target era is the regime at or after the boundary. The within-source-era control uses a further random source-only split as its test set. No shuffled cross-validation is used anywhere a temporal or regime claim is implied. Base models are fit on proper-training only; conformal quantiles are calibrated on calibration only; coverage is measured on the target era.

### 5.3 Hypotheses

The hypotheses are fixed here and are one-sided where the theory is directional.

H1 (coverage loss). Split-conformal PD sets calibrated on the source era will exhibit a positive regime-conditional coverage gap in each target regime; that is, realised coverage will fall below the nominal 1 minus alpha in the 2008, COVID-19, and 2022 rate-shock regimes, with the largest gap in the most severe regime. The within-source-era control will show no such gap.

H2 (repair and its ordering). Adaptive conformal inference will reduce the regime-conditional coverage gap toward zero in each target regime. Weighted conformal prediction will reduce it only partially, because it corrects covariate shift but not the conditional (macro-shock) component. The expected ordering of realised coverage is split below weighted below adaptive, with adaptive nearest nominal. Mondrian recalibration will restore coverage in the target regime once in-regime calibration data are available.

H3 (efficiency cost). The coverage repair will carry a set-size cost: average set size (one-period) and band width (lifetime) will be strictly larger for adaptive than for split conformal, and this cost will be reported at equal nominal alpha and translated to capital (Section 5.5).

H4 (lifetime PD). The one-period findings H1 to H3 will reproduce for the conformalised lifetime-PD band across a horizon reaching into a crisis regime, with the coverage loss at least as severe as in the one-period case because the crisis contaminates multiple periods of the horizon.

H5 (equal reliability). Pooled split conformal will hold marginal coverage while leaving a systematic per-group coverage spread across borrower groups; Mondrian group-conditional calibration will shrink that spread toward zero at a small set-size cost. This is a within-regime property and will be reported separately from the regime-shift hypotheses.

### 5.4 Confound attacks

The abstract-carrying statistic is the regime-conditional coverage gap, and the plan attacks it against its two most obvious confounds before any construction defence.

The first confound is delayed-default label timing. A loan that defaults early in a target regime may have entered stress before the boundary, so a raw coverage gap could reflect label-timing artefacts rather than a genuine change in the conditional law. The plan addresses this by re-computing the coverage gap under alternative default-recognition lags and under an origination-cohort framing in which loans are attributed to the regime of their origination rather than the regime of their default, and by requiring the gap to survive both.

The second confound is origination-mix shift versus true covariate shift. The apparent coverage loss could be an artefact of a change in the mix of originated loans (credit-box tightening or loosening) rather than a macro shock to the conditional default law. The plan separates these by running the weighted-conformal repair, which by construction removes exactly the covariate-mix component: if weighted conformal fully closes the gap, the loss was covariate-mix shift and there is no conditional-law break; if a residual gap remains after weighting and is then closed by adaptive conformal, the residual is the genuine conditional (macro-shock) component. The decomposition of the total gap into a weighted-repairable part and an adaptive-only part is a pre-specified primary output, not a post-hoc diagnostic.

### 5.5 Capital-impact translation

The efficiency cost of a coverage repair is translated into a decision-relevant quantity. A wider prediction set or band corresponds to a more conservative upper PD, which, propagated through a standardised expected-loss and buffer calculation, implies a larger capital requirement. The plan reports, for each boundary and each repair method, the coverage restored and the associated change in an illustrative capital buffer computed from the upper edge of the prediction set under a fixed, disclosed loss-given-default and exposure profile. This makes the coverage-efficiency trade-off legible to a risk committee as a buffer figure rather than as an abstract set size. The loss-given-default and exposure assumptions are fixed in the plan and disclosed, so the capital figure is a transparent function of the coverage result and not a tunable output.

### 5.6 Reproducibility

Every reported number will be produced by the pipeline in the code directory running on the documented data, with the split seeds, alpha levels, and regime boundaries recorded. The analysis reuses the shared conformal library validated in Section 6 without modification; the only new code is the GSE data loader that emits the canonical feature, default, and regime columns, after which the existing split, conformal, and survival classes run unchanged. A reproducibility claim is itself a claim, and it will be held to every number, including any appendix bounding exercises.

## 6 Machinery validation

This section reports real computed numbers. They are validation of the estimator machinery on data with known ground truth, and they are not empirical findings about any lender or about the agency mortgage market. Their sole purpose is to demonstrate that the estimators of Section 4 are implemented correctly and that they behave as the theory predicts: coverage holds under exchangeability, breaks across a controlled macro-shock boundary, and is repaired by adaptation. Two data sources are used, both explicitly non-empirical for the paper's purposes: a controlled synthetic panel with stored ground-truth PD, and the public UCI Taiwan credit-card cross-section [19], a single 2005 snapshot with no regime structure. The synthetic panel is generated with randomness driven only by an explicit seed. All figures below are reproduced by running the validation harness in the shared code directory and the survival and fairness scripts in the paper code directory.

### 6.1 Exchangeable sanity: coverage holds when it should

On a single-period cross-section with no time or regime structure, a uniform random split makes calibration and test exchangeable, and split conformal should land at nominal coverage. Table 1 reports the check on UCI Taiwan (n = 30000, default rate 0.221) and UCI German (n = 1000, default rate 0.300), averaged over eight random-split seeds. Coverage lands at the nominal level for both LAC and APS scores and both alpha levels: on Taiwan, LAC gives 0.898 at the 0.90 target and 0.797 at the 0.80 target, and APS gives 0.897 and 0.802. This confirms the core guarantee is implemented correctly. It is a sanity check on a static cross-section, not evidence about regime shift, which these data cannot carry.

Table 1: Exchangeable-sanity validation. Split-conformal marginal coverage under a uniform random split on two public credit cross-sections, averaged over eight seeds; standard deviations across seeds in parentheses. Coverage lands at the nominal 1 minus alpha, confirming correct implementation of the core guarantee. Set size is mean prediction-set cardinality; AUC and ECE describe the base HistGradientBoosting model. These are static single-period datasets with no regime structure; the numbers validate machinery only.

| Dataset | Score | alpha | Nominal | Coverage | Set size | AUC | ECE |
|---|---|---|---|---|---|---|---|
| Taiwan | LAC | 0.10 | 0.90 | 0.898 (0.003) | 1.217 | 0.774 | 0.011 |
| Taiwan | LAC | 0.20 | 0.80 | 0.797 (0.005) | 0.958 | 0.774 | 0.011 |
| Taiwan | APS | 0.10 | 0.90 | 0.897 (0.006) | 1.310 | 0.774 | 0.011 |
| Taiwan | APS | 0.20 | 0.80 | 0.802 (0.007) | 1.044 | 0.774 | 0.011 |
| German | LAC | 0.10 | 0.90 | 0.898 (0.022) | 1.382 | 0.763 | 0.095 |
| German | LAC | 0.20 | 0.80 | 0.790 (0.026) | 1.086 | 0.763 | 0.095 |
| German | APS | 0.10 | 0.90 | 0.893 (0.017) | 1.442 | 0.763 | 0.095 |
| German | APS | 0.20 | 0.80 | 0.780 (0.020) | 1.153 | 0.763 | 0.095 |

### 6.2 Regime-shift coverage loss and repair on the synthetic panel

The synthetic panel encodes two independently tunable exchangeability breaks that mirror how real loan panels fail exchangeability at macro turning points: a covariate shift, in which the predictive-feature means drift each regime step along the risk-increasing direction while the feature-to-risk map is unchanged, and a macro-shock concept shift, in which from a crisis onset a regime-level term is added to the default logit that is not a function of any observed feature. The true PD used to draw each label is stored, so an oracle can be compared against the deployed pre-crisis model. The validation configuration uses source regimes {R0, R1} (pre-crisis) and target regimes {R2, R3} (post-crisis), covariate shift strength 0.35, macro concept bump 1.5, LAC score, nominal coverage 0.90, and eight seeds.

The result is the negative-then-repair pattern the paper predicts, reproduced with known ground truth (Table 2 and Figure 1). A within-source-era control holds nominal at 0.902, isolating the boundary crossing rather than a machinery defect as the cause of any loss. Split conformal calibrated pre-crisis loses coverage on the post-crisis era, falling to 0.811 against the 0.90 target, with the loss present in both post-crisis regimes (R2 stress 0.817, R3 crisis 0.806). Weighted conformal gives a partial repair to 0.832, consistent with its design: it corrects the covariate component of the shift but not the feature-independent macro-shock component. Adaptive conformal inference restores coverage to 0.900, at a set-size cost (average set 1.249 for split rising to 1.529 for adaptive). This is exactly the ordering H2 pre-specifies (split below weighted below adaptive) and the efficiency cost H3 pre-specifies, demonstrated here on synthetic ground truth rather than on GSE data.

Table 2: Regime-shift validation on the synthetic macro-shock panel (source {R0, R1}, target {R2, R3}; covariate shift 0.35, macro bump 1.5; LAC; nominal 0.90; eight seeds; standard deviations in parentheses). The within-source-era control holds nominal, split conformal loses coverage across the boundary, weighted conformal repairs the covariate component only, and adaptive conformal inference restores coverage at a set-size cost. Synthetic data with known ground truth; not an empirical result.

| Method | Coverage | Set size | Note |
|---|---|---|---|
| Control (split, within source era) | 0.902 (0.008) | n/a | machinery sound |
| Split conformal (baseline) | 0.811 (0.007) | 1.249 | loses coverage across boundary |
| Weighted conformal (covariate) | 0.832 (0.008) | 1.303 | partial repair, covariate part |
| Adaptive conformal inference | 0.900 (0.000) | 1.529 | full repair, set-size cost |

Figure 1: Regime-shift coverage loss and repair on the synthetic macro-shock panel (source file validation_figure.png in the shared code directory). Panels show, against the nominal 0.90 line, the within-source-era control holding coverage, split conformal losing coverage across the boundary, weighted conformal partially repairing it, and adaptive conformal inference restoring it at a larger set size, together with the Mondrian per-group coverage equalisation. Synthetic data with known ground truth; not an empirical result.

To confirm that weighted conformal works as intended in the setting for which it was designed, a separate pure-covariate-shift validation (no macro bump, with the shifting predictive feature withheld from the base model so the shift genuinely degrades it while the domain classifier still sees it) moves coverage from 0.886 under split conformal to 0.896 under weighting, at the 0.90 target. Weighted conformal is not weak; it is correctly limited to covariate shift, which is why it only partially repairs a macro-shock break and adaptive conformal is needed for the conditional component.

### 6.3 Lifetime-PD survival band on the synthetic survival panel

The survival arm is validated on a longitudinal synthetic panel that reuses the same feature-to-risk law and the same macro-shock mechanism as the cross-sectional panel but expands each loan into person-period rows so that a realised multi-period default indicator exists. A realised lifetime outcome requires a loan tracked over periods, which neither the cross-sectional synthetic panel nor the static UCI data provide, so this arm is validated on synthetic data only. The panel has horizon H = 6, 8000 source and 8000 target loans, and 77127 person-period rows. The macro shock raises the realised lifetime default rate from 0.248 in the source book to 0.579 in the crisis-crossing target book, and the crisis raises the per-period hazard in the affected periods (for example, period 3 hazard 0.040 in the calm book versus 0.206 in the crisis-crossing book), matching the escalation of the reference cross-sectional panel.

The conformalised lifetime band reproduces the one-period pattern (Table 3). Within the source era, the band holds nominal: coverage 0.902 at the 0.90 target (mean width 0.743) and 0.804 at the 0.80 target. Across the boundary, the deployed pre-crisis model under-predicts realised lifetime default by 0.198 on average, the split band loses coverage to 0.797, the weighted band partially repairs to 0.815, the adaptive band restores coverage to 0.900 (with alpha_t adapting from 0.10 to 0.033) at a width cost, and regime-conditional recalibration restores coverage to 0.902 once in-crisis calibration data are available. The lifetime coverage loss is at least as severe as the one-period loss, consistent with H4, because the crisis contaminates several periods of the horizon.

Table 3: Lifetime-PD survival-band validation on the synthetic survival panel (horizon H = 6; nominal 0.90; eight seeds; standard deviations in parentheses). The across-boundary rows use a model and band calibrated on the pre-crisis book and evaluated on the crisis-crossing vintage. Band width is the lifetime analogue of set size. Synthetic data with known ground truth; not an empirical result.

| Setting | Method | Coverage | Band width |
|---|---|---|---|
| Within source era | Split band (control) | 0.902 (0.009) | 0.743 |
| Across boundary | Split band (baseline) | 0.797 (0.011) | 0.772 |
| Across boundary | Weighted band (covariate) | 0.815 (0.009) | 0.800 |
| Across boundary | Adaptive band (online) | 0.900 (0.000) | 0.903 |
| Across boundary | Regime-conditional (Mondrian) | 0.902 (0.003) | 0.915 |

### 6.4 Equal-reliability demonstration on UCI Taiwan

The fairness arm is validated on UCI Taiwan, which is a single 2005 cross-section with no regime structure and cannot carry the Q1 fairness headline that requires group-linked GSE data. Every number here is Taiwan and none is the paper's empirical fairness finding. The base model is trained without the protected attributes as features: sex, marital status, and age (the Equal Credit Opportunity Act protected classes present in the data) are dropped from the inputs and used only for evaluation and as the Mondrian calibration grouping, never as model inputs. Over twenty random-split seeds, the base HistGradientBoosting model has test AUC 0.777.

The demonstration shows the failure that the equal-reliability lens is designed to expose and the repair that group-conditional calibration provides (Table 4 and Figure 2). Pooled split conformal holds coverage marginally (each marginal figure lands on nominal) yet leaves a systematic per-group coverage spread: at alpha = 0.20, coverage is 0.782 for men versus 0.812 for women, and the oldest age band under-covers at 0.776, even though the model never saw those attributes. Mondrian group-conditional calibration collapses the systematic spread toward zero in every alpha-by-attribute cell and pulls each group's coverage back onto nominal, at a small average set-size cost. The systematic spread (the max-minus-min of the seed-averaged per-group coverage) shrinks in all six cells, for example from 0.030 to 0.002 for sex and from 0.037 to 0.004 for age band at alpha = 0.20. This is the equal-reliability property of H5, demonstrated on machinery. On small groups the realised per-seed spread does not always shrink, because a per-group quantile estimated from few points is noisier and slightly conservative; the systematic guarantee is about expected coverage, and the finite-sample noise term shrinks on data with orders of magnitude more rows per group.

Table 4: Equal-reliability validation on UCI Taiwan (LAC; twenty random-split seeds). The primary metric is the systematic per-group coverage spread, the max-minus-min of the seed-averaged per-group coverage; lower is more equal. Pooled split conformal holds marginal coverage but leaves a systematic spread; Mondrian group-conditional calibration shrinks it in every cell at a small set-size cost. Single 2005 cross-section, no regime structure; machinery validation only, not a fairness finding about any borrowers.

| alpha | Attribute | Split spread | Mondrian spread | Shrinks | Set-size cost |
|---|---|---|---|---|---|
| 0.10 | Sex | 0.008 | 0.004 | yes | +0.000 |
| 0.10 | Marital status | 0.016 | 0.009 | yes | +0.002 |
| 0.10 | Age band | 0.013 | 0.002 | yes | +0.003 |
| 0.20 | Sex | 0.030 | 0.002 | yes | +0.002 |
| 0.20 | Marital status | 0.032 | 0.024 | yes | +0.001 |
| 0.20 | Age band | 0.037 | 0.004 | yes | +0.001 |

Figure 2: Equal-reliability demonstration on UCI Taiwan (source file fairness_group_coverage.png in the paper figures directory). Per-group coverage under pooled split conformal versus Mondrian group-conditional calibration, for sex, marital status, and age band, against the nominal line. Pooled split conformal leaves a systematic per-group spread; Mondrian pulls each group back onto nominal. Single 2005 cross-section, no regime structure; machinery validation only, not a fairness finding about any borrowers.

Using a protected attribute even only to select a calibration quantile, and not as a model feature, still raises disparate-treatment questions under the Equal Credit Opportunity Act; the coverage guarantee and its legal permissibility are distinct questions, and we flag this for the GSE build rather than resolve it here. The retained education feature can also proxy for protected status, a proxy-leakage risk this machinery demonstration does not address.

### 6.5 What the validation does and does not establish

The validation establishes that the estimators are implemented correctly (coverage lands at nominal under exchangeability, Section 6.1), that the coverage-loss-and-repair mechanism behaves as the theory predicts when a controlled macro shock is introduced (Sections 6.2 and 6.3), and that group-conditional calibration equalises coverage (Section 6.4). It establishes nothing about the agency mortgage market, about any lender, or about coverage across the actual 2008, COVID-19, or 2022 rate-shock regimes. The synthetic panel demonstrates the mechanism with a shock we control; UCI Taiwan and German are static cross-sections chosen because they permit an exchangeable sanity check, not because they carry regime structure. The empirical hypotheses of Section 5 remain untested and are the subject of the GSE analysis, which is blocked on data registration.

## 7 Discussion

### 7.1 Why exchangeability is the right thing to worry about

The framework rests on a single vulnerability, and it is worth stating plainly why that vulnerability, rather than model misspecification, is the operationally important one. A conformal predictor inherits none of the base model's assumptions; a badly specified base model produces wide sets but still valid coverage under exchangeability. What the conformal predictor cannot survive is a change in the joint law between calibration and deployment, because that is the one condition its guarantee actually uses. Credit portfolios violate that condition structurally, not occasionally. The macro environment moves, and when it moves sharply it adds correlated risk to every borrower at once, which is exactly a change in the conditional default law that no amount of covariate reweighting can see. This is why the paper's repair story is not "use a better base model" but "use an estimator whose guarantee does not require the world to hold still," and why the honest result is negative-then-repair rather than a claim that any method solves the problem for free. Adaptive conformal inference restores coverage, but it does so reactively and at the cost of wider sets, and that cost is real capital.

### 7.2 The efficiency cost is the honest limitation

Coverage repair is not free, and the paper is careful not to present it as such. Adaptive conformal inference widens sets and bands, and in a lending context a wider upper PD is a more conservative capital position. The capital-impact translation of Section 5.5 is included precisely so that this cost is stated as a buffer figure rather than hidden in a set-size statistic. A risk committee choosing between split and adaptive conformal is choosing between a method that looks efficient until the regime turns and then silently under-covers, and a method that pays a standing width premium to keep its guarantee through the turn. The framework does not claim the second choice is always correct; it claims the choice should be made with the coverage-versus-buffer trade-off visible, which today it is not, because coverage is not measured at all.

### 7.3 Regulatory relevance

The framework speaks directly to supervisory expectations. SR 11-7 [3] requires that model uncertainty and limitations be identified and communicated; a regime-conditional coverage gap is a direct, auditable measurement of a model's uncertainty failing under stress, and the capital-impact translation states the limitation in the units supervisors care about. The ECB Guide to Internal Models [4] and the EBA machine-learning follow-up [5] press for validated, explainable uncertainty in internal ratings-based models without prescribing a test battery; regime-conditional coverage is a candidate validation statistic that is distribution-free, requires no parametric model of the macro shock, and is computed from the model's own outputs. The lifetime-PD survival band connects to IFRS 9 [6] impairment, where the lifetime horizon is mandated and a coverage statement on lifetime default is currently absent from practice. None of this requires the bank to adopt conformal prediction as its production PD model; the coverage diagnostic can wrap any existing scorecard, which lowers the adoption cost of the whole proposal.

### 7.4 Limitations

Three limitations bound the contribution. First and foremost, the empirical claim is untested. The manuscript reports no GSE result; it reports an analysis plan and a machinery validation, and a reader must not mistake the synthetic and Taiwan numbers of Section 6 for findings about the mortgage market. Second, adaptive conformal inference guarantees long-run coverage, not coverage at every instant; during the transient immediately after a regime break, before alpha_t has adapted, coverage can still dip, and the plan will report the transient explicitly rather than only the long-run figure. Third, the fairness arm depends on group linkage that may not be achievable at acceptable match rates, and using a protected attribute to select a calibration quantile raises a disparate-treatment question that is legal, not statistical, and that this paper flags rather than settles. A fourth, methodological caution concerns the survival arm: the discrete-time hazard is a pooled-logistic approximation with a piecewise-constant baseline, and the coverage guarantee is only as exchangeable as the person-period residuals, which the same macro shock contaminates.

## 8 Conclusion

Credit-risk practice measures whether a PD model ranks borrowers and whether its point estimates are calibrated, but not whether its stated uncertainty holds when the economy turns. This paper proposes coverage as the governing reliability metric, names the regime-conditional coverage gap as the statistic that carries the decision, and assembles a family of conformal predictors (split, Mondrian, weighted, and adaptive) with a conformalised discrete-time survival extension for lifetime PD, all wrapped around any base scorecard and evaluated across an ex ante macroeconomic regime taxonomy. The empirical test of the central claim, that split conformal loses coverage across the 2008, COVID-19, and 2022 rate-shock boundaries in United States agency mortgage data and that adaptive conformal inference restores it at a quantifiable capital cost, is pre-registered here and awaits registration-gated data; it is stated as a hypothesis, not a finding. What is established is that the estimators are correctly implemented and behave as the theory predicts: on data with known ground truth, coverage holds under exchangeability, breaks across a controlled macro shock, and is repaired by adaptation, at a measured efficiency cost. The decision-analytic point stands independently of the pending empirical result. A coverage guarantee that silently lapses under stress is worse than no guarantee, because it is trusted when it should not be, and the tools to detect and repair that lapse exist, are distribution-free, and can be attached to models banks already run.

## References

[1] Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World. New York: Springer.

[2] Angelopoulos, A. N. and Bates, S. (2023) Conformal prediction: a gentle introduction. Foundations and Trends in Machine Learning, 16(4), pp. 494 to 591.

[3] Board of Governors of the Federal Reserve System and Office of the Comptroller of the Currency (2011) Supervisory Guidance on Model Risk Management. SR Letter 11-7 / OCC Bulletin 2011-12.

[4] European Central Bank (2025) Guide to Internal Models. Frankfurt: European Central Bank, July 2025 revision.

[5] European Banking Authority (2023) Follow-up Report on Machine Learning for Internal Ratings-Based Models. EBA/REP/2023/28, 4 August 2023.

[6] International Accounting Standards Board (2014) IFRS 9 Financial Instruments. London: IFRS Foundation.

[7] Sadinle, M., Lei, J. and Wasserman, L. (2019) Least ambiguous set-valued classifiers with bounded error levels. Journal of the American Statistical Association, 114(525), pp. 223 to 234.

[8] Romano, Y., Sesia, M. and Candes, E. J. (2020) Classification with valid and adaptive coverage. Advances in Neural Information Processing Systems, 33, pp. 3581 to 3591.

[9] Vovk, V. (2012) Conditional validity of inductive conformal predictors. Proceedings of the Asian Conference on Machine Learning, PMLR 25, pp. 475 to 490.

[10] Barber, R. F., Candes, E. J., Ramdas, A. and Tibshirani, R. J. (2021) The limits of distribution-free conditional predictive inference. Information and Inference, 10(2), pp. 455 to 482.

[11] Tibshirani, R. J., Foygel Barber, R., Candes, E. J. and Ramdas, A. (2019) Conformal prediction under covariate shift. Advances in Neural Information Processing Systems, 32, pp. 2526 to 2536.

[12] Gibbs, I. and Candes, E. J. (2021) Adaptive conformal inference under distribution shift. Advances in Neural Information Processing Systems, 34, pp. 1660 to 1672.

[13] Lee, C. (2026) Conformal prediction under distribution shift: a COVID-19 natural experiment. arXiv:2601.00908, 1 January 2026.

[14] Wang, Y. (2025) Model construction of consumer credit ratings based on nonparametric statistical testing and machine learning fusion. Proceedings of the 2025 International Conference on Artificial Intelligence, Modern Engineering and Environmental Sustainability, 9, pp. 49 to 55.

[15] Gardner, J., Popovic, Z. and Schmidt, L. (2023) Benchmarking distribution shift in tabular data with TableShift. Advances in Neural Information Processing Systems, 36. arXiv:2312.07577.

[16] Schmitt, M. (2026) Taming tail risk: regime-weighted conformal calibration for nonstationary value-at-risk. arXiv:2602.03903, 3 February 2026.

[17] Allison, P. D. (1982) Discrete-time methods for the analysis of event histories. Sociological Methodology, 13, pp. 61 to 98.

[18] Singer, J. D. and Willett, J. B. (1993) It's about time: using discrete-time survival analysis to study duration and the timing of events. Journal of Educational Statistics, 18(2), pp. 155 to 195.

[19] Yeh, I.-C. and Lien, C.-H. (2009) The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. Expert Systems with Applications, 36(2), pp. 2473 to 2480.

## Appendix

### Appendix A: The finite-sample conformal quantile

For calibration scores s_1 to s_n and target level alpha, the conformal quantile is the k-th smallest score with k equal to the ceiling of (n plus 1) times (1 minus alpha). When k exceeds n, not enough calibration data exist for the requested level and the quantile is taken as plus infinity, so the prediction set contains every class and coverage is trivially at least 1 minus alpha; when k is less than 1 (alpha at least 1) the quantile is minus infinity and the set is empty. The plus-one in the numerator is the finite-sample correction that makes marginal coverage at least 1 minus alpha exactly, rather than asymptotically, under exchangeability. This is the identical quantile used for the one-period sets and the lifetime-PD band, so the two arms of the paper share a single calibration rule.

### Appendix B: Weighted conformal quantile

For weighted conformal prediction under covariate shift, the calibration scores carry non-negative likelihood-ratio weights w_i and the test point carries its own weight w_test. The weighted quantile is the smallest score s such that the normalised weight of calibration scores at most s, together with the test point's own normalised mass, reaches 1 minus alpha. If including all calibration points does not reach 1 minus alpha, the residual mass sits on the test point's own atom at plus infinity and the quantile is plus infinity, giving the full set. The likelihood-ratio weights are estimated by a domain classifier g(x) that separates source from target covariates, with w(x) proportional to g(x) divided by 1 minus g(x); the proportionality constant cancels in the normalisation, so only the relative weights matter.

### Appendix C: Adaptive conformal inference update

Adaptive conformal inference processes the test stream in time order and updates the miscoverage level after each observed outcome by alpha_{t+1} equal to alpha_t plus gamma times (alpha minus err_t), where err_t is 1 if the realised label was not covered and 0 otherwise, and gamma is the step size (0.05 in the validation). The set at step t is built from the fixed source-era calibration pool at the clipped level alpha_t. The step-size gamma controls the trade-off between adaptation speed and coverage stability; a larger gamma adapts faster to a regime break but produces noisier realised coverage. Because the update needs the realised label, adaptive conformal inference is intrinsically online and requires the test stream to arrive in time order; shuffling the stream destroys the guarantee.

### Appendix D: Synthetic-panel generative law

The synthetic cross-sectional panel draws d features per loan, with a fixed feature-to-risk law in which three features are predictive (coefficients 1.6, minus 1.1, and 0.6) and the rest are noise, and an intercept set so the base regime sits near a chosen base default rate. Covariate shift is imposed by drifting the feature means each regime step along the risk-increasing direction (feature 0 up, feature 1 down). The macro-shock concept shift is a feature-independent term added to the default logit from a crisis onset, ramping in over subsequent regimes. The true PD, including the crisis term, is stored per loan, so a deployed pre-crisis model can be compared against the oracle. The survival panel is the discrete-time analogue: it reuses the identical feature-to-risk law, the identical macro-shock mechanism, and the identical covariate-drift direction, but expands each loan into person-period rows so a realised multi-period default indicator exists. All randomness is driven only by an explicit seed through a numpy generator, so a given seed reproduces an identical panel.

### Appendix E: Reproduction

The exchangeable-sanity and regime-shift validation of Sections 6.1 and 6.2, together with the pure-covariate-shift and Mondrian checks, are produced by the validation harness in the shared code directory. The lifetime-PD survival validation of Section 6.3 is produced by the survival script in the paper code directory. The equal-reliability validation of Section 6.4 is produced by the fairness script in the paper code directory. Each script prints the numbers reported here and writes the corresponding figure; the coverage figures are reproduced by re-running the scripts, and the seeds, alpha levels, and configuration constants are recorded in the scripts themselves.
