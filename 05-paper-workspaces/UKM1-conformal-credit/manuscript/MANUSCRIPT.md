# Marginal Coverage Is Not Reliability: Class-Conditional Conformal Default Prediction Across Macroeconomic Regimes

Target journal: European Journal of Operational Research
Manuscript type: Innovative Applications of O.R. / Decision Analytics
Status: G2-real draft. Empirical results computed on the Freddie Mac Single-Family Loan-Level Dataset (1999 to 2025). Every numeric claim traces to results/gse_coverage.json, results/multiregime_coverage.json, results/repair_fairness.json, or results/survival_gse.json.

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

Credit-risk models are judged on discrimination (AUC, the Gini coefficient) and on point calibration, but almost never on coverage: the frequency with which a stated prediction set actually contains the realised outcome. Conformal prediction supplies distribution-free, finite-sample coverage, and it is natural to reach for it under stress. We show, on the full Freddie Mac Single-Family Loan-Level Dataset (48.6 million loans, 1999 to 2025), that the obvious conformal target is the wrong one. Standard split-conformal probability-of-default (PD) sets calibrated on a calm pre-crisis era hold their marginal coverage guarantee almost everywhere, and often over-cover after a shock (marginal coverage 0.90 to 0.99 across the 2008, post-crisis, COVID-19 and 2022 rate-shock regimes at a 0.90 target), yet that marginal number is a statistical illusion produced by a 1 to 7 per cent base rate: the sets attain coverage by predicting the easy non-default majority, and their coverage of the actual default class is essentially zero. The decision-relevant object is default-class coverage, the frequency with which a realised default falls inside its set, and it is exactly this quantity that a regime shift destroys. Using a per-class (label-conditional) conformal threshold, default-class coverage holds at nominal within the calibration era (0.918 at a 0.90 target) and then collapses across every regime boundary, in either macro direction, by 14 to 45 percentage points at a 36-month horizon (0.762 into the 2008 crisis, 0.550 into the post-crisis calm, 0.452 into COVID-19, 0.646 into the rate shock), while the marginal figure stays high throughout and hides the failure. The break is a change in the conditional default law, not merely a covariate-mix shift: in the 60-month single-boundary crisis analysis, covariate-shift-weighted conformal does not repair it (0.852 against 0.90), whereas re-estimating the per-class threshold on roughly two thousand in-regime labels restores default-class coverage to nominal (0.901). The same group-conditional machinery equalises default-class coverage across borrower credit-score bands, shrinking a pooled spread of 0.617 to 0.064. A conformalised discrete-time survival band for lifetime PD under IFRS 9 inherits the identical imbalance pathology, which we report as a limitation rather than a solved problem. The practical message for model risk is that a marginal coverage statement, the natural thing a bank would compute, is not merely insufficient under regime shift on imbalanced credit data: it is actively misleading, and reliability must be measured class-conditionally.

## Highlights

- On real United States agency mortgage data, split-conformal PD sets keep marginal coverage across the 2008, COVID-19 and 2022 rate-shock regimes, yet their coverage of the default class is essentially zero, because a 1 to 7 per cent base rate lets the sets attain marginal coverage by predicting non-default.
- The decision-relevant statistic is default-class (label-conditional) coverage; under a per-class threshold it holds at nominal in the calibration era and then collapses by 14 to 45 percentage points across every regime boundary, in both macro directions, while the marginal figure stays high and conceals the collapse.
- The collapse is a change in the conditional default law, not a covariate-mix shift: covariate-shift-weighted conformal does not repair it, but re-estimating the per-class threshold on about two thousand in-regime labels restores default-class coverage to nominal.
- Group-conditional (Mondrian) calibration equalises default-class coverage across borrower credit-score bands, shrinking a pooled spread of 0.617 to 0.064, an equal-reliability property distinct from parity of point predictions.
- A conformalised discrete-time survival band for lifetime PD under IFRS 9 inherits the same imbalance pathology; it is reported as an honest limitation, with outcome-conditional coverage identified as the correct target for the rare default event.

## 1 Introduction

A probability-of-default (PD) model that reports a single number, say a 3 per cent chance of default over the next year, tells a credit officer nothing about how much to trust that number. The operational-research and credit-scoring literatures have overwhelmingly evaluated PD models on their ability to rank borrowers, through the area under the ROC curve (AUC) or the Gini coefficient, and, less often, on point calibration through reliability diagrams or the Brier score. Neither answers the question a risk committee asks under stress: if the model states a prediction set, how often does the realised outcome fall inside it, and does that frequency hold when the economy turns.

Conformal prediction [1,2] appears to answer exactly that question. Given any base classifier that emits a score, split-conformal prediction calibrates a threshold on a held-out set and returns, for each new case, a prediction set guaranteed to contain the true label with probability at least 1 minus a user-chosen level alpha. The guarantee is distribution-free and finite-sample. It has one requirement: the calibration data and the deployment data must be exchangeable. Under exchangeability the rank of a new nonconformity score among the calibration scores is uniform, and the coverage guarantee follows from that single fact. Exchangeability is precisely what a macroeconomic regime shift violates, and a lending book is where regime shifts bite: the 2008 financial crisis, the COVID-19 shock, and the 2022 to 2024 rate shock each move the conditional default law for a whole portfolio at once.

The natural response is to compute conformal coverage on the portfolio and check that it holds through the shift. This paper reports what happens when that is done on real data, and the finding is not the one the framing anticipates. On the full Freddie Mac Single-Family Loan-Level Dataset, split-conformal PD sets keep their marginal coverage across every regime boundary, and after a shock they routinely over-cover, reaching 0.98 or 0.99 against a 0.90 target. A model-risk function computing the obvious statistic would conclude the guarantee is intact. It is not. The marginal number is an artefact of class imbalance: with a base default rate between 1 and 7 per cent, a set that simply predicts non-default is right about 93 to 99 per cent of the time, so marginal coverage is satisfied by the majority class before the default class is considered at all. The coverage of the actual default class, the frequency with which a realised default falls inside its own prediction set, is essentially zero under the standard construction. Marginal conformal coverage is the wrong target for imbalanced PD.

The decision-relevant object is default-class coverage: coverage computed within the true-default class, obtained by a per-class (label-conditional) conformal threshold. Measured this way, coverage is informative in the calibration era, holding at nominal with non-trivial set sizes, and it is exactly this quantity that a regime shift destroys. Default-class coverage collapses across every regime boundary we test, in both macro directions, while the marginal figure stays high and hides the failure. This reframes the reliability question for stressed credit models. The threat is not that a coverage guarantee visibly lapses; it is that the coverage number a bank would naturally report stays reassuringly high while the reliability that matters, coverage of the event the model exists to catch, has already gone.

The contribution is fourfold. First, we show, on real agency mortgage data, that marginal conformal coverage is satisfied by the non-default majority and conceals a near-total loss of default-class coverage, and we make default-class (label-conditional) coverage the governing reliability statistic. Second, we measure the collapse of default-class coverage across four real macroeconomic boundaries (the 2008 crisis, the post-crisis calm, COVID-19, and the 2022 rate shock), in both directions of macro movement, in a setting where, to our knowledge, class-conditional conformal coverage across macro regimes has not previously been measured. Third, we identify the mechanism and its repair: the collapse is a change in the conditional default law, so covariate-shift-weighted conformal does not fix it, whereas re-estimating the per-class threshold on a small slice of in-regime labels does. Fourth, we treat group-conditional coverage as an equal-reliability object and show that the same machinery equalises default-class coverage across borrower groups. A conformalised discrete-time survival band for lifetime PD under IFRS 9 [3] is developed and shown to inherit the same imbalance pathology; we report it as a limitation, not a further contribution.

Regulators are asking for exactly the uncertainty quantification this bears on. United States Federal Reserve model-risk guidance SR 11-7 [4] requires that model limitations and uncertainty be assessed and communicated; the European Central Bank Guide to Internal Models [5] and the European Banking Authority follow-up on machine learning for internal ratings-based models [6] press for validated, explainable uncertainty in regulatory PD models. A coverage statistic that looks intact while the model has stopped covering defaults is precisely the kind of silent model-risk failure that guidance is meant to surface. Section 2 places the work against the nearest literature, in particular a recent study of conformal coverage under temporal shift in non-credit data. Section 3 fixes notation and defines marginal, label-conditional and default-class coverage. Section 4 specifies the methods. Section 5 describes the data and the out-of-time regime design. Section 6 reports the results. Sections 7 and 8 discuss and conclude.

## 2 Related work

The work sits at the intersection of three literatures that rarely meet: distribution-free predictive inference, credit-risk modelling, and the econometrics of structural breaks. We locate the contribution against the nearest neighbour in each, by data source and task rather than by title.

### 2.1 Conformal prediction and its behaviour under distribution shift

Conformal prediction originates with Vovk, Gammerman and Shafer [1]; the split (inductive) form and modern practice are surveyed by Angelopoulos and Bates [2]. For classification, the two nonconformity scores we use are the least-ambiguous-set (LAC) score of Sadinle, Lei and Wasserman [7], which produces small sets and exact marginal coverage but can under-cover in hard regions, and the adaptive prediction sets (APS) score of Romano, Sesia and Candes [8], which trades larger sets for better conditional coverage. The distinction between marginal and conditional coverage is foundational: exact distribution-free conditional coverage is unattainable in general [9,10], which is why class-conditional (label-conditional) and group-conditional (Mondrian) constructions are used to obtain coverage within a class or group rather than only on average. Sadinle, Lei and Wasserman [7] treat class-specific error levels directly, and the Mondrian framework of Vovk [9] gives the general recipe of calibrating a separate quantile per category. Our central object, default-class coverage, is the label-conditional coverage of the minority class in this sense.

Two method papers supply the repair machinery. Tibshirani, Foygel Barber, Candes and Ramdas [11] give weighted conformal prediction for covariate shift: when the covariate law changes between calibration and test but the conditional label law is stable, likelihood-ratio reweighting of the calibration scores restores coverage. Gibbs and Candes [12] give adaptive conformal inference (ACI), an online scheme that updates the miscoverage level after each observed outcome so long-run coverage tracks the target under arbitrary drift. Their contrasting reach is central to our argument: weighted conformal prediction can correct a shift in the covariate distribution but not a change in the conditional default law, whereas ACI can track the latter online at the cost of wider sets. We use this contrast as a diagnostic that identifies the shift as conditional rather than covariate.

### 2.2 The nearest neighbour: conformal coverage under temporal shift

The single closest existing work is Lee [13], which studies the collapse of conformal coverage under temporal distribution shift, using the COVID-19 shock as a natural experiment across eight supply-chain forecasting tasks. Lee reports that the severity of coverage loss is predicted by the concentration of feature attributions (SHAP), and that quarterly retraining partially restores coverage for the vulnerable tasks. Lee establishes the template this paper shares: conformal coverage is lost under temporal shift, and a corrective step recovers part of it. The differentiation must be stated precisely, because a reviewer will otherwise read the present work as an application of that template.

The delta is fourfold and is a matter of what is measured, not of inventing the failure or the repair. First, the object measured: Lee measures marginal coverage of a regression interval; our central finding is that marginal coverage is the misleading statistic on imbalanced credit data, and that the reliability failure is visible only class-conditionally, in default-class coverage. This distinction does not arise in Lee's balanced-regression setting and is the core of the present paper. Second, domain: Lee works on non-credit (supply-chain) data, whereas this paper studies United States agency single-family mortgage PD, where a coverage failure is a concrete impairment and capital problem and the minority class is the default event. Third, regime structure: Lee studies a single shift event, the COVID-19 shock; we evaluate coverage conditional on four dated macro regimes (the 2008 crisis, the post-crisis calm, COVID-19 and the 2022 rate shock) and show the collapse occurs in both directions of macro movement, not only into a crisis. Fourth, mechanism and repair: Lee attributes vulnerability to attribution concentration and repairs by retraining; we attribute the collapse to a change in the conditional default law, demonstrated by the failure of covariate-shift weighting, and repair it with a small in-regime recalibration of the per-class threshold. We claim neither the discovery that coverage fails under shift nor the invention of the repair machinery; both are due to the works cited above. We claim the marginal-versus-default-class result, the multi-regime measurement, the mechanism identification, and the survival diagnosis for this regulated application and this data.

### 2.3 Conformal and machine-learning methods in credit risk

Within credit risk specifically, conformal prediction is nearly absent. The closest credit-specific conformal work couples a Cox proportional-hazards survival model with conformal intervals for default probability [14]; it targets survival-time uncertainty for individual borrowers, not coverage across macro regimes, and it does not pose the class-conditional coverage question. Our survival arm differs in construction (a discrete-time pooled-logistic hazard rather than a continuous-time Cox model, chosen so the conformal band attaches to a realised multi-period default indicator) and in purpose (coverage across a regime boundary rather than individual survival-time intervals). We treat [14] as the nearest credit-specific antecedent; the absence of any higher-tier credit-specific conformal antecedent that measures class-conditional coverage across macro regimes is part of the gap this paper occupies.

More broadly, machine-learning credit models have been evaluated under temporal and distributional shift. TableShift [15] assembles tabular distribution-shift benchmarks and includes a single credit task (FICO HELOC repayment) under a non-temporal covariate-domain split, which is neither agency mortgage data nor a multi-crisis temporal structure. Conformal calibration has been applied to market-risk value-at-risk under regime shift [16], a finance setting but a market-loss rather than a credit-default target. None of these measures class-conditional conformal coverage of PD across macroeconomic regime boundaries, which is the object here.

### 2.4 Discrete-time survival and lifetime PD

The lifetime-PD arm builds on the discrete-time survival tradition of Allison [17] and Singer and Willett [18], in which survival data are expanded into person-period rows and a pooled logistic model estimates a discrete hazard with a piecewise-constant baseline. We place a conformal band around the cumulative default probability implied by that hazard. The novelty attempted is the distribution-free coverage statement on the realised multi-period default indicator across a regime boundary, connecting the IFRS 9 [3] accounting horizon to the coverage framework; the finding, reported honestly, is that the rare-event imbalance defeats a naive band exactly as it does in the one-period case.

## 3 Problem setup and notation

Consider loans indexed by i, each with a covariate vector x_i in R^d (origination features) and a binary default label y_i in {0, 1}, where 1 denotes default within a fixed horizon. A base probabilistic classifier, trained on a proper-training set, produces an estimated class-probability vector p-hat(x) = (p-hat(0 | x), p-hat(1 | x)); for binary PD the quantity of interest is p-hat(1 | x), the estimated PD. Conformal prediction treats this base model as a black box and wraps it, so the coverage guarantee derives from calibration rather than from the base model being correct or well calibrated.

Time enters through a regime label. Each loan carries a macroeconomic regime r_i, assigned from its origination vintage, and a monotone date index. We partition the regimes into a source era (regimes strictly before a chosen boundary) and a target era (regimes at or after it). The data are split into three disjoint parts: a proper-training set and a calibration set, both drawn only from the source era, and a test set drawn from the target era. The split respects time. No target-era loan enters training or calibration. Within the source era the proper-training and calibration partition is a uniform random split, legitimate because source-era loans are mutually exchangeable; this is not a cross-regime shuffle. We never shuffle across the boundary, because any accidental exchangeability there would silently manufacture the coverage the paper exists to test.

A nonconformity score s(x, y) measures how unusual a labelled case is under the base model; larger scores are more surprising. For a target level alpha in (0, 1), split conformal calibrates the finite-sample conformal quantile

$$\hat q = s_{(k)}, \qquad k = \lceil (n_{\text{cal}} + 1)(1 - \alpha) \rceil,$$

the k-th smallest of the n_cal calibration scores. If k exceeds n_cal the quantile is taken as plus infinity, so the prediction set contains every class and coverage is trivially maintained. The prediction set for a new case x is

$$C(x) = \{\, y : s(x, y) \le \hat q \,\}.$$

Under exchangeability of the calibration and test scores this set satisfies the marginal coverage guarantee

$$\mathbb{P}\big(Y_{n+1} \in C(X_{n+1})\big) \ge 1 - \alpha,$$

the probability taken over the joint draw of calibration and test data. The guarantee is finite-sample and distribution-free. It is also only marginal: it averages over the covariate space, over regimes, and, crucially here, over classes.

We report four coverage-related quantities, and the distinction between the first two is the subject of the paper. Marginal coverage is the fraction of all test cases whose true label lies in the prediction set. Label-conditional coverage is the same fraction computed within a single true class; default-class coverage is label-conditional coverage on the true-default class y = 1, and it is the statistic that carries the argument, because on imbalanced PD data marginal coverage is dominated by the non-default class and can be satisfied while default-class coverage is near zero. A label-conditional conformal predictor calibrates a separate quantile q-hat_y on the calibration scores of each true class y and applies q-hat_y to test cases according to the class whose set membership is being evaluated, so that coverage holds within each class rather than only on average. Regime-conditional coverage is any of these computed within a single regime; the default-class coverage gap is the nominal level 1 minus alpha minus the regime-conditional default-class coverage. Average set size is the mean cardinality of the prediction sets and measures efficiency: at equal coverage, smaller sets are more informative. Expected calibration error (ECE) summarises the point calibration of the base score and is reported as context.

## 4 Methods

### 4.1 Nonconformity scores

For binary PD we use two scores. The LAC score [7] is s(x, y) = 1 minus p-hat(y | x); a class enters the set when its estimated probability is at least 1 minus q-hat. LAC yields the smallest sets consistent with marginal coverage. The APS score [8] accumulates sorted class probabilities down to and including the true class, with a uniform randomisation term that makes coverage exact; it produces larger but more adaptive sets. Both are computed from the same base class-probability matrix, so switching between them changes only the geometry of the sets, not the base model.

### 4.2 Split conformal (baseline)

Split conformal calibrates a single q-hat from all source-era calibration scores and applies it to every test case. It carries the marginal coverage guarantee of Section 3 under exchangeability. It is the baseline whose marginal coverage we find is met while its default-class coverage is essentially zero, and it is the construction a practitioner would reach for first.

### 4.3 Label-conditional (class-conditional) conformal

To obtain coverage within the default class rather than on average, label-conditional conformal [7,9] calibrates a separate quantile q-hat_y on the calibration scores of each true class y = 0, 1 and evaluates membership of class y against q-hat_y. This is the Mondrian construction of Vovk [9] with the true class as the taxonomy. Under exchangeability within each class it delivers coverage at least 1 minus alpha within each class, so default-class coverage becomes an honest, non-trivial number. It is the instrument that reveals both the informative in-regime behaviour and the across-boundary collapse, and its per-class threshold is what the in-regime recalibration of Section 4.6 re-estimates.

### 4.4 Mondrian (group-conditional) conformal

Mondrian conformal prediction [9] calibrates a separate quantile q-hat_g for each group g from that group's calibration scores and applies it to test cases in the same group, with a pooled fallback for empty groups. When the grouping is a borrower attribute, Mondrian delivers coverage within each group, the equal-reliability object of Section 6.5. When the grouping is the regime and some in-regime calibration data exist, Mondrian becomes a partial regime repair. When the taxonomy is the true class it coincides with the label-conditional construction of Section 4.3; the equal-reliability arm applies it jointly over class and group so that default-class coverage is equalised across groups.

### 4.5 Weighted conformal for covariate shift

When the covariate law shifts between source and target but the conditional label law P(y | x) is stable, weighted conformal prediction [11] restores coverage. A domain classifier g(x) estimating P(target | x) is fit on the pooled source and target covariates, and each calibration score is weighted by the likelihood ratio w(x) proportional to g(x) divided by 1 minus g(x); each test case receives its own weighted quantile. Weighted conformal repairs the covariate-shift component of a regime change and cannot repair a change in the conditional default law, because reweighting the covariates leaves the conditional untouched. This limitation is the diagnostic we exploit: if weighting fails to repair the coverage loss, the loss is conditional (concept) shift, not covariate shift.

### 4.6 In-regime recalibration and adaptive conformal inference

Two repairs target the conditional shift directly. The first re-estimates the per-class conformal quantile of Section 4.3 on a slice of labelled data drawn from the target regime itself, so the default threshold reflects the deployed conditional law rather than the calm-era one. This is realistic because a lender receives outcomes with a lag, so a modest number of recent labelled defaults accumulate during a regime. The second is adaptive conformal inference (ACI) [12], which processes the test stream in time order and updates the miscoverage level after each observed outcome by

$$\alpha_{t+1} = \alpha_t + \gamma\,(\alpha - \text{err}_t), \qquad \text{err}_t = \mathbb{1}\{\, y_t \notin C_t \,\},$$

where C_t is the set built from the fixed source-era calibration pool at the clipped level alpha_t and gamma is a step size. When the target era is harder than calibration, errors accumulate, alpha_t falls, the effective quantile rises, and the sets widen until realised coverage returns to target. ACI restores marginal coverage online at a set-size cost; the in-regime recalibration restores default-class coverage from a small labelled slice.

### 4.7 Conformalised discrete-time survival for lifetime PD

IFRS 9 [3] impairment requires a lifetime PD, the cumulative default probability over a multi-period horizon. Following the discrete-time survival tradition [17,18], each loan is expanded into person-period rows and a pooled logistic model with a piecewise-constant baseline estimates the discrete hazard

$$h_t(x) = \mathbb{P}(\text{default in period } t \mid \text{survived to } t,\ x).$$

The lifetime PD over a horizon H is

$$\text{LPD}(x) = 1 - \prod_{t=0}^{H-1}\big(1 - h_t(x)\big),$$

and the conformal band uses the absolute lifetime residual as its nonconformity score, s_i = | D_i - LPD(x_i) |, where D_i indicates default at any period within the horizon. Calibrating q-hat on this score gives the band

$$C(x) = \big[\, \text{LPD}(x) - \hat q,\ \text{LPD}(x) + \hat q \,\big], \text{ clipped to } [0, 1].$$

Under exchangeability of the lifetime residuals this satisfies P(D in C(x)) at least 1 minus alpha for a fresh loan, with band width the lifetime analogue of set size. As Section 6.6 shows, the rare-event imbalance defeats a naive marginal band exactly as in the one-period case: the band brackets 0, so a realised default is almost never inside it, and the honest target is outcome-conditional coverage.

### 4.8 The regime taxonomy

The regime label partitions the 1999 to 2025 window into macroeconomic eras defined ex ante by dated, publicly recorded events, applied to each loan through its origination vintage. Six regimes follow the shared foundation taxonomy: a pre-crisis expansion (pre_gfc, 1999 to 2004); the global financial crisis (gfc, 2005 to 2008 origination vintages, which default heavily as the crisis hits their early life); a long recovery and low-rate era (post_gfc_calm, 2009 to 2019); a COVID-19 era (covid_forbearance, 2020 to 2021); a rate-shock era (rate_shock, 2022 to 2024); and a post-rate-shock tail (post_rate_shock, 2025). Boundaries are fixed before any coverage number is computed. The headline out-of-time design calibrates on the pre-crisis calm era and tests forward.

### 4.9 Evaluation metrics

The headline metric is default-class (label-conditional) coverage against the nominal 1 minus alpha, with marginal coverage reported alongside to expose the gap between them. Efficiency is average set size for one-period PD and band width for lifetime PD, reported so a repair's cost is visible. Point calibration of the base score is reported as ECE for context, and discrimination (AUC) as a secondary check that the base model ranks sensibly; neither is the object of the study. Every coverage figure is accompanied by a within-source-era control, in which calibration and test are both drawn from the source era, so a coverage loss can be attributed to the boundary crossing rather than to a machinery defect.

## 5 Data and experimental design

### 5.1 Data

The empirical base is the Freddie Mac Single-Family Loan-Level Dataset, monthly loan-level origination and performance records for United States agency single-family mortgages. The full population is 48,597,636 loans across 107 origination quarters (1999Q1 to 2025Q3), with 1,470,263 defaults. A loan is defined as default (default = 1) if it ever reaches 180 or more days past due (D180) or terminates with a credit-event zero-balance code (third-party sale, short sale or charge-off, or real-estate-owned disposition), following the dataset General User Guide. All modelling uses a seeded, diagnostics-rich stratified sample of the population (at most 50,000 loans per origination quarter, seed 0); every figure reported here is an aggregate visualisation, and no loan-level record is reproduced.

Because origination vintages later than 2021 are right-censored (too little time to reach D180), and because the analysis compares regimes over a common window, the default label is fixed-horizon: default within K months of origination, derived from the loan's own default period. The primary horizon is K = 60 months, over which the pre-crisis, crisis and post-crisis eras are long observed and robust; a K = 36 month horizon is used for the multi-regime analysis so that the COVID-19 and rate-shock vintages are observable over an equal window. Two honest caveats attach to the data and are carried throughout. First, the COVID-19 era reads artificially benign: CARES-Act forbearance let borrowers pause payments without tripping the D180 threshold, and COVID vintages are prime-refinance heavy and only partly observed, so a low realised COVID default rate reflects policy suppression and composition, not low underlying risk. This makes COVID-19 a regime shift in the opposite direction from the 2008 crisis, which the coverage analysis exploits but must caveat. Second, the dataset carries no protected attributes, so the equal-reliability arm uses observable credit-score bands as the grouping and makes no claim about legally protected classes; a protected-attribute extension would require external linkage and is out of scope here.

### 5.2 Out-of-time regime design

The base model is a histogram gradient-boosting classifier trained on origination features of pre-crisis calm vintages only. Split and label-conditional conformal quantiles are calibrated on a disjoint pre-crisis calibration set. Coverage is then measured out of time, on the crisis cohort and on every later era, with a within-source-era control (a further pre-crisis-only split) isolating the boundary crossing. For the primary 60-month single-boundary analysis the sample is 300,000 training, 50,000 calibration, 50,000 pre-crisis control, 60,000 crisis test, and 50,000 post-crisis test loans, with a 20,000-loan crisis slice reserved for the in-regime recalibration. The multi-regime analysis (36-month horizon, origination cutoff 2022Q3) calibrates on pre-crisis vintages and tests 50,000 to 60,000 loans in each of the crisis, post-crisis calm, COVID-19 and rate-shock eras. All splits are time-ordered with no cross-boundary leakage; base models are fit on proper-training only, conformal quantiles on calibration only, and coverage is measured on the target era.

## 6 Results

### 6.1 Discrimination survives the regime shift; calibration does not

The base model ranks borrowers acceptably in every regime but its point calibration drifts severely across the crisis boundary (Table 1). Discrimination falls only modestly, AUC 0.849 on the pre-crisis control to 0.749 on the crisis cohort, while the expected calibration error rises roughly ninety-fold, from 0.0007 to 0.063, as the realised 60-month default rate jumps from 1.07 per cent to 7.31 per cent. Calibration, not ranking, is what the regime shift destroys, which is exactly what a coverage lens should catch and an AUC-based validation would miss.

Table 1: Base histogram gradient-boosting model by regime (60-month fixed-horizon default, out-of-time design, seed 0; from results/gse_coverage.json). Discrimination degrades modestly across the crisis boundary while point calibration (ECE) drifts by roughly two orders of magnitude.

| Regime | 60-month default rate | AUC | ECE |
|---|---:|---:|---:|
| pre-crisis control | 1.07% | 0.849 | 0.0007 |
| crisis (2008) | 7.31% | 0.749 | 0.063 |
| post-crisis calm | 1.72% | 0.756 | 0.012 |

### 6.2 Marginal coverage is met but conceals near-zero default-class coverage

Split conformal holds its marginal guarantee in the calibration era and loses only about four percentage points across the crisis boundary (LAC marginal coverage: control 0.898 and 0.798, crisis 0.858 and 0.759, at the 0.90 and 0.80 targets), while over-covering in the post-crisis calm (0.947 and 0.878). A model-risk function reading these numbers would see a guarantee substantially intact. It is not: with a 1 to 7 per cent base rate the LAC sets attain marginal coverage by predicting the non-default majority, and their default-class coverage is 0.000 in every regime and at both levels. The APS score, which is designed for better conditional coverage, does no better on the minority class here, reaching only 0.047 default-class coverage in the calibration era and 0.006 across the crisis boundary. Marginal conformal coverage is satisfied by the easy majority class and says nothing about whether a realised default is covered.

### 6.3 Default-class coverage holds in-regime, then collapses across every boundary

Under a per-class (label-conditional) threshold, default-class coverage becomes an honest number, and the picture inverts. Within the calibration era it holds at nominal, 0.908 and 0.797 at the 0.90 and 0.80 targets, with non-trivial set sizes (mean 1.30 and 1.05), so the guarantee is meaningful where exchangeability holds. It then collapses across the crisis boundary to 0.779 and 0.584, and, strikingly, collapses further across the calm-to-calm post-crisis boundary to 0.640 and 0.455 (Table 2). The post-crisis break exceeds the crisis break: post-crisis underwriting changed the feature-to-default relationship, so any regime shift, not only a crisis, forfeits class-conditional reliability.

Table 2: Default-class (label-conditional) coverage by regime, 60-month single-boundary design (from results/gse_coverage.json). Coverage holds at nominal in the calibration era and collapses across both the crisis and the post-crisis calm boundaries, the latter more severely.

| default-class coverage | alpha = 0.1 (nominal 0.90) | alpha = 0.2 (nominal 0.80) |
|---|---:|---:|
| pre-crisis control (in-regime) | 0.908 | 0.797 |
| crisis (2008) | 0.779 | 0.584 |
| post-crisis calm | 0.640 | 0.455 |

The collapse is universal across all four boundaries and both directions of macro movement (Table 3 and Figure 1). At the 36-month horizon that renders the COVID-19 and rate-shock vintages observable, default-class coverage falls from 0.918 in the calibration era to 0.762 into the crisis, 0.550 into the post-crisis calm, 0.452 into COVID-19, and 0.646 into the rate shock, while marginal coverage stays between 0.899 and 0.989 throughout and increasingly over-covers as the sets go uninformative for the majority class. Every shift forfeits 14 to 45 percentage points of default-class coverage while the marginal figure a bank would report stays reassuringly high. COVID-19 is the worst despite the lowest default rate: its realised defaulters are prime-looking borrowers who defaulted for pandemic reasons the origination features never saw, so the calm-calibrated default threshold excludes them, and CARES-Act forbearance further confounds the label (Section 5.1). The 60-month horizon reproduces the ordering (crisis 0.778, post-crisis 0.647, COVID-19 0.571). Marginal conformal coverage is not merely insufficient under regime shift on imbalanced credit data; it is actively misleading.

Table 3: Default-class coverage collapses across every regime boundary while marginal coverage stays high (36-month horizon, origination cutoff 2022Q3; from results/multiregime_coverage.json). The marginal column is the split-conformal marginal coverage at alpha = 0.1; the default-class columns are label-conditional coverage.

| Regime | default-class @0.1 (nom 0.90) | default-class @0.2 (nom 0.80) | marginal @0.1 |
|---|---:|---:|---:|
| pre-crisis control (in-regime) | 0.918 | 0.789 | 0.899 |
| crisis (2008) | 0.762 | 0.518 | 0.921 |
| post-crisis calm | 0.550 | 0.318 | 0.978 |
| COVID-19 (forbearance) | 0.452 | 0.183 | 0.989 |
| rate shock | 0.646 | 0.304 | 0.978 |

Figure 1: Default-class versus marginal coverage by regime (36-month horizon, alpha = 0.1, nominal 0.90; from results/multiregime_coverage.json). Marginal coverage (blue) stays at or above nominal in every regime and over-covers after each shock, while default-class coverage (vermillion) holds at nominal only in the pre-crisis calibration era and collapses across every boundary, worst into COVID-19. Aggregate visualisation; source file figures/coverage_by_regime.png.

### 6.4 The collapse is conditional shift, and a little in-regime data repairs it

The mechanism is a change in the conditional default law, not a covariate-mix shift, and the two repair instruments separate cleanly (Table 4). Covariate-shift-weighted conformal does not repair the crisis coverage loss (marginal 0.852 and 0.753 against 0.90 and 0.80), confirming the break is not pure covariate shift: reweighting the calibration set toward the crisis covariate distribution cannot recover coverage because the conditional probability P(default | x) has itself risen. The two instruments that respond to the conditional change do repair. Adaptive conformal inference restores marginal crisis coverage to nominal (0.900 and 0.800, with alpha_t self-adjusting from 0.10 to 0.045) at a small set-size cost (mean 1.08); Mondrian recalibration by regime, using in-regime calibration data, restores per-regime marginal coverage (0.895 and 0.796). These, though, repair the marginal figure. The decision-relevant repair is of default-class coverage, and it is achieved by re-estimating the per-class threshold on a slice of crisis-era labels (Table 5 and Figure 2): with no in-regime data the collapsed default-class coverage is 0.786 and 0.581, roughly two thousand crisis-era labels restore it to nominal (0.901 and 0.821), and further labels add little (0.913 and 0.815 at forty thousand). Blending calm and crisis calibration only partially repairs it (0.863 and 0.724), because the abundant calm labels dominate the threshold. A lender receives outcomes with a lag, so a few thousand recent labelled defaults are a realistic recalibration budget, and they are what restore reliability that a global covariate reweight cannot.

Table 4: Marginal crisis-coverage repairs, 60-month design (from results/gse_coverage.json). Weighted conformal fails to repair, pinning the break as conditional (concept) shift rather than covariate shift; adaptive conformal inference and in-regime Mondrian recalibration restore marginal coverage.

| Method | coverage @0.1 | coverage @0.2 | note |
|---|---:|---:|---|
| split conformal (baseline) | 0.858 | 0.759 | loses marginal coverage across boundary |
| weighted conformal (covariate) | 0.852 | 0.753 | does not repair: not covariate shift |
| adaptive conformal inference | 0.900 | 0.800 | restores marginal coverage, set-size cost |
| Mondrian by regime (in-regime) | 0.895 | 0.796 | restores marginal coverage |

Table 5: Default-class coverage restored by in-regime recalibration of the per-class threshold, 60-month crisis boundary (from results/repair_fairness.json). About two thousand crisis-era labels suffice; blending with the abundant calm labels only partially repairs.

| crisis calibration labels used | default-class @0.1 | default-class @0.2 |
|---|---:|---:|
| none (calm calibration only) | 0.786 | 0.581 |
| 2,000 | 0.901 | 0.821 |
| 10,000 | 0.904 | 0.806 |
| 40,000 | 0.913 | 0.815 |
| blended calm + 10,000 crisis | 0.863 | 0.724 |

Figure 2: Default-class coverage against the number of in-regime (crisis-era) calibration labels used to re-estimate the per-class threshold, at alpha = 0.1 and alpha = 0.2 (from results/repair_fairness.json). Coverage rises from the collapsed calm-calibrated baseline to nominal within roughly two thousand labels and is flat thereafter. Aggregate visualisation; source file figures/repair_curve.png.

### 6.5 Equal reliability across borrower groups

Default-class coverage should not depend on the borrower group, and under a single pooled threshold it does, badly (Table 6 and Figure 3). Across credit-score bands the pooled per-class threshold leaves default-class coverage ranging from 1.000 in the lowest-score band to 0.383 in the highest, a spread of 0.617 at the 0.90 target and 0.777 at the 0.80 target: the high-score band, whose defaulters are the most atypical, is the least covered. Group-conditional (Mondrian) calibration, the same machinery as the regime repair applied over credit-score bands, equalises it, shrinking the spread to 0.064 and 0.095 (a roughly tenfold reduction) with each band landing near nominal. This is an equal-reliability property, equal coverage across groups, distinct from parity of point predictions. The groups here are observable credit-score bands, not protected attributes, which the dataset does not carry (Section 5.1); the demonstration is of the mechanism, and a protected-attribute version would require external linkage.

Table 6: Default-class coverage by credit-score band under a pooled threshold versus group-conditional (Mondrian) calibration, 60-month design, alpha = 0.1 (from results/repair_fairness.json). The pooled threshold under-covers the high-score band severely; group-conditional calibration equalises coverage.

| credit-score band | pooled default-class coverage | Mondrian default-class coverage |
|---|---:|---:|
| 0-660 | 1.000 | 0.929 |
| 660-720 | 0.913 | 0.879 |
| 720-760 | 0.568 | 0.943 |
| 760-851 | 0.383 | 0.894 |
| spread (max - min) | 0.617 | 0.064 |

Figure 3: Default-class coverage by credit-score band, pooled versus group-conditional (Mondrian) calibration, alpha = 0.1, nominal 0.90 (from results/repair_fairness.json). The pooled threshold leaves a 0.617 spread with the highest-score band covered at 0.383; Mondrian calibration pulls every band near nominal, spread 0.064. Aggregate visualisation; source file figures/fairness_spread.png.

### 6.6 The lifetime-PD survival arm inherits the imbalance pathology

The conformalised IFRS 9 lifetime-PD band (discrete-time pooled-logistic hazard, six-year horizon) reproduces the one-period lesson rather than escaping it (from results/survival_gse.json). The pre-crisis-calibrated hazard grossly under-predicts crisis lifetime default, a mean predicted lifetime PD of 2.6 per cent against a realised 8.2 per cent, and the band's marginal coverage degrades across the boundary (control 0.901 to crisis 0.877 at alpha = 0.1) with adaptive conformal inference restoring it (0.900). But as in the cross-sectional case the marginal band coverage is carried by non-defaulters: the band |D - LPD| brackets 0, so a realised default (D = 1) is essentially never inside it, and in-regime recalibration does not help (0.847). The honest metric is therefore outcome-conditional coverage of the rare default event, and a satisfactory distribution-free lifetime-PD interval for that event is left open. We report the survival arm as a limitation that mirrors the cross-sectional core, not as a separate contribution, and we do not overclaim a lifetime coverage guarantee for the default event.

## 7 Discussion

### 7.1 Marginal coverage is the trap, class-conditional coverage is the target

The operationally important finding is not that conformal coverage fails under regime shift; it is that the coverage statistic a practitioner would naturally compute stays high while the reliability that matters has already gone. On imbalanced PD data the marginal guarantee is real but vacuous: a set that predicts the 93 to 99 per cent non-default majority satisfies it before the default class is considered, and after a shock the sets go uninformative for the majority and marginal coverage rises still further, to 0.98 or 0.99, exactly as the model stops covering defaults. A model-risk function that certified a PD model on marginal conformal coverage would be certifying the illusion. The corrective is to measure coverage class-conditionally, on the default event the model exists to catch, and once that is done the reliability failure is stark and it tracks the macro regime. This is why the paper's headline is a reframing of the metric, not a new estimator.

### 7.2 The mechanism is conditional shift, which dictates the repair

The collapse is a change in the conditional default law, P(default | x) rising for fixed features when the macro environment turns, not a change in the mix of borrowers. The evidence is that covariate-shift-weighted conformal, which by construction can only correct the covariate component, does not repair it, whereas re-estimating the per-class threshold on in-regime labels does. This has a concrete operational consequence. A lender cannot buy back default-class reliability by reweighting toward the new book's covariate distribution; it must obtain some in-regime labelled outcomes and recalibrate on them. The good news is the budget is small, roughly two thousand crisis-era labels restore nominal default-class coverage, which is within reach given that lenders receive outcomes with a lag and accumulate recent defaults during a regime. The result also explains why the post-crisis calm boundary breaks coverage more than the crisis itself: the change that matters is any change in the feature-to-default map, and post-crisis underwriting changed it as much as the crisis did.

### 7.3 Equal reliability and its limits here

Group-conditional calibration equalises default-class coverage across credit-score bands with the same machinery that repairs the regime shift, and the failure it corrects is instructive: the pooled threshold most under-covers the high-score band, whose few defaulters are the most atypical, so an equal-reliability lens exposes exactly the group a marginal statistic would neglect. The honest limit is that the Freddie Mac data carry no protected attributes, so this is a demonstration on observable credit-score bands, not a fairness finding about legally protected classes. Using a group attribute to select a calibration quantile also raises a disparate-treatment question that is legal rather than statistical, and that a protected-attribute extension via external linkage would have to confront directly.

### 7.4 Limitations

Four limitations bound the contribution. First, the COVID-19 era is confounded: CARES-Act forbearance suppresses realised defaults and the vintages are prime-heavy and partly observed, so the COVID-19 coverage numbers are best read as evidence that a shift in either macro direction breaks default-class coverage, not as a clean estimate of pandemic default risk. Second, the survival arm does not deliver a usable distribution-free interval for the rare lifetime-default event; it inherits the imbalance pathology and is reported as a limitation, with outcome-conditional coverage identified as the correct but unsolved target. Third, the equal-reliability arm uses observable credit-score bands, not protected attributes, which the data do not contain. Fourth, adaptive conformal inference guarantees long-run marginal coverage, not coverage at every instant, and repairs the marginal rather than the default-class figure; the default-class repair relies on obtaining in-regime labels, which arrive with a lag, so there is a transient after a regime break during which default-class coverage is degraded and no amount of calm-era calibration removes it.

## 8 Conclusion

Credit-risk practice measures whether a PD model ranks borrowers and whether its point estimates are calibrated, but not whether its stated uncertainty holds when the economy turns, and the natural fix, conformal coverage, is more treacherous than it looks. On the full Freddie Mac Single-Family Loan-Level Dataset we find that split-conformal PD sets keep their marginal coverage across the 2008, post-crisis, COVID-19 and 2022 rate-shock regimes, and over-cover after each shock, while their coverage of the default class, the event the model exists to predict, is essentially zero. The reliability that matters is default-class coverage, and under a per-class threshold it holds at nominal in the calibration era and collapses by 14 to 45 percentage points across every regime boundary, in both macro directions, while the marginal figure stays high and conceals the collapse. The break is a change in the conditional default law: covariate-shift weighting cannot repair it, but re-estimating the per-class threshold on roughly two thousand in-regime labels restores default-class coverage to nominal, and the same group-conditional machinery equalises it across borrower groups, shrinking a 0.617 spread to 0.064. A conformalised lifetime-PD survival band inherits the same imbalance pathology and is reported as an open limitation. The decision-analytic message for model risk is precise and practical. A marginal coverage statement on an imbalanced PD model is not a reliability guarantee; it is a statistic that can look intact while the model has stopped covering defaults, and reliability under stress must be measured class-conditionally, on the default event, and repaired with in-regime labelled data.

## References

[1] Vovk, V., Gammerman, A. and Shafer, G. (2005) Algorithmic Learning in a Random World. New York: Springer.

[2] Angelopoulos, A. N. and Bates, S. (2023) Conformal prediction: a gentle introduction. Foundations and Trends in Machine Learning, 16(4), pp. 494 to 591.

[3] International Accounting Standards Board (2014) IFRS 9 Financial Instruments. London: IFRS Foundation.

[4] Board of Governors of the Federal Reserve System and Office of the Comptroller of the Currency (2011) Supervisory Guidance on Model Risk Management. SR Letter 11-7 / OCC Bulletin 2011-12.

[5] European Central Bank (2025) Guide to Internal Models. Frankfurt: European Central Bank, July 2025 revision.

[6] European Banking Authority (2023) Follow-up Report on Machine Learning for Internal Ratings-Based Models. EBA/REP/2023/28, 4 August 2023.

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

## Appendix

### Appendix A: The finite-sample conformal quantile

For calibration scores s_1 to s_n and target level alpha, the conformal quantile is the k-th smallest score with k equal to the ceiling of (n plus 1) times (1 minus alpha). When k exceeds n the quantile is taken as plus infinity, so the prediction set contains every class and coverage is trivially at least 1 minus alpha; when alpha is at least 1 the quantile is minus infinity and the set is empty. The plus-one is the finite-sample correction that makes marginal coverage at least 1 minus alpha exactly under exchangeability. The identical quantile rule is used for the one-period sets, the per-class (label-conditional) thresholds, and the lifetime-PD band, so the arms of the paper share a single calibration rule; the label-conditional and group-conditional constructions apply it separately within each class or group.

### Appendix B: Weighted conformal quantile

For weighted conformal prediction the calibration scores carry non-negative likelihood-ratio weights w_i and the test point carries its own weight. The weighted quantile is the smallest score s such that the normalised weight of calibration scores at most s, together with the test point's own normalised mass, reaches 1 minus alpha; if all calibration points do not reach it, the residual mass sits on the test point's atom at plus infinity and the quantile is plus infinity. The weights are estimated by a domain classifier g(x) separating source from target covariates, with w(x) proportional to g(x) divided by 1 minus g(x); the proportionality constant cancels in the normalisation.

### Appendix C: Adaptive conformal inference update

Adaptive conformal inference processes the test stream in time order and updates alpha_{t+1} equal to alpha_t plus gamma times (alpha minus err_t), where err_t is 1 if the realised label was not covered and gamma is the step size. The set at step t is built from the fixed source-era calibration pool at the clipped level alpha_t. Because the update needs the realised label, the scheme is intrinsically online and requires the stream in time order; shuffling destroys the guarantee. In the reported runs alpha_t adapts from 0.10 to 0.045 (and from 0.20 to 0.14) across the crisis cohort, and adapts similarly for the lifetime band, widening the sets until realised marginal coverage returns to target.

### Appendix D: Default label and horizon

A loan is default if it ever reaches 180 or more days past due or terminates with a credit-event zero-balance code (third-party sale, short sale or charge-off, or real-estate-owned disposition), per the dataset General User Guide. The fixed-horizon label sets default = 1 if this occurs within K months of origination, derived from the loan's default period, so all vintages are compared over a common window despite right-censoring of recent originations. The primary horizon is K = 60 months; the multi-regime analysis uses K = 36 months so that the COVID-19 and rate-shock vintages are observable over an equal window. Regimes are assigned from each loan's origination vintage using the dated, ex ante taxonomy of Section 4.8.

### Appendix E: Reproduction

The single-boundary coverage, marginal repairs, and base-model diagnostics are produced by code/run_gse_coverage.py (results/gse_coverage.json); the multi-regime collapse by code/run_multiregime_coverage.py (results/multiregime_coverage.json); the in-regime default-class repair and the equal-reliability arm by code/run_m1_repair_fairness.py (results/repair_fairness.json); and the lifetime-PD survival band by code/run_survival_gse.py (results/survival_gse.json). Figures are produced from those JSON files by code/make_figures.py. All runs use seed 0 on the seeded stratified sample; every number in this manuscript traces to one of the four results files.
