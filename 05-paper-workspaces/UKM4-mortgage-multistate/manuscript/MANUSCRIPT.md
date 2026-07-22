# What a Multistate Mortgage Model Can Learn from Public Loan-Level Data, and What It Cannot: Instrument Change, Degenerate Support and Absent Discrimination

Target journal: International Journal of Forecasting
Manuscript type: Research paper (forecasting data, evaluation and diagnostics)
Status: G5 draft, reframed after an adversarial red team overturned an earlier headline. Every empirical number reproduces from results/calibration_by_regime.json, results/reframe_tables.json, results/composition_attack.json and results/spatial_loss.json (SEED=0) on the public Freddie Mac Single-Family Loan-Level Dataset 1999 to 2025. The framing this paper replaces, and the reasons it failed, are reported in Appendix B rather than discarded.

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

Multistate models of mortgage performance are increasingly estimated on the public Freddie Mac Single-Family Loan-Level Dataset and evaluated out-of-time across the financial crisis, the pandemic and the 2022 rate shock. This paper asks what such an exercise can actually establish on that data, and answers with four properties of the panel that bound the inference and that standard evaluation designs do not surface. First, the fields that define the forbearance and modification state are not populated for most of the window: the borrower-assistance code records zero loan-months from 1999 through 2013 and first appears in 2014, and the payment-deferral flag first appears in 2016, so any claim about the composition of that state spanning the crisis is partly a statement about when the data began recording it. Second, the state's support is degenerate in the calibration era: forbearance spells last exactly one month in 100 per cent of calm-era and crisis-era person-months, and only from 2011 does the state become multi-month, so evaluating a calm-calibrated model on pandemic spells of up to 25 months is extrapolation beyond covariate support rather than calibration drift. Third, discrimination is absent exactly where the economics matters: the gradient-boosted hazard attains an area under the curve of 0.491 to 0.498 on the transition into a credit event, 0.500 on the transition into forbearance and 0.509 to 0.524 on cure, so calibration statistics on those cells describe the drift of an essentially constant score; the linear hazard retains more ranking on foreclosure (0.582 to 0.626) than the flexible one. Fourth, transition-specific calibration already fails in a held-out in-distribution control, and on the foreclosure transition it improves out of regime, so the deterioration such designs report is smaller than it appears and sometimes has the opposite sign. What the panel does support is robust: the high-volume transition from current to early delinquency discriminates at 0.745 to 0.843 and its calibration index moves by at most 0.0008 across every regime. We give the diagnostics as a reusable protocol, release the panel build recipe, and report in an appendix a defect in our own state definition, and an entire abandoned headline, that these diagnostics caught.

## 1. Introduction

The public Freddie Mac Single-Family Loan-Level Dataset has become a standard testbed for mortgage risk modelling, and a recent literature estimates multistate or competing-risk models on it and evaluates them out-of-time across the crises of the last two decades. The appeal is obvious. The data are free, the panel is long, the loan-months number in the tens of millions, and the window spans three episodes, the financial crisis, the COVID-19 pandemic and the 2022 to 2024 rate shock, that appear purpose-built for studying model reliability under changing conditions.

This paper is about what that exercise can and cannot establish. It began as a conventional contribution to the same literature. We built a leakage-free multistate panel, fitted three families of discrete-time hazard model on a calm pre-2007 era, evaluated them out-of-time transition by transition across the later regimes, and found what looked like a clean and publishable result: pooled calibration passed in every regime while the transition out of forbearance was miscalibrated by an order of magnitude more. A pre-specified adversarial check on that result, followed by an external red team, dismantled it. The forbearance finding was not a regime-change phenomenon. It was the joint product of a data field that did not exist for most of the window, a calibration era in which the relevant state had no variation at all, and a model with no discriminative power on the transition in question.

Rather than discard that work, we report the diagnostics that overturned it, because they generalise beyond our own error. Three of the four constraints below are properties of the dataset rather than of our design, and they apply to any multistate model estimated on this panel across this window. They are cheap to check, they are not currently reported, and each of them can convert an apparent economic finding into an artefact.

The contribution is therefore diagnostic rather than substantive. We do not offer a better mortgage model. We offer four checks that bound what the standard exercise can support, evidence that each check bites on real results including our own, a statement of what the panel does robustly support, and a reusable protocol. We also state plainly what we abandoned and why, in the belief that the negative result is more useful to this literature at this moment than another out-of-time calibration table would be.

Section 2 positions the work. Section 3 describes the panel and Section 4 the models and diagnostics. Section 5 gives the four constraints and the positive result. Section 6 draws the implications for practice. Appendix A reports a defect in our own state definition, and Appendix B the abandoned headline.

## 2. Related work and position

The econometrics of mortgage termination as competing risks is mature, from the canonical treatment of prepayment and default as dependent risks with unobserved heterogeneity[1], through the proportional-hazard antecedents[2] and richer heterogeneity[3], to default modelled as an episode with cure and foreclosure resolutions[4] and the post-crisis literature on modification and redefault[5]. Dynamic multistate delinquency models with recurrent events are established in this journal[6] and in operational research[7]. Machine-learning survival and competing-risk models are likewise established, including deep multi-period transition models on very large proprietary panels[8] and deep survival comparisons on mortgage competing risks[9]. Most closely, recent work combines tree-boosting with spatio-temporal frailty on the public Freddie data with out-of-time evaluation and portfolio loss[10], and a semi-structured multistate delinquency model on the same data reports transition-conditional calibration[11]. Our calibration measures follow the competing-risk adaptation of the integrated calibration index from biostatistics[12].

Our position with respect to this literature is unusual and should be stated precisely. We do not claim a better estimator, and we do not claim that these papers are wrong. We claim that three properties of the shared dataset constrain what any of them can establish about the crisis window, that those properties are not reported in the designs we are aware of, and that we can demonstrate each one biting. The field-availability constraint of Section 5.1 applies directly to any design that uses the borrower-assistance or payment-deferral fields to define a state across the financial crisis. The support constraint of Section 5.2 applies to any out-of-time evaluation of a state whose calibration-era sojourn distribution is degenerate. The discrimination constraint of Section 5.3 applies to any paper reporting calibration on rare transitions without reporting whether the underlying score ranks at all. The in-distribution benchmark of Section 5.4 applies to any design that attributes conditional miscalibration to a regime change without measuring the same quantity in-distribution first.

This is a measurement and evaluation contribution in the tradition of work that asks what a widely used dataset can bear, and it is deliberately framed as such. The organising observation that an aggregate reliability statistic can pass while a conditional one fails is definitional in the calibration-refinement decomposition of forecast verification and we make no novelty claim on it; our claims are empirical and specific to this panel.

## 3. Data

The Freddie Mac Single-Family Loan-Level Dataset is a public release covering fixed-rate single-family mortgages acquired by Freddie Mac, comprising an origination file and a monthly performance file that records, per loan-month, the delinquency status, any zero-balance termination code, a modification flag, a borrower-assistance status code, a payment-deferral flag, the current unpaid balance and, on disposition, loss fields. We use the full history from 1999Q1 to 2025Q3, 107 origination quarters. The licence prohibits redistribution of rows, so we release code that rebuilds the panel from a reader's own licensed download and publish no rows.

For each loan-month we derive one of seven states. Six are substantive: current, early delinquency (one to two payments past due), serious delinquency (three or more, including real-estate-owned acquisition), forbearance or modification, prepayment (absorbing) and credit event (absorbing, comprising the third-party sale, short sale and real-estate-owned zero-balance codes). A seventh, other exit, collects the remaining zero-balance codes and is treated as censoring. The forbearance or modification state is entered when the modification flag is set in the current period, when the borrower-assistance code indicates forbearance, a repayment plan or a trial modification, or when the payment-deferral flag is set in the current period. Flags denoting an action in a prior period do not place a loan in the state; the reason this matters, and a defect in our first implementation of it, are reported in Appendix A.

The panel samples 8,000 loans per origination quarter under a seed depending only on the quarter, so the sample for any quarter is identical under any subset or reordering of the run, and contains 45,643,356 monthly transition rows. Each row records the state at month t, the state at t+1, the duration already spent in the current state, the loan age, the calendar month and the origination covariates, tagged with the calendar regime of the destination month. Rows whose destination is the censoring state are excluded from fitting and evaluation, an assumption we return to in Section 6. No forward-looking information enters the features: covariates are origination-time and the within-life features are the current state, its duration and the loan age, all known at t. Terminal and loss fields never enter the transition features.

Regime windows are fixed ex ante to mirror the named episodes: a calm era through 2006, the financial crisis 2007 to 2010, a post-crisis period 2011 to 2019, the pandemic from March 2020 through 2021, the rate shock 2022 to 2024 and a short tail from 2025. Freddie Mac publishes no regime label; the windows are an analyst choice, fixed and documented rather than claimed uniquely correct. The calm era is the calibration era and one fifth of calm loans, selected by a hash of the loan identifier, are held out as an in-distribution control that is used as the benchmark throughout Section 5.

A note on sampling weights. Quarterly acquisition volumes vary by an order of magnitude across the window, so equalising quarters at 8,000 loans is a weighting decision and not merely a variance-reduction device: it re-weights the within-regime time composition relative to the population. Our claims are about the structure of the panel, which is unaffected, but any level estimate here would need inverse-inclusion weights to be read as a population quantity, and we flag this where it matters.

## 4. Models and diagnostics

### 4.1 Out-of-time design and the three families

Let $S_t \in \{0,\dots,5\}$ index current, early delinquency, serious delinquency, forbearance or modification, prepayment and credit event, the last two absorbing. For a loan in state $j$ at month $t$ with covariates $x_t$ the discrete-time transition hazard is

$$p_{jk}(x_t) \;=\; \Pr\!\left(S_{t+1}=k \mid S_t=j,\, x_t\right), \qquad \sum_{k} p_{jk}(x_t) = 1,$$

with $x_t$ collecting the origination covariates, an indicator of the current state, the duration already spent in it and the loan age. Three families estimate this: a multinomial logistic hazard,

$$p_{jk}(x_t) \;=\; \frac{\exp\!\left(\beta_k^{\top} x_t\right)}{\sum_{m} \exp\!\left(\beta_m^{\top} x_t\right)},$$

a gradient-boosted hazard and a small multilayer-perceptron hazard. All three consume an identical design matrix, which is a limitation we state rather than a strength: agreement across them is evidence that a result does not depend on functional form, and is not evidence that it does not depend on the covariate set, since the covariate set is shared. All fitting and calibration use only transitions whose destination month falls in the calm era, and no later-regime row enters training. The dominant current-to-current training cell is downsampled at a keep rate $\kappa = 0.08$ with the compensating weight

$$w_i \;=\; \begin{cases} \kappa^{-1}, & (j,k) = (\text{current},\,\text{current}),\\[2pt] 1, & \text{otherwise,} \end{cases}$$

applied directly for the two weight-capable families and as an equivalent prior correction, renormalised, for the neural family. All randomness is governed by a fixed seed.

### 4.2 Calibration, discrimination and the in-distribution benchmark

For each family, regime and transition we compute the realised frequency, the mean predicted probability, a Wilson 95 per cent interval, the expected calibration error over quantile bins and the integrated calibration index. Writing $p_i$ for the predicted probability of the transition of interest and $y_i \in \{0,1\}$ for whether it was realised,

$$\mathrm{ECE} \;=\; \sum_{m=1}^{M} \frac{|B_m|}{n} \left| \, \overline{y}(B_m) - \overline{p}(B_m) \, \right|, \qquad \mathrm{ICI} \;=\; \frac{1}{n} \sum_{i=1}^{n} \left| \, \hat{g}(p_i) - p_i \, \right|,$$

where $\hat{g}$ is an isotonic regression of $y$ on $p$[12]. Two reporting rules follow from the diagnostics of Section 5 and are applied throughout. First, every calibration figure is accompanied by the area under the curve on the same cell, because a calibration statistic on a score that does not rank is a statement about a constant. Second, every out-of-regime figure is accompanied by its difference from the same quantity in the held-out in-distribution control, because the quantity of interest is deterioration, not level.

Calibration statistics are computed on a uniform random subsample of each cell, obtained by an adaptive Bernoulli scheme in one streaming pass: rows are retained with probability $r$, initially one, and whenever a cell's buffer exceeds a cap the retained rows are randomly halved and $r$ halves. Our first implementation instead filled each buffer first-come, which, because the panel is stored in origination-quarter order, silently measured the high-volume cells on the oldest vintages alone; the realised sampling rate is now recorded per cell in the released output.

### 4.3 The four structural diagnostics

Alongside the model evaluation we compute four properties of the panel itself, none of which requires a model. Field availability: the count of loan-months in which each trigger of a composite state is populated, by calendar year. Support: the sojourn-time distribution of each origin state by regime, in particular whether the calibration era exhibits any variation in duration. Training-cell size: the number of calibration-era person-months available for each origin state. In-distribution reference: the same calibration statistic computed in a held-out control drawn from the calibration era itself.

## 5. Results

### 5.1 The fields that define the state are not populated for most of the window

Table 1 counts forbearance and modification loan-months by the trigger that placed them in the state, by calendar year.

| calendar years | modification flag | borrower assistance | payment deferral |
|---|---:|---:|---:|
| 1999 to 2007 | present throughout (5 to 104 per year) | 0 | 0 |
| 2008 to 2013 | 332 to 1,986 per year | 0 | 0 |
| 2014 | 937 | 5,362 | 0 |
| 2015 | 736 | 5,652 | 0 |
| 2016 | 558 | 4,125 | 31 |
| 2020 | 285 | 72,562 | 3,207 |
| 2021 | 388 | 45,499 | 3,482 |
| 2022 to 2025 | 350 to 782 per year | 5,512 to 10,620 | 447 to 992 |

Table 1. Loan-months in the forbearance or modification state by trigger and calendar year. The borrower-assistance code first appears in 2014 and the payment-deferral flag in 2016.

The borrower-assistance code records exactly zero loan-months in every year from 1999 through 2013, and the payment-deferral flag zero through 2015. This is a property of the data release, not of the mortgage market: servicers operated forbearance and repayment plans throughout the financial crisis, but this dataset did not carry fields recording them until 2014 and 2016 respectively.

The consequence for the literature is direct. Any statement about the composition of this state that spans the financial crisis is, in substantial part, a statement about when the data began recording its components. In our own first analysis this produced an apparently striking finding, that the state inverted from wholly modification-driven in the calm era to 96 per cent assistance-driven in the pandemic, which we were prepared to interpret as the label denoting a different economic object over time. The interpretation is not available: the assistance component could not have appeared before 2014 whatever servicers were doing. The same defect undermines any reading of the transition into this state as a newly created pathway, since its principal trigger is a field that did not exist. Section 5.2 shows the two constraints are not independent.

### 5.2 The calibration era has no variation in the state's duration

Table 2 gives the sojourn-time distribution of each origin state, by regime.

| state | regime | n | max duration | mean | share lasting exactly one month |
|---|---|---:|---:|---:|---:|
| current | calm control | 1,262,559 | 94 | 18.29 | 0.046 |
| current | covid | 4,150,850 | 276 | 52.07 | 0.022 |
| early delinquency | calm control | 18,454 | 47 | 2.81 | 0.511 |
| early delinquency | covid | 36,159 | 98 | 3.49 | 0.536 |
| serious delinquency | calm control | 4,499 | 52 | 6.81 | 0.210 |
| serious delinquency | covid | 21,398 | 138 | 10.25 | 0.266 |
| forbearance or modification | calm control | 87 | 1 | 1.00 | 1.000 |
| forbearance or modification | gfc | 2,896 | 1 | 1.00 | 1.000 |
| forbearance or modification | post-gfc | 38,151 | 28 | 2.58 | 0.423 |
| forbearance or modification | covid | 123,904 | 25 | 5.89 | 0.159 |
| forbearance or modification | rate shock | 25,108 | 46 | 4.32 | 0.270 |

Table 2. Duration-in-state support by origin state and regime. The forbearance state has no duration variation whatever before 2011.

In the calibration era, and throughout the financial crisis, every single forbearance or modification person-month has a duration of exactly one month: 87 observations in the control and 2,896 in the crisis, with a maximum duration of one in both. The state only acquires multi-month spells from 2011, reaching a mean of 5.89 and a maximum of 25 in the pandemic. A model calibrated on this era has therefore never observed a forbearance spell that persists, and duration in state, one of its three within-life features, is a constant on that cell in training.

This is the decisive constraint on out-of-time evaluation of the state, and it compounds the first: the state becomes multi-month at almost exactly the point the assistance field begins to be populated, so the change in its measured dynamics and the change in the recording instrument are not separable in this data. Evaluating a calm-calibrated model on pandemic forbearance is extrapolation to a region of covariate space with no training support, and any calibration statistic computed there measures that extrapolation. Table 3 puts the cell size beside it: 280 calm-era person-months in the forbearance state are available to training, against 5,019,324 for current, 73,144 for early delinquency and 17,822 for serious delinquency, a spread of four orders of magnitude that no conventional reporting surfaces.

| origin state | calm-era training person-months |
|---|---:|
| current | 5,019,324 |
| early delinquency | 73,144 |
| serious delinquency | 17,822 |
| forbearance or modification | 280 |

Table 3. Calibration-era training cell sizes by origin state.

### 5.3 Discrimination is absent exactly where the economics matters

Table 4 reports the area under the curve alongside the calibration index for the gradient-boosted and multinomial families.

| transition | family | calm control | gfc | post-gfc | covid | rate shock |
|---|---|---:|---:|---:|---:|---:|
| current to early delinquency | boosted | 0.780 | 0.804 | 0.807 | 0.745 | 0.762 |
| current to early delinquency | multinomial | n.a. | 0.829 | 0.843 | 0.787 | 0.813 |
| early delinquency to serious | boosted | n.a. | 0.754 | 0.734 | 0.759 | 0.757 |
| early delinquency to cure | boosted | n.a. | 0.699 | 0.725 | 0.715 | 0.724 |
| serious to credit event | boosted | 0.493 | 0.496 | 0.498 | 0.491 | 0.493 |
| serious to credit event | multinomial | n.a. | 0.589 | 0.582 | 0.586 | 0.598 |
| serious to cure | boosted | 0.518 | 0.509 | 0.511 | 0.518 | 0.515 |
| serious to forbearance | boosted | n.a. | n.a. | 0.500 | 0.500 | 0.500 |
| forbearance to current | boosted | 0.658 | 0.530 | 0.448 | 0.499 | 0.483 |

Table 4. Area under the curve by transition, family and regime.

The pattern is stark and it partitions the state space. Transitions originating in the current and early-delinquency states discriminate: 0.745 to 0.843 for current to early delinquency and around 0.70 to 0.76 for the transitions out of early delinquency. Transitions originating in serious delinquency or forbearance do not: the boosted model attains 0.491 to 0.498 on the transition to a credit event, exactly 0.500 on the transition into forbearance, 0.509 to 0.524 on cure from serious delinquency and 0.448 to 0.530 on the exit from forbearance, the last of which is below chance in two regimes.

Two implications follow. The first is interpretive: a calibration statistic computed on a score with no ranking power is not a statement about a risk model, it is a statement about the drift of a near-constant. Reporting the integrated calibration index on the credit-event transition without reporting that the underlying score is at chance invites a reader to infer a degraded risk model where none was ever estimated. The second is about flexibility: on the credit-event transition the linear hazard retains real ranking (0.582 to 0.626) while the boosted model has none (0.491 to 0.498). Flexibility purchased nothing on the rare, economically central transitions and cost the ranking the linear specification had. Origination-time covariates plus state, duration and age simply do not carry information about which seriously delinquent loans complete a foreclosure; that information lives in variables this panel does not contain, such as current mark-to-market equity, local house prices and servicer behaviour.

### 5.4 Conditional calibration already fails in-distribution, and sometimes improves out of regime

Table 5 reports the calibration index in the held-out in-distribution control and its change in each later regime, for the boosted family.

| transition | calm control index | gfc | post-gfc | covid | rate shock |
|---|---:|---:|---:|---:|---:|
| current to early delinquency | 0.0043 | +0.0001 | +0.0003 | +0.0003 | -0.0000 |
| early delinquency to cure | 0.0796 | +0.0298 | +0.0185 | +0.0424 | +0.0300 |
| early delinquency to serious | 0.0260 | +0.0285 | +0.0171 | +0.0121 | +0.0168 |
| serious to cure | 0.0991 | -0.0052 | +0.0080 | +0.0177 | +0.0309 |
| serious to credit event | 0.0508 | -0.0122 | -0.0105 | -0.0269 | -0.0234 |

Table 5. Calibration index in the in-distribution control and its change by regime, boosted family.

Two readings are foreclosed by this table. The rare transitions are already substantially miscalibrated inside the calibration era itself: 0.0796 for cure from early delinquency and 0.0991 for cure from serious delinquency, in a held-out sample drawn from the same period as training. Attributing miscalibration of that magnitude to a subsequent regime change requires the comparison this table makes and that our own first draft omitted. And on the credit-event transition the change is negative in every regime, by 0.011 to 0.027: calibration on the transition that matters most for loss is better out of regime than in it. Whatever is happening on that cell, it is not a crisis-induced degradation.

The exceptions are as instructive as the rule. The high-volume current-to-early-delinquency transition moves by at most 0.0008 in any regime, and the transitions out of early delinquency deteriorate modestly and consistently, by 0.012 to 0.042. Where the model discriminates, its calibration behaves sensibly and its deterioration is measurable; where it does not discriminate, the calibration statistic is not measuring what its name suggests.

### 5.5 What the panel does support

The positive result is narrow and solid. The transition from current to early delinquency is estimated on 5,019,324 calibration-era person-months, discriminates at 0.745 to 0.843 in every regime and for both the linear and boosted families, and its calibration index changes by at most 0.0008 between the in-distribution control and any later regime, including the financial crisis and the pandemic. On this transition the standard exercise works: a model fitted before 2007 on origination covariates remains both discriminating and well calibrated for early-delinquency forecasting through two crises and a rate shock, which is a genuinely useful and, to our knowledge, not previously documented stability result on this panel. The transitions out of early delinquency are weaker but usable, discriminating around 0.70 to 0.76 with deterioration of 0.012 to 0.042.

The negative result is equally clear and is the more consequential for the literature. For every transition originating in serious delinquency or forbearance, at least one of the four constraints binds: the defining fields are absent for most of the window, the calibration-era support is degenerate, the score does not rank, or the in-distribution benchmark shows the failure predates any regime change. On this data, with these covariates, out-of-time calibration statistics for those transitions should not be interpreted as evidence about model reliability under regime change.

### 5.6 Regional dependence is measurable but not exploitable

For completeness we report a secondary arm that is unaffected by the above. The population-weighted standard deviation of per-state calibration residuals is 0.0005 to 0.0012 for the early-delinquency transition and 0.0131 to 0.0173 for the credit-event transition. Adding a property-state indicator to the boosted model under the identical training rule changes the out-of-regime index by between -0.0007 and -0.0013 on the former, a negligible improvement, and worsens the latter by a factor of roughly four to seven (index rising from the 0.024 to 0.040 range out of regime to the 0.141 to 0.202 range), because the cell carries only 73 to 7,894 events across 54 states. Regional dependence is present in the residuals and is not usable; naive regional controls degrade the thin high-severity transition. This is consistent with Section 5.3: adding structure does not repair a transition on which the score does not rank.

### 5.7 Limits

Five limits bound these claims. The four diagnostics are properties of this dataset and this window, and while the diagnostic protocol generalises, the specific dates and magnitudes do not. All three families share one design matrix, so their agreement bounds functional-form dependence only, and a specification with time-varying covariates such as current loan-to-value or a refinancing incentive might discriminate on the transitions where ours do not; establishing that is the obvious next step and would strengthen rather than contradict Section 5.3, since it would locate the missing information. The panel equalises origination quarters at 8,000 loans, which re-weights the within-regime time composition, so level estimates would require inverse-inclusion weights. Other exit is treated as independent censoring although its components, note sales and repurchases, are plausibly selected on credit quality; we report its volume in the released output and flag the assumption rather than defend it. Finally, the evaluation freezes a single model at 2006, which isolates the diagnostics cleanly but does not describe models as they are maintained in practice, where periodic refitting would absorb some of what we measure.

## 6. Implications for practice

The four diagnostics are cheap, and we suggest they precede rather than follow model evaluation on panel data of this kind.

Check field availability before defining a state. A composite state assembled from administrative flags inherits each flag's recording history, and a flag that begins mid-window will manufacture an apparent structural change at that point. The check is a count by calendar year and costs one pass over the data. Its absence is what made our own abandoned finding look like economics.

Check support before claiming drift. If a state's sojourn distribution is degenerate in the calibration era, as forbearance is here with every spell lasting exactly one month, then out-of-time evaluation of that state is extrapolation and should be labelled as such. The check is a duration histogram by regime.

Report discrimination beside calibration, always. A well-calibrated score with an area under the curve of 0.500 is a well-calibrated constant, and presenting its calibration drift as a finding about a risk model is misleading even when every number is correct. This is the cheapest of the four checks and the one whose omission is hardest to detect downstream, because the calibration numbers look entirely reasonable.

Benchmark against an in-distribution control. Conditional calibration on rare transitions frequently fails inside the calibration era itself. Without a held-out control from that era, in-distribution failure is silently attributed to whatever regime change the design is testing. Reporting the difference rather than the level is close to costless and, in our case, reverses the sign of the headline on the loss-relevant transition.

For the specific literature estimating multistate models on this panel, the recommendation is narrower. Claims about forbearance and modification dynamics that span the financial crisis on the Freddie Mac data should be date-bounded at 2014 and 2016 or restricted to the modification flag, and claims about calibration on transitions out of serious delinquency should be accompanied by the discrimination on those transitions. Neither requirement is onerous and both are checkable from the released output.

## 7. Conclusion

We set out to show that transition-specific calibration fails under regime change where pooled calibration passes, and on this data that claim does not survive its own diagnostics. What survives is more useful. The fields defining the forbearance state begin in 2014 and 2016, so composition claims spanning the crisis are partly claims about recording; the state's calibration-era support is degenerate, with every spell lasting exactly one month before 2011, so out-of-time evaluation there is extrapolation; the models do not rank at all on the transitions into credit events, forbearance and cure, so calibration statistics on those cells describe a near-constant; and conditional calibration already fails in a held-out in-distribution control, improving rather than deteriorating out of regime on the credit-event transition. Against this, the transition from current to early delinquency is discriminating and stable across two crises and a rate shock, with a calibration index that moves by at most 0.0008.

The practical recommendation is to run the four checks before interpreting any out-of-time calibration result on a multistate panel assembled from administrative flags, and we release the code that does so. We also report, in Appendix B, the headline we abandoned, because a literature converging on this dataset is better served by knowing which apparently clean result it should not expect to replicate than by one more table of calibration statistics.

## Appendix A. A defect in our own state definition

Our first implementation entered the forbearance state when the payment-deferral flag took the value Y or P. The value P denotes a deferral granted in a prior period, exactly as the modification flag's P does, which we had already excluded, and it is near-permanent once set. On the 2020Q2 performance file, P outnumbers Y by 290,198 to 10,100 loan-months, the flag clears for only 5.7 per cent of flagged loans, and 87.5 per cent of loan-months after the flag is first set carry a delinquency status of zero, meaning the servicer records the loan as current while our rule recorded it as in forbearance. The rule trapped performing loans in the state and manufactured an exit rate of exactly 0.000 for the deferral trigger in every regime.

The defect was found by attacking that implausible zero rather than explaining it. Narrowing the rule to a current-period Y reduces 2020Q2 forbearance loan-months from 3,653 to 1,347, reclassifies 2,028 as current, and yields a deferral exit rate of 0.659 to 0.845, in line with the modification trigger. The panel was rebuilt and every analysis re-run. The diagnostic is released as part of the code.

We report this because it is the same class of error as the constraints in Section 5, committed by us: an administrative flag whose semantics differ from its apparent meaning, silently changing what a state denotes.

## Appendix B. The abandoned headline

The version of this paper that preceded the red team claimed that pooled calibration passes in every regime while transition-specific calibration fails by up to a factor of sixteen, with the forbearance-exit transition carrying an index of 0.796 in the pandemic against a pooled error of 0.050, and interpreted the collapse in that transition's realised exit rate, from 0.787 in the crisis to 0.095 in the pandemic, as evidence that the state's meaning had changed.

Four findings retired it, each verifiable from the released output. The assistance trigger that constitutes 96 per cent of the pandemic state does not exist in the data before 2014 (Section 5.1), so the composition inversion is substantially a recording change. The calibration-era support for the state is degenerate (Section 5.2), so the miscalibration is extrapolation. The model does not rank on that transition, at 0.499 in the pandemic and 0.448 post-crisis (Section 5.3), so the index describes a constant. And the pooled comparison is not like-for-like: the pooled figure is a top-label confidence error dominated by the current-to-current mass, while the numerator is a conditional index on a rare cell, so the ratio of the two is a rhetorical rather than a measured quantity.

We record this because the failure is instructive and because the sequence is the paper's own argument applied to itself. A pre-specified decomposition, run against a result we expected to confirm, returned an implausible value; attacking that value rather than explaining it exposed first a defect in our code and then three properties of the data that dissolved the finding entirely.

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
