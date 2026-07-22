Transition-Specific Calibration Fails Where Pooled Calibration Passes: A Multistate Audit of Mortgage Risk Across the Financial Crisis, the Pandemic, and the Rate Shock

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

A mortgage risk model calibrated in a calm market must remain reliable when the market changes, and the standard evidence that it does is a calibration statistic computed on the pooled prediction. This paper shows that pooled calibration is the wrong test for a multistate model, because it is dominated by the one transition that does not break. We build a leakage-free multistate performance panel from the public Freddie Mac Single-Family Loan-Level Dataset, spanning 1999 to 2025 and 45.6 million monthly transition rows, in which each loan-month occupies one of six states: current, early delinquency, serious delinquency, forbearance or modification, prepayment, and credit event. Three model families, a discrete-time multinomial hazard, a gradient-boosted hazard, and a neural hazard, are calibrated once on the pre-2007 calm era and evaluated out-of-time, transition by transition, across the global financial crisis, the COVID-19 forbearance period, and the 2022 to 2024 rate-hiking regime. The pooled confidence calibration error stays low in every regime, which would ordinarily be read as the model surviving. The transition-specific audit contradicts this directly. [Results pending final G2 numbers.] We interpret this as the multistate generalisation of a class-conditional reliability failure, provide a released build recipe for the panel, and connect calibration failure to portfolio-level loss. All results are produced in Python from public data with a fixed seed.

## 1. Introduction

The reliability of a credit risk model under changing conditions is usually summarised by a single number. A model is fitted or recalibrated on recent data, its predicted probabilities are compared with realised outcomes on a later sample, and a calibration statistic such as the expected calibration error is reported. When that number is small, the model is treated as trustworthy for provisioning, pricing, and capital. The financial crisis of 2007 to 2009 is the standard cautionary example of what happens when this trust is misplaced, and a large literature has since asked how mortgage models should be validated so that a repeat is less likely.

This paper makes a narrow but consequential point about that validation. When the outcome being modelled is not a single binary event but a set of competing transitions among several states, a pooled calibration statistic is not a summary of the model's reliability. It is a summary of the model's reliability on the most frequent transition, weighted by how frequent that transition is. In a mortgage panel the most frequent transition by a very wide margin is the loan that was current staying current, and that transition is the one least disturbed by a crisis. A pooled statistic can therefore report that a model is well calibrated in a regime in which the transitions that actually matter for loss, the movements into and out of serious delinquency, forbearance, modification, and foreclosure, are severely miscalibrated. The reassurance is real arithmetic and it is misleading.

We demonstrate this on the transitions that mortgage risk management cares about, using the public Freddie Mac Single-Family Loan-Level Dataset, and we do so across three regimes that differ from the calm calibration era in three different ways. The global financial crisis raised default risk. The COVID-19 period suppressed measured default through statutory forbearance while creating a large population of loans in a payment-suspended state. The 2022 to 2024 rate shock froze the refinancing channel and changed the composition of the at-risk book. A model calibrated before any of these events is asked, transition by transition, whether its probabilities still hold.

The contribution is fourfold. First, we release a build recipe for a leakage-free multistate mortgage performance panel, licence-compliant in that no dataset rows are redistributed, that reconstructs six states per loan-month from the raw performance files. Second, we run three model families of increasing flexibility as a calibration test rather than a predictive contest, so that any calibration failure common to all three is attributed to the regime and not to a modelling choice. Third, and centrally, we evaluate calibration transition by transition and regime by regime, using an integrated calibration index alongside the expected calibration error, and we contrast this with the pooled statistic to show precisely what pooling conceals. Fourth, we connect the transition-specific calibration failures to portfolio-level loss computed from the dataset's own loss fields.

The framing is deliberately one of measurement rather than causal identification. We do not claim to explain why forbearance behaviour changed, and we are careful to separate genuine behavioural change from changes in the composition of a pooled state. We claim only to measure, on public data and with a reproducible pipeline, where and by how much a calm-calibrated multistate model becomes unreliable when the regime changes, and to show that the industry-standard pooled check does not see it.

## 2. Related work and position

The econometrics of mortgage termination as competing risks is mature. The joint modelling of prepayment and default as dependent competing risks with unobserved heterogeneity is canonical[1], with antecedents in the proportional-hazard treatment of prepayment and default[2] and extensions that enrich the heterogeneity and dynamic selection[3]. Default modelled as an episode with cure and foreclosure resolutions[4], and the later literature on modification and redefault after the financial crisis[5], established the states we reconstruct. None of this work is a rival to the present paper; it is the intellectual foundation for treating the mortgage as a multistate object.

Three more recent lines sit closer, and we position against each explicitly. Dynamic multistate delinquency models for mortgages, including recurrent-event and macro-scenario stress-testing frameworks[6], and multistate transition probabilities feeding portfolio profitability[7], establish the multistate-hazard machinery in an econometric stress-testing idiom; they do not audit transition-specific calibration across realised regimes. Machine-learning survival and competing-risk models, including deep multi-period transition models on very large loan panels[8] and deep survival and random-survival-forest comparisons on mortgage competing risks[9], establish that flexible learners fit these transitions well, but they evaluate with discrimination measures rather than regime-conditional calibration, and the largest are estimated on proprietary data. Most closely, recent work combines tree-boosting with spatio-temporal frailty on the public Freddie data with out-of-time evaluation, expected calibration error, and portfolio loss[10], and a semi-structured multistate delinquency model on the same data reports transition-conditional calibration[11]. The first models a binary default rather than the full exit-state space and reports pooled calibration; the second restricts the state space to the delinquency ladder without prepayment, modification, or the competing exits, and its evaluation window ends before the rate shock.

The methodological transfer we make is to treat calibration in the competing-risk multistate setting with the tools developed for that purpose in biostatistics, the integrated calibration index and graphical calibration curves for competing risks[12], applied here transition by transition and regime by regime. The organising idea, that a marginal or pooled reliability statistic can pass while a conditional one fails, is the multistate generalisation of the class-conditional coverage failure documented for conformal prediction on imbalanced credit outcomes in the wider programme to which this paper belongs.

The defensible delta is the conjunction, not any single axis. No prior work delivers, on the public Freddie data through 2025, a full-exit multistate panel that includes forbearance and modification as a real state, evaluated by three model families, judged by transition-specific calibration regime by regime including the 2022 to 2024 rate shock, with the released panel recipe and the link to portfolio loss. Each component alone is present in the literature above; their conjunction, and the pooled-versus-transition-specific contrast that is the paper's point, is not.

## 3. Data

The Freddie Mac Single-Family Loan-Level Dataset is a public release covering fixed-rate single-family mortgages acquired by Freddie Mac, comprising an origination file of loan and borrower characteristics and a monthly performance file that records, for each loan-month, the delinquency status, any zero-balance (termination) code, a modification flag, a borrower-assistance status code, a payment-deferral flag, the current actual unpaid balance, and, on the disposition of a credit event, loss fields. We use the full history from the 1999 first quarter to the 2025 third quarter, 107 origination quarters. The dataset licence prohibits redistribution of the rows; accordingly we release the code that reconstructs the panel from a reader's own licensed download, and no rows are published.

We reconstruct, for each loan-month, one of seven states. Six are substantive: current, early delinquency (one to two payments past due), serious delinquency (three or more payments past due, including real-estate-owned acquisition), forbearance or modification, prepayment (an absorbing termination), and credit event (an absorbing default termination, comprising the third-party sale, short sale, and real-estate-owned disposition zero-balance codes). A seventh, other exit, collects the remaining zero-balance codes (repurchase and note sale) and is treated as censoring. The forbearance-or-modification state is entered when the modification flag is set in the current period, when the borrower-assistance status code indicates forbearance, a repayment plan, or a trial modification, or when the payment-deferral flag is set; it takes precedence over the delinquency ladder in the month it occurs. A modification flag indicating a modification in a prior period does not, by itself, place the loan in the state, so that the state measures active assistance rather than a historical marker.

A Stage-0 observability audit, run before any modelling, confirmed that all six substantive states occur in countable quantity in every regime, streaming the raw monthly files directly. In four probe vintages representing the calm, crisis, pandemic, and rate-shock eras, prepayment terminations range from 52,205 to 900,586 loans per vintage, ever-serious-delinquency from tens of thousands, cures (a serious-delinquency month followed by a later return to current) from 8,398 to 19,536, active modifications from 2,545 to 14,233, and credit events from marginal counts in the youngest single vintages to 21,294 in the crisis cohort. Because credit events are marginal in any single recent vintage, evaluation pools quarters within a regime and reports Wilson intervals on sparse cells. The COVID-19 forbearance signal is directly observable: the borrower-assistance code marks 15,800 loans as in forbearance in the 2020 second-quarter vintage alone. Loss fields are populated on 87 to 97 per cent of credit-event loans, supporting the portfolio-loss analysis. Geography is available at property-state, metropolitan-statistical-area, and three-digit-postcode resolution; the metropolitan code is present on 82 to 91 per cent of loans from 2006 onward but on only 39 per cent in the earliest years, so property state is the robust regional unit and any regional analysis is explicitly regional rather than property-level.

To keep the panel to a tractable and reproducible size, each origination quarter is sampled to a fixed 8,000 loans under a seed that depends only on the quarter, so that the sample for any quarter is identical under any subset, resume, or reordering of the run. The resulting panel contains 45,643,356 monthly transition rows from the sampled loans across the 107 quarters. Each transition row records the state at month t, the state at month t+1, the duration in the current state, the loan age, the calendar month, and the origination covariates; the row is tagged with the calendar regime of the destination month. Rows whose destination is the censoring state are excluded from fitting and evaluation. No forward-looking information enters the features: the covariates are origination-time, and the only within-life features are the current state, its duration, and the loan age, all known at t. The terminal and loss fields never enter the transition features, a leakage boundary enforced in the panel builder.

The regimes are calendar windows chosen ex ante to mirror the three named episodes: a calm pre-crisis era through the 2006 calendar year, the financial crisis from 2007 to 2010, a post-crisis recovery from 2011 to 2019, the COVID-19 period from March 2020 through 2021, the rate shock from 2022 through 2024, and a short post-shock tail from 2025. Freddie Mac does not publish a regime label; the windows are an analyst choice, fixed and documented so that results are comparable rather than claimed uniquely correct. The calm era is the calibration era; the held-out calm loans form an in-distribution control.

## 4. Methods

### 4.1 Out-of-time design

The design is strictly out-of-time. All model fitting and all calibration use only transition rows whose destination month falls in the calm era. The calm loans are partitioned by a hash of the loan identifier so that one fifth are held out as an in-distribution control and never used in fitting. No transition from any later regime enters training or calibration. Each later regime is then scored with the frozen calm-calibrated model. This mirrors the discipline, established across the wider programme, of never shuffling a cross-validation fold across a regime boundary.

### 4.2 Three model families as a calibration test

Let $S_t \in \{0,1,2,3,4,5\}$ denote the state of a loan in month $t$, indexing current, early delinquency, serious delinquency, forbearance or modification, prepayment, and credit event, the last two absorbing. For a loan observed in state $j$ at month $t$ with covariate vector $x_t$, the discrete-time transition hazard is

$$p_{jk}(x_t) \;=\; \Pr\!\left(S_{t+1}=k \mid S_t=j,\, x_t\right), \qquad \sum_{k} p_{jk}(x_t) = 1,$$

where $x_t$ collects the origination covariates, an indicator of the current state, the duration already spent in that state, and the loan age, all measurable at $t$. Estimation targets $p_{jk}$ directly on the person-period representation, so that the model is a competing-risk hazard over the full exit-state space rather than a binary default classifier.

Three discrete-time hazard models predict the next-month state given the current state and covariates. The first is a multinomial logistic hazard, the econometric baseline, which specifies

$$p_{jk}(x_t) \;=\; \frac{\exp\!\left(\beta_k^{\top} x_t\right)}{\sum_{m} \exp\!\left(\beta_m^{\top} x_t\right)}.$$ The second is a gradient-boosted hazard, a histogram gradient-boosting classifier over the same design. The third is a neural hazard, a small multilayer perceptron in the spirit of deep discrete-time competing-risk models, labelled honestly as a multilayer-perceptron hazard rather than as any specific published architecture. The three are run not as a contest to crown a winner but as a calibration test: a calibration failure common to all three families is evidence about the regime, not about a modelling choice, because it is implausible that three learners of such different inductive biases share an estimator-specific artefact.

The dominant current-to-current training cell is downsampled at a keep rate $\kappa = 0.08$ with the compensating weight

$$w_i \;=\; \begin{cases} \kappa^{-1}, & (j,k) = (\text{current},\,\text{current}),\\[2pt] 1, & \text{otherwise,} \end{cases}$$

so that the models remain calibrated while the fit is tractable; the two weight-capable families receive the sample weights directly, and the neural family, which cannot take sample weights in this implementation, receives the equivalent prior correction applied to its predicted current-to-current probability and renormalised. All randomness is governed by a fixed seed.

### 4.3 Transition-specific calibration

For each model family, each regime, and each of the informative transitions, we compute the realised transition frequency, the mean predicted transition probability, a Wilson 95 per cent interval on the realised frequency, the expected calibration error over quantile bins, and the integrated calibration index. Writing $p_i$ for the predicted probability of the transition of interest on person-period row $i$ and $y_i \in \{0,1\}$ for whether that transition was realised, the expected calibration error over quantile bins $B_1,\dots,B_M$ is

$$\mathrm{ECE} \;=\; \sum_{m=1}^{M} \frac{|B_m|}{n} \left| \, \overline{y}(B_m) - \overline{p}(B_m) \, \right|,$$

and the integrated calibration index is

$$\mathrm{ICI} \;=\; \frac{1}{n} \sum_{i=1}^{n} \left| \, \hat{g}(p_i) - p_i \, \right|,$$

where $\hat{g}$ is an isotonic regression of $y$ on $p$, an estimate of the observed transition probability as a function of the predicted one. The index is the competing-risk calibration measure adapted from biostatistics[12]; unlike the binned error it does not depend on a bin count, and it penalises miscalibration wherever it occurs on the probability scale. Both are reported per transition and per regime. The informative transitions are the movements out of the current, early-delinquency, serious-delinquency, and forbearance-or-modification states into the outcomes that matter for loss and cure.

Alongside the transition-specific measures we compute, for each model and regime, a single pooled confidence calibration error over the model's top predicted class, the statistic a conventional validation would report. The comparison between the pooled statistic and the worst transition-specific index is the paper's central object.

### 4.4 State-composition control

The forbearance-or-modification state pools three triggers whose mix changes across regimes, from modification-flag driven in the calm era to assistance and deferral driven in the pandemic. A collapse in a transition out of this pooled state could therefore reflect a change in the composition of the state rather than a change in behaviour within it. We record the trigger source per loan-month and decompose the forbearance-exit transition by source and regime, testing whether the exit-rate change holds within a fixed trigger source. This separates institutional or behavioural change, which the finding claims, from composition drift, which it does not.

### 4.5 Regional and portfolio-loss arms

Two secondary arms are scoped modestly. The regional arm asks whether property-state dependence carries incremental calibration signal out-of-regime, by measuring between-state dispersion of calibration residuals and by testing whether adding the property state to the flexible model improves out-of-regime transition calibration. This is a controlled component, not a spatial-methods contribution; the resolution is regional, not property-level. The portfolio-loss arm computes, per regime, the realised credit-event loss rate from the dataset's loss fields against the loss implied by each model's predicted credit-event transition probabilities and a calm-era severity, reporting the under- or over-prediction factor and stating the severity-stationarity assumption plainly.

## 5. Results

[Section pending completion of the G2 gate: the composition-attack verdict on Finding 1, the spatial and portfolio-loss arms, and the independent QA audit of every number. The findings established on the full panel, to be finalised here, are the pooled-conceals-transition-specific headline, the appearance of a training-absent pathway, and the sign-flipping bias by transition, as recorded in RESULTS.md.]

## 6. Discussion

[Pending Results.]

## 7. Conclusion

[Pending Results.]

## References

1. Deng, Y., Quigley, J.M. and Van Order, R. (2000) Mortgage terminations, heterogeneity and the exercise of mortgage options. Econometrica, 68(2), pp. 275 to 308.
2. Schwartz, E.S. and Torous, W.N. (1989) Prepayment and the valuation of mortgage-backed securities. Journal of Finance, 44(2), pp. 375 to 392.
3. Clapp, J.M., Deng, Y. and An, X. (2006) Unobserved heterogeneity in models of competing mortgage termination risks. Real Estate Economics, 34(2), pp. 243 to 273.
4. Ambrose, B.W. and Capone, C.A. (1998) Modeling the conditional probability of foreclosure in the context of single-family mortgage default resolutions. Real Estate Economics, 26(3), pp. 391 to 429.
5. Calem, P.S., Jagtiani, J. and Maingi, R.Q. (2021) Redefault risk in the aftermath of the mortgage crisis: why did modifications improve more than self-cures? Journal of Real Estate Research, 43(2), pp. 145 to 180.
6. Bocchio, C., Crook, J. and Andreeva, G. (2023) The impact of macroeconomic scenarios on recurrent delinquency: a stress testing framework of multi-state models for mortgages. International Journal of Forecasting, 39(4), pp. 1655 to 1677.
7. Djeundje, V.B., Crook, J. and Andreeva, G. (2025) The devil in the details: dynamic prediction of loan portfolio profitability with macroeconomic drivers through multi-state modelling. European Journal of Operational Research, 327(2), pp. 703 to 715.
8. Sadhwani, A., Giesecke, K. and Sirignano, J. (2021) Deep learning for mortgage risk. Journal of Financial Econometrics, 19(2), pp. 313 to 368.
9. Blumenstock, G., Lessmann, S. and Seow, H.-V. (2022) Deep learning for survival and competing risk modelling. Journal of the Operational Research Society, 73(1), pp. 26 to 38.
10. Kündig, P. and Sigrist, F. (2026) A spatio-temporal machine learning model for mortgage credit risk: default probabilities and loan portfolios. European Journal of Operational Research, 331(3), pp. 1022 to 1041.
11. Medina-Olivares, V., Xia, W., Lessmann, S. and Klein, N. (2026) Semi-structured multi-state delinquency model for mortgage default. Working paper, arXiv:2603.26309.
12. Austin, P.C., Putter, H., Giardiello, D. and van Klaveren, D. (2022) Graphical calibration curves and the integrated calibration index (ICI) for competing risk models. Diagnostic and Prognostic Research, 6, article 2.
