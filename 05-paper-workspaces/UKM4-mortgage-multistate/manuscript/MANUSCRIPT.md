# Transition-Specific Calibration Fails Where Pooled Calibration Passes: A Multistate Audit of Mortgage Risk Across the Financial Crisis, the Pandemic, and the Rate Shock

Target journal: International Journal of Forecasting
Manuscript type: Research paper (forecasting methods and evaluation)
Status: G3 draft on the corrected v3 panel. Every empirical number reproduces from results/calibration_by_regime.json, results/composition_attack.json and results/spatial_loss.json (SEED=0) computed on the real Freddie Mac Single-Family Loan-Level Dataset 1999-2025. Honest caveats retained: modern-regime credit events are thin and the loss multiples are orders of magnitude not point estimates; loss realisation is right-censored for recent vintages; the calm loss ratio is partly in-sample; the neural family did not converge; the panel is a seeded 8,000-loans-per-quarter sample. A defect in our own state definition, found by the pre-specified attack and corrected before these results, is reported in Appendix A.

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

A mortgage risk model calibrated in a calm market must remain reliable when the market changes, and the standard evidence that it does is a calibration statistic computed on the pooled prediction. This paper shows that pooled calibration is the wrong test for a multistate model, because it is dominated by the one transition that does not break. We build a leakage-free multistate performance panel from the public Freddie Mac Single-Family Loan-Level Dataset, spanning 1999 to 2025 and 45.6 million monthly transition rows, in which each loan-month occupies one of six states: current, early delinquency, serious delinquency, forbearance or modification, prepayment, and credit event. Three model families, a discrete-time multinomial hazard, a gradient-boosted hazard and a neural hazard, are calibrated once on the pre-2007 calm era and evaluated out-of-time, transition by transition, across the global financial crisis, the COVID-19 forbearance period and the 2022 to 2024 rate-hiking regime. The pooled calibration error never exceeds 0.05 in any regime for any family, which would ordinarily be read as the model surviving. On the same predictions the transition out of forbearance carries an integrated calibration index of 0.80 in the pandemic, larger by a factor of sixteen, while the transition into forbearance from serious delinquency, assigned a structural zero by the calm-fitted model, accounts for a fifth of movements out of serious delinquency by 2025. The pooled statistic passes because the high-volume current-to-delinquency transition never breaks, with an index between 0.0043 and 0.0058 in every regime. Decomposing the forbearance state further shows its apparent behavioural collapse is not behavioural: no trigger source collapses, and the pooled exit rate falls from 0.787 to 0.095 only because the state's composition inverts from wholly modification-driven to 96 per cent assistance-driven, so the label denotes a different economic object over time. Calibration failure carries into portfolio loss, where crisis-era aggregate loss matches realised within 2 per cent only because a twofold over-prediction of event frequency cancels a twofold under-estimate of severity. We release the panel build recipe. All results are produced in Python from public data with a fixed seed.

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

### 5.1 Pooled calibration passes in every regime

Table 1 reports the pooled confidence calibration error for each model family and regime, the statistic a conventional out-of-time validation would report.

| model | calm control | gfc | post-gfc | covid | rate shock | post |
|---|---:|---:|---:|---:|---:|---:|
| multinomial hazard | 0.0039 | 0.0050 | 0.0041 | 0.0389 | 0.0079 | 0.0189 |
| gradient boosting | 0.0071 | 0.0086 | 0.0114 | 0.0496 | 0.0105 | 0.0134 |
| MLP hazard | 0.0036 | 0.0041 | 0.0129 | 0.0468 | 0.0103 | 0.0072 |

Table 1. Pooled confidence calibration error by model family and regime. Every entry lies at or below 0.05.

No entry exceeds 0.05. On this evidence a calm-calibrated multistate model passes the financial crisis, the pandemic and the rate shock with a calibration error that never leaves the range routinely accepted in model validation. The rest of this section shows that this reading is wrong, and shows precisely why the statistic cannot see the failure.

### 5.2 Transition-specific calibration fails, by up to a factor of sixteen

Table 2 reports, for the gradient-boosted hazard, the realised transition frequency, the mean predicted probability and the integrated calibration index for each informative transition and regime.

| transition | calm control | gfc | post-gfc | covid | rate shock | post |
|---|---|---|---|---|---|---|
| current to early delinquency | .0074/.0097/.0043 | .0086/.0090/.0051 | .0059/.0079/.0058 | .0042/.0081/.0052 | .0051/.0074/.0049 | .0049/.0081/.0051 |
| serious delinquency to credit event | .0399/.0119/.0508 | .0294/.0098/.0386 | .0323/.0086/.0404 | .0057/.0184/.0240 | .0090/.0188/.0275 | .0107/.0179/.0282 |
| serious delinquency to forbearance | .0002/.0000/n.a. | .0001/.0000/.0001 | .0221/.0000/.0221 | .1875/.0000/.1875 | .1542/.0000/.1542 | .2036/.0000/.2036 |
| forbearance to current | .7586/.6766/n.a. | .7870/.6563/.2221 | .2690/.7813/.5834 | .0955/.8779/.7958 | .1465/.8193/.7064 | .1566/.7856/.6737 |
| forbearance to serious delinquency | .0115/.0027/n.a. | .0595/.0041/.0606 | .0799/.0062/.0834 | .0328/.0012/.0325 | .1063/.0013/.1061 | .1195/.0016/.1193 |
| serious delinquency to current | .0740/.0350/.0991 | .0419/.0583/.0939 | .0324/.0814/.1071 | .0285/.0956/.1168 | .0477/.0940/.1300 | .0440/.1004/.1315 |

Table 2. Realised frequency, mean predicted probability and integrated calibration index, gradient-boosted hazard. Cells marked n.a. have too few events for a stable index.

The contrast with Table 1 is the paper's central result. In the COVID-19 regime the pooled statistic reads 0.0496 while the forbearance-exit transition carries an index of 0.7958, larger by a factor of sixteen. The mechanism is arithmetic rather than subtle. A pooled statistic weights each transition by its frequency, the overwhelming majority of loan-months are loans that were current and remained current or slipped to early delinquency, and the current-to-early-delinquency transition is precisely the one that never breaks: its index stays between 0.0043 and 0.0058 in every regime, including the crisis. The pooled reliability of a multistate model is therefore, to a very good approximation, the reliability of its most frequent transition, and that transition is the one least disturbed by a regime change. The transitions that determine loss, cure and forbearance behaviour are simultaneously the rarest and the worst calibrated.

### 5.3 The forbearance failure is the state changing meaning, not borrowers changing behaviour

The forbearance-exit collapse in Table 2 invites an immediate behavioural reading, that borrowers stopped leaving forbearance. Before adopting it we decompose the state by the trigger that placed each loan-month in it, because the mix of triggers is not constant across regimes. Table 3 gives the composition and Table 4 the exit rate by source.

| regime | modification flag | borrower assistance | payment deferral | total |
|---|---:|---:|---:|---:|
| calm control | 87 | 0 | 0 | 87 |
| gfc | 2,892 | 0 | 0 | 2,892 |
| post-gfc | 7,411 | 30,367 | 455 | 38,094 |
| covid | 706 | 119,197 | 6,821 | 123,813 |
| rate shock | 1,394 | 22,159 | 1,787 | 25,086 |
| post | 424 | 6,197 | 504 | 7,113 |

Table 3. Composition of the forbearance or modification state, loan-months by trigger.

| source | calm control | gfc | post-gfc | covid | rate shock | post |
|---|---:|---:|---:|---:|---:|---:|
| modification flag | 0.759 | 0.787 | 0.852 | 0.846 | 0.869 | 0.866 |
| borrower assistance | n.a. | n.a. | 0.122 | 0.064 | 0.054 | 0.053 |
| payment deferral | n.a. | n.a. | 0.659 | 0.774 | 0.815 | 0.845 |
| pooled | 0.759 | 0.787 | 0.269 | 0.095 | 0.147 | 0.157 |

Table 4. Realised exit-to-current rate from the forbearance or modification state, by trigger source.

No source collapses. The modification sub-state is stable and mildly rising across every regime, from 0.787 in the financial crisis on 2,892 loan-months to 0.869 in the rate shock on 1,394. The deferral sub-state is likewise stable and rising, from 0.659 to 0.845. Only the assistance sub-state declines, and it declines modestly, from 0.122 to 0.054. The pooled rate nevertheless falls from 0.787 to 0.095 because the composition of the state inverts: it is essentially all modification in the calm era and the crisis, and 96 per cent borrower assistance in the pandemic.

The behavioural reading is therefore not supported. What changed is what the state denotes. A permanent modification, after which the loan is contractually current, and a pandemic-era payment suspension designed to run for many months, are different economic objects that a single flag-driven label pools. A model calibrated when the label predominantly meant the first and applied when it predominantly means the second is miscalibrated by construction, and no recalibration of the pooled state repairs the conflation, because the pooled state is not a stable object to recalibrate. The sub-states must be modelled separately.

This failure is invisible twice over. It is invisible to the pooled statistic of Table 1, and it is also invisible to the transition-specific audit of Table 2 taken alone, which would have supported a confident and incorrect behavioural claim. Only decomposing the state exposes it. We regard this as the strongest practical lesson of the paper: a reliability audit must interrogate not merely whether a predicted probability matches a realised frequency, but whether the event being predicted is still the same event.

### 5.4 A transition absent from the calibration regime, which recalibration cannot repair

The transition from serious delinquency into forbearance has a realised frequency of 0.0002 in the calm era, where the calm-fitted model predicts 0.0000, correctly for the world it was fitted in. It then rises to 0.0221 post-crisis, 0.1875 in the pandemic, 0.1542 in the rate shock and 0.2036 afterwards. The pathway is a policy creation, crisis-era modification programmes followed by statutory pandemic forbearance. Because the calm model assigns it a structural zero, its calibration index simply equals the realised rate, and no monotone recalibration of a probability the model sets to zero can recover it. This is a state-space break rather than parameter drift, and unlike the result of Section 5.3 it is robust to any sub-state definition, since the pathway is absent from calm training data however the destination is defined. The mirror transition behaves the same way: forbearance to serious delinquency rises from 0.0115 to 0.1195 against predictions near 0.0015, so loans in assistance increasingly roll into serious delinquency rather than curing.

### 5.5 The direction of the error flips across transitions within the same regime

Foreclosure is under-predicted in the model's own era, with a realised 0.0399 against 0.0119 predicted in the calm control and 0.0294 against 0.0098 in the crisis, and over-predicted afterwards, 0.0057 against 0.0184 in the pandemic and 0.0090 against 0.0188 in the rate shock, as moratoria and lengthened timelines suppressed completions. Cure from serious delinquency is over-predicted off-regime throughout, 0.0285 to 0.0477 realised against 0.0940 to 0.1004 predicted. A single scalar or single monotone adjustment therefore cannot repair the model, because within one regime its errors point in opposite directions on different transitions. All three families reproduce this pattern, which locates the failure in the data-generating regime rather than in an estimator.

### 5.6 Regional dependence is measurable but not exploitable

The population-weighted standard deviation of per-state calibration residuals is 0.0005 to 0.0012 for the early-delinquency transition and 0.0131 to 0.0173 for foreclosure. For early delinquency this dispersion is smaller than the population-level bias and the extreme units are small territories, so geography is calibration noise. For foreclosure the dispersion is genuine and comparable to the population bias, with the largest residuals in large foreclosure markets.

Whether that dispersion is usable is settled by an A/B test. Adding a property-state indicator to the gradient-boosted model under the identical training rule changes the out-of-regime index by between -0.0007 and -0.0013 for early delinquency, a negligible improvement, and by between +0.113 and +0.161 for foreclosure, making that transition three to six times worse calibrated as the index rises from the 0.024 to 0.051 range to the 0.141 to 0.202 range. The foreclosure cell carries only 73 to 7,894 events spread across 54 states, so per-state effects overfit. Regional dependence is real and measurable, but naive regional controls degrade the thin high-severity transition out-of-regime, which is why this paper treats geography as a controlled component rather than as a contribution.

### 5.7 Aggregate portfolio loss conceals the calibration failure by cancellation

Table 5 sets the realised credit-event loss rate against the loss implied by each model's predicted credit-event hazard and a calm-era severity anchor of 0.2201 estimated from 802 calm credit events.

| regime | at-risk loans | realised rate | predicted rate | ratio | realised severity |
|---|---:|---:|---:|---:|---:|
| calm (in-sample) | 247,085 | 0.00037 | 0.00364 | 9.96 | 0.163 |
| gfc | 249,136 | 0.00517 | 0.00504 | 0.98 | 0.422 |
| post-gfc | 451,732 | 0.00639 | 0.00861 | 1.35 | 0.442 |
| covid | 269,412 | 0.00007 | 0.00773 | 105.4 | 0.253 |
| rate shock | 250,717 | 0.00013 | 0.00627 | 48.1 | 0.290 |
| post | 233,918 | 0.00001 | 0.00209 | 413.8 | 0.067 |

Table 5. Realised against predicted portfolio credit-event loss rate, gradient-boosted hazard.

The crisis row is the instructive one. Aggregate predicted loss in the financial crisis is within 2 per cent of realised, which reads as a model that came through the crisis intact. It did not. The frequency channel over-predicts credit events by roughly a factor of two, while the calm severity anchor under-states realised crisis severity by roughly the same factor, 0.422 realised against 0.2201 assumed, and the two errors cancel. An aggregate loss check would have certified this model in the one episode it most needed to be questioned. In the modern regimes nothing cancels and the over-prediction runs to one and two orders of magnitude, because moratoria and forbearance broke the mapping from serious delinquency to a completed loss. We report those multiples as orders of magnitude rather than point estimates, for reasons set out in Section 5.8.

### 5.8 Limits of these results

Six limits bound the claims. First, modern-regime credit events are thin, with 122 events in the pandemic, 214 in the rate shock and 73 afterwards in the foreclosure evaluation, so the direction of the loss over-prediction is robust across all three families but the exact multiples are not. Second, loss realisation is right-censored for recent vintages, since a recent loan that will eventually produce a loss has not yet done so, which contributes to the small realised rates in the last three rows of Table 5 independently of any policy effect; the crisis and post-crisis rows, which are fully matured, carry the weight of the cancellation argument. Third, the calm ratio of 9.96 in Table 5 is partly in-sample and is inflated by a family-specific over-weighting of the near-zero direct current-to-credit-event hazard summed over long at-risk histories, which is why all three families are reported. Fourth, the calm-control forbearance cells are thin at 87 loan-months, because active assistance is rare before 2007, so the crisis row is used as the early comparison throughout Section 5.3. Fifth, the neural family is capped at 40 iterations and did not fully converge; it is reported for agreement of pattern across families rather than as a tuned benchmark. Sixth, the panel samples 8,000 loans per origination quarter under a quarter-dependent seed, and although the rule reproduces byte-identically, point estimates on a full licensed download could differ from these figures.

A defect in our own state definition, found and corrected during this work, is reported in Appendix A, because it materially changed the results and because the way it was found is part of the paper's argument.

## 6. Discussion

The practical implication is narrow and actionable. A multistate credit model should not be validated by a pooled calibration statistic, because that statistic is a frequency-weighted average dominated by the transition least sensitive to the conditions the validation exists to probe. Section 5.2 quantifies the gap at a factor of sixteen in the pandemic. Validation should be conducted transition by transition, with the rare transitions that drive loss and cure reported separately and with interval estimates, and a supervisor reviewing a multistate model has a concrete question to ask: not what the calibration error is, but what it is on the transition into foreclosure and on the transition out of forbearance.

The deeper implication concerns what a state means. The result of Section 5.3 is not that a model degraded, but that a label ceased to denote a stable object while the model continued to treat it as one. The forbearance state of 2021 and the modification state of 2005 share a field in a data dictionary and very little else, and pooling them produced an apparent behavioural collapse that survives neither decomposition nor interpretation. This is a species of failure that no amount of recalibration addresses, because recalibration presumes the target is fixed. It is also a failure that the current supervisory vocabulary handles poorly: model risk frameworks ask whether a model still fits, and rarely whether the administrative categories it consumes still mean what they meant at fitting time. The mortgage case is unlikely to be unique, since any prediction target defined by an administrative flag inherits the flag's institutional history.

The results also caution against the reflex of adding structure to fix an out-of-regime failure. Regional dependence is genuinely present in the foreclosure residuals, and adding it made calibration substantially worse on precisely that transition, because the cell is thin and per-state effects overfit. When the failure is temporal, spatial richness is not a remedy for it.

Finally, the cancellation in Table 5 is a warning about aggregate validation generally. A portfolio-loss check certified the crisis-era model to within 2 per cent while both of its components were wrong by roughly a factor of two in opposing directions. Aggregates are where errors go to hide, and a validation regime built on them will be most reassuring exactly when it is least informative.

Two limits of interpretation should be stated plainly. This is a measurement exercise, not an identification exercise: we do not claim to estimate the causal effect of forbearance policy on borrower behaviour, and Section 5.3 is deliberately framed as a statement about what the data record rather than about why borrowers acted as they did. And the setting is the United States agency market through a particular set of policy episodes; the specific magnitudes are not portable, though the validation lesson is.

## 7. Conclusion

A mortgage model calibrated before 2007 and applied through the financial crisis, the pandemic and the rate shock passes a pooled calibration check in every regime, with an error never exceeding 0.05. The same model, on the same rows, is miscalibrated by up to 0.80 on the transition out of forbearance, assigns a structural zero to a transition into forbearance that later accounts for a fifth of the movements out of serious delinquency, and reverses the sign of its foreclosure error across 2010. The pooled check passes because it is dominated by the one transition that never breaks.

Decomposing the forbearance state further shows that its apparent behavioural collapse is a change in what the state denotes rather than in how borrowers behave: no trigger source collapses, while the composition inverts from wholly modification-driven to almost wholly assistance-driven. Calibration failure carries into portfolio loss, where aggregate crisis-era loss matches realised within 2 per cent only because a twofold over-prediction of frequency cancels a twofold under-estimate of severity.

We release the build recipe for the multistate panel so that these checks can be reproduced and extended on a reader's own licensed download. The recommendation for practice is to audit calibration transition by transition, to report the rare transitions separately with intervals, and to test periodically whether the administrative categories a model consumes still denote what they denoted when it was fitted.

## Appendix A. A defect in the state definition, and how it was found

The pre-specified attack on Section 5.3 returned an exit rate of exactly 0.000 for the deferral sub-state in every regime. Because an exact zero across six regimes is more consistent with a definitional artefact than with behaviour, the number was attacked directly, and the defect proved to be in our own state rule rather than in the data or the models.

The state was entered when the payment-deferral flag took the value Y or P. The value P denotes a deferral granted in a prior period, exactly as the modification flag's P does, which the rule already excluded, and it is near-permanent once set. On the 2020 second-quarter performance file, P outnumbers Y by 290,198 to 10,100 loan-months, the flag clears for only 5.7 per cent of flagged loans, and 87.5 per cent of loan-months after the flag is first set carry a delinquency status of zero, meaning the servicer records the loan as current while the rule recorded it as in forbearance. The rule therefore trapped performing loans in the state and manufactured the zero exit rate. Because deferral-triggered months were 89 per cent of the modern state under the faulty rule, it also inflated the pooled collapse: the rate-shock pooled exit rate was 0.011 under the faulty rule against 0.147 once corrected.

The rule was narrowed to admit only a current-period Y, matching the treatment of the modification flag. On the same quarter, forbearance loan-months fall from 3,653 to 1,347, of which 2,028 are reclassified as current, and the deferral sub-state's exit rate becomes 0.659 to 0.845, in line with the modification sub-state rather than absorbing. The full panel was rebuilt and every analysis re-run; no number from the earlier panels survives into this paper. The diagnostic script is released with the code.

We report this because the correction changed a headline number and because the sequence is the paper's own argument applied to itself: a pre-specified decomposition, run against a result we expected to confirm, produced an implausible value, and attacking that value rather than explaining it revealed a defect that a plausible-looking aggregate had concealed.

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
