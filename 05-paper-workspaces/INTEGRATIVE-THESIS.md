# Measuring the energy transition's imprint on credit risk with public data: an adversarially verified programme

## Critical commentary submitted for the degree of Doctor of Philosophy by Publication

Kieran Zhane

[Institution to be completed by the candidate]

kieranzhane@gmail.com

July 2026

---

## Abstract

This commentary integrates nine single-authored works into one doctoral argument. It asks a single question in nine settings: how does regime change, meaning the energy transition and the macroeconomic crises that punctuate it, reshape credit risk, and what does it take to measure that honestly when the only admissible evidence is public administrative data? Five works anchor the question in United Kingdom registers. They trace the transition through the asset that decarbonises the grid (a national settlement record of Contracts for Difference), the intermediary that sells energy to households (a verified census of fifty-six supplier failures), the supervisor that anticipates future losses (the first confrontation of the Bank of England's 2021 Climate Biennial Exploratory Scenario with realised insolvencies), the measurement substrate on which such joins rest (a firm-to-premises address artefact that inverts a naive efficiency-insolvency gradient), and the household (a reflexivity result on England's fuel-poverty metric). A methods quartet built on the Freddie Mac Single-Family Loan-Level Dataset gives the methodological pillar an independent empirical spine on real large-scale data: three papers on the near-complete population of 48.6 million loans across six macroeconomic vintages, and a fourth that carries the same reliability question from a single default label onto a full six-state multistate model of mortgage performance, evaluated on a seeded panel of 45.6 million monthly transitions.

The commentary makes one central original claim explicit. With public administrative data, the defensible contribution is honest measurement and the disciplined negative, secured by an adversarial-verification architecture, rather than the causal effect the same data invite. Applied to machine-learning credit methods, the same discipline redefines the reliability target under regime change from marginal to class-conditional coverage: marginal conformal coverage of 0.90 to 0.99 after a shock is an artefact of a low base rate, while default-class coverage collapses by fourteen to forty-five points. The programme demonstrates the claim by track record, including its own documented reversals, in which evidence repeatedly overturned a preferred ruling, most starkly in the multistate mortgage paper, whose own organising headline the programme's gates dismantled twice before it survived as a narrower, diagnostic result. The result is a smaller, stronger portfolio whose surviving claims are those an adversarial process could not break.

---

## List of Submitted Works

The portfolio comprises nine single-authored papers, listed here in the order in which the commentary develops them. All nine are under review at the stated target journals at the time of submission.

1. Zhane, K. (under review). The registered-office artefact: how an administrative address join inverts the relationship between premises efficiency and corporate insolvency. Submitted to Data and Policy.

2. Zhane, K. (under review). Backward-priced revenue rigidity and energy-supplier failure in Great Britain, 2016 to 2025. Submitted to Energy Policy.

3. Zhane, K. (under review). When the wind pays back: realised revenue risk and the activation option in the Contracts for Difference fleet. Submitted to Energy Economics.

4. Zhane, K. (under review). Backtesting a supervisory climate stress test: the 2021 Climate Biennial Exploratory Scenario against realised insolvencies. Submitted to Journal of Financial Stability.

5. Zhane, K. (under review). Retrofitting the metric: metric-embedded treatment and the reflexivity of England's fuel-poverty indicator. Submitted to Ecological Economics.

6. Zhane, K. (under review). Marginal coverage is not reliability: class-conditional conformal default prediction across macroeconomic regimes. Submitted to the European Journal of Operational Research.

7. Zhane, K. (under review). CreditShift: a released multi-crisis benchmark for default-prediction robustness under regime change. Submitted to the International Journal of Forecasting.

8. Zhane, K. (under review). Explanations a supervisor can test: a regulator-aligned evaluation battery for machine-learning credit models. Submitted to the European Journal of Operational Research.

9. Zhane, K. (under review). What a multistate mortgage model can learn from public loan-level data, and what it cannot: instrument change, degenerate support and absent discrimination. Submitted to the International Journal of Forecasting.

Throughout the commentary these are referenced by their working programme identifiers, respectively UK-1a, UK-2, UK-7, UK-8, UK-11, UK-M1, UK-M2, UK-M3 and UK-M4, to preserve continuity with the internal record of adjudications on which the account of the verification architecture draws.

---

## Statement of Authorship

All nine submitted works are sole-authored by the candidate. For each paper the candidate alone conceived the research question, designed the study, assembled and cleaned the public data, wrote and executed the analytical pipeline, produced every table and figure, interpreted the results, and wrote the manuscript. There are no co-authors, no unnamed contributors of analysis or text, and no reused material from prior degrees. Where the commentary describes an adversarial-verification architecture involving audit, reference-checking, red-team and adjudication stages, those stages were designed and operated by the candidate as instruments of the candidate's own quality control; they are internal review mechanisms, not additional authors, and the intellectual content of every finding, including every finding that survived or was overturned by those mechanisms, is the candidate's own.

Sole authorship is emphasised here because examiners of a PhD by publication rightly scrutinise the candidate's independent contribution most closely, and because in a portfolio assembled from co-authored papers that scrutiny can be genuinely difficult (Jackson, 2013; Paltridge and Starfield, 2023). No such difficulty arises here. The candidate's contribution to each work is total and is offered as a strength of the submission rather than a fact to be qualified. The coherence claimed across the nine works, developed in Chapters 3 and 4, is likewise the product of a single research programme pursued by one investigator, so that the methodological continuity the commentary argues for is a lived feature of how the work was done and not a narrative imposed after the fact.

---

# Chapter 1. Introduction, aims and the overarching research question

## 1.1 The research problem

The decarbonisation of the energy system is, among many other things, a repricing event that runs through the entire capital structure of the economy. It changes the revenue of the assets built to decarbonise electricity generation, the solvency of the intermediaries that sell energy to households, the loss scenarios that supervisors construct to anticipate the future, and the official statistics that decide who is counted as poor and who is helped. Each of these is, at its foundation, a question about credit: whether a project's contracted cash flows cover its debt service, whether a supplier's regulated margin covers its wholesale purchases, whether a bank's thirty-year impairment projection carried any information about what actually happened, and whether a subsidy relieves the hardship against which it is scored. The transition does not arrive as a single shock. It arrives as a slow structural change punctuated by acute macroeconomic crises, the 2021 to 2024 energy-price emergency being the sharpest recent instance, and it is the interaction of the slow change with the punctuating crises that makes credit risk under the transition analytically distinctive. This is regime change in the precise sense the credit-risk and machine-learning literatures give the term: the joint distribution of borrower characteristics and default outcomes does not stay fixed, so that a model, a metric, or a supervisory scenario calibrated in one era can fail silently in the next (Quinonero-Candela et al., 2009; Gama et al., 2014).

A second problem sits alongside the first and is, in this programme, of equal weight. The evidence admissible for the whole enquiry is public administrative data and nothing else. This is partly a matter of principle, since results built on public data are checkable by any reader and rest on no privileged access that an examiner or a subsequent researcher cannot reproduce, and partly a matter of the research trajectory the candidate intends to sustain beyond the doctorate. Public administrative registers, the Companies House register, Energy Performance Certificates, the settlement records of the Low Carbon Contracts Company, Insolvency Service records, local-authority fuel-poverty statistics, and, on the other side of the Atlantic, the Freddie Mac loan-level dataset, are large, current, and free. They are increasingly the substrate both of empirical finance and of official statistics. They are also built for administration rather than for inference. They record legal entities rather than economic ones, they publish survivors and quietly omit the dead, they carry attributes whose meaning shifts across an address or a fuel type or a lodgement year, and they are saturated by the very policy responses whose effects a researcher might wish to isolate. A programme that insists on public data alone is therefore forced to confront, rather than assume away, the gap between what a register records and what an analyst wants to know. Much of the intellectual work of this thesis lives in that gap.

The two problems interact in a way that shapes every empirical choice in the programme. Regime change is what makes credit risk under the transition worth studying, and the punctuating crises are, in principle, the events that identify it: a sudden, large, persistent repricing of energy inputs is close to a natural experiment in how a transition-like shock transmits through the credit chain. Yet the same crises call forth the very policy responses, price caps, fiscal support schemes, forbearance measures, that saturate the administrative record and obscure the shock they were designed to answer. The 2021 to 2024 energy emergency is at once the programme's best source of variation and its most serious confound, because the government reaction to it fell on exactly the sectors and households the transition literature would flag. The COVID vintages of the mortgage panel show the same duality from the other direction: their 0.98 per cent full-population default rate is not a period of low credit risk but an artefact of Coronavirus Aid, Relief, and Economic Security Act forbearance, a measured non-event manufactured by policy. A programme built on public data must therefore treat the policy reaction function not as noise to be averaged out but as a structural feature of the data-generating process, and several of the programme's sharpest results, the endogenous-policy blind spot in the supervisory backtest and the metric-embedded treatment in the fuel-poverty study, are consequences of taking that requirement seriously rather than wishing it away.

## 1.2 Aims

The programme has three aims, corresponding to the two problems above and to the discipline required to hold them together. The first aim is substantive: to measure, at each accessible point along the credit chain of the energy transition, how regime change reshapes credit risk, and to do so with quantities that a public register can actually support. The second aim is methodological: to establish what public administrative data will and will not bear, and in particular to draw the line between the measurement claims and disciplined negatives such data can defensibly sustain and the causal effects the same data invite but cannot license. The third aim is architectural: to build and demonstrate a verification process capable of enforcing that line reliably, against the analyst's own preferences, so that the claims that survive do so because they were attacked and lived, not because they were asserted with confidence.

These aims are not independent. The substantive measurements are only as trustworthy as the process that produced them, and the methodological line between measurement and causation is only useful if some mechanism enforces it when a tempting causal headline is within reach. The commentary's organising contention is that the three aims resolve into a single discipline, and that this discipline is itself the doctorate's principal original contribution.

## 1.3 The overarching research question

The nine works are held together by one question, posed once and answered in nine settings:

How does regime change, comprising the energy transition and the macroeconomic crises that punctuate it, reshape credit risk, and what does it take to measure that reshaping honestly when the only admissible evidence is public administrative data?

The two clauses are inseparable. The first names the phenomenon; the second names the epistemic condition under which the phenomenon must be studied, and turns a constraint into half of the contribution. The answer the programme returns, developed and defended across the chapters that follow, is that under the public-data condition the defensible contribution is honest measurement and the disciplined negative, secured by an adversarial-verification architecture, rather than the causal effect the same data invite; and that when the identical discipline is turned on machine-learning credit methods applied to large United States agency-mortgage data, it redefines the reliability target for credit models under regime change from marginal to class-conditional coverage. The first half of that answer is a claim about epistemics under a data constraint; the second is a concrete methodological result with direct supervisory consequences. The commentary argues that they are the same claim, seen once in the register work and once in the methods work.

## 1.4 Rationale for the selection of these nine works

A PhD by publication is assessed on the defensibility of the coherent body it presents, not on the count of its outputs (QAA, 2020; Jackson, 2013). The nine works were selected because together they instantiate the single question across the full credit chain while sharing one method of production and one epistemic standard. Five are United Kingdom register studies chosen to occupy distinct positions along that chain: the asset (UK-7), the intermediary (UK-2), the supervisor (UK-8), the measurement substrate on which the others depend (UK-1a), and the household (UK-11). Four constitute a methods quartet built on the Freddie Mac Single-Family Loan-Level Dataset, chosen to give the methodological pillar an empirical spine on twenty-five years of real administrative data at national scale, independent of the UK registers, across genuine macroeconomic regimes whose full-population default rates move roughly fourfold across the cycle. Three of the four (UK-M1, UK-M2, UK-M3) share that full population; the fourth (UK-M4) trades population for a full multistate specification of mortgage performance, evaluated on a seeded, reproducible panel drawn from the same source. The quartet is the strongest-grounded work in the programme precisely because it rests on that scale and length of real data.

There is a deeper logic to the five UK positions than mere coverage of the credit chain. The five are ordered so that each rests on the one before it. The asset study (UK-7) and the intermediary study (UK-2) are the most directly substantive, measuring cash flows and failure hazards where the transition first touches credit. The supervisory backtest (UK-8) then asks whether the official apparatus built to anticipate such losses carried any information about them, and in doing so exposes a structural limit of scenario-based supervision. The measurement-substrate study (UK-1a) sits beneath all of these, because almost every register-based question in the programme requires joining a firm register to place-based data through a postal address, and UK-1a measures what that join does to an estimate; it is the paper on which the empirical logic of the others depends. The household study (UK-11) closes the chain at the point where the transition's costs and subsidies land on people, and turns out to be the programme's sharpest reflexivity result. The methods quartet then lifts the whole enquiry off the UK registers and onto a second, larger, better-behaved public source, so that the programme's central methodological claim can be tested where the data are strongest rather than only where they are most fragile.

The selection is deliberately smaller than the governing portfolio plan first envisaged, and the attrition is part of the argument rather than an embarrassment to it. Papers that could not survive contact with the structure of their own data were withdrawn or blocked, and the commentary treats those withdrawals as evidence that the filter functions. Chapter 6 gives the honest accounting. The claim advanced here is that a portfolio of nine works each of which has passed a three-referee adversarial review and, where relevant, has had its single most load-bearing statistic tested against its most obvious confound, is a stronger doctoral submission than a larger portfolio whose causal headlines had never been attacked. The point is not modesty for its own sake but defensibility: an examiner can interrogate any surviving claim in the knowledge that it has already been interrogated, and can trace every empirical number in this commentary back to a computed result in the underlying work.

## 1.5 Roadmap

The commentary proceeds in seven chapters. This introduction has set the problem, the aims, the overarching question and the rationale. Chapter 2 positions the whole programme in its fields: default prediction and credit risk, dataset and regime shift, distribution-free and conformal prediction, climate financial risk and supervisory stress testing, energy-poverty measurement, the evaluation of explainable machine learning under model-risk regulation, and the PhD by publication as a scholarly form. It closes by naming the gap the portfolio fills. Chapter 3 sets out the methodology and its coherence, describing the seven-stage quality architecture, the specific quantitative methods and their documented failures, and the public-data epistemics that motivate both. Chapter 4 synthesises the nine works as one coherent body, tracing the argument across the asset, the intermediary, the supervisor, the measurement substrate, the household and the methods quartet, rather than summarising them paper by paper. Chapter 5 makes the original contribution explicit, develops the marginal-to-class-conditional reframing and the measurement-over-causation meta-finding, and sets out the policy and practice relevance. Chapter 6 evaluates the programme critically, stating what public data cannot bear, the identification and sampling limits, the honest declines, and the research-integrity and licence-compliance commitments. Chapter 7 concludes and sets out the research trajectory the programme opens.

---

# Chapter 2. Critical literature review and field context

The programme sits at the intersection of several literatures that rarely speak to one another: the econometrics and machine learning of default prediction, the statistics of dataset shift and distribution-free inference, the young field of climate financial risk and supervisory stress testing, the measurement of energy poverty, and the model-risk and explainability strand of financial regulation. The task of this chapter is not to survey each exhaustively but to position the nine works within them, to show where each literature is load-bearing for the programme's argument, and to identify the gap that the portfolio, taken as a whole, is designed to fill. The chapter is organised by field and closes by naming that gap.

## 2.1 Credit risk and the prediction of default

The empirical prediction of corporate and consumer default is among the oldest quantitative problems in finance, and two of its foundational moves structure the programme's UK register work. Altman's (1968) discriminant model established the template of predicting failure from a small set of accounting ratios, and Shumway's (2001) reframing of bankruptcy prediction as a discrete-time hazard problem, in which a firm is at risk in every period until it fails and static single-period models are shown to be biased, supplies the survival-analytic logic that UK-2 uses to model energy-supplier failure and that UK-1a explicitly declines to use because its register does not identify the necessary risk set. The hazard framing matters to the programme not only as a tool but as a discipline: it makes explicit that the population at risk, and its evolution, must be specified before any coefficient can be interpreted, and it is precisely the impossibility of specifying that risk set from a survivor-only register that forces UK-1a to present a cross-sectional association rather than a hazard.

The hazard tradition has a discrete-time formulation, associated with Allison and with Singer and Willett, in which the period-by-period conditional probability of failure is modelled directly and each firm contributes one observation per period at risk. That formulation is the natural companion to the vintage structure of the mortgage panel, where a loan originated in a given quarter is at risk over subsequent months, and it underlies the lifetime probability-of-default survival band that UK-M1 constructs and finds inherits the class-conditional pathology of the static classifier. The programme's use of the survival literature is thus twofold: it supplies the estimator where a risk set can be specified, as in UK-2, and it supplies the language in which UK-1a can state precisely why the estimator is unavailable, since a register that publishes only surviving companies cannot furnish the period-by-period risk set the hazard model requires.

On the machine-learning side, the reference point is the large comparative benchmark literature, of which Lessmann et al. (2015) is the canonical statement for credit scoring: an updated, multi-dataset comparison of many classifiers that established both the practical superiority of ensemble methods and, more importantly for present purposes, the discipline of evaluating credit models against a common protocol on shared data. That benchmark tradition is the immediate ancestor of the methods quartet, and UK-M2 can be read as extending it in the one dimension the classic benchmarks hold fixed, namely the assumption that training and test data are drawn from the same distribution. The benchmarking literature also establishes the venue expectation, since the European Journal of Operational Research, the target for two of the quartet's four papers, is where Lessmann et al. (2015) itself appeared, and where an operational-research audience will expect a comparative, protocol-driven contribution rather than a single-model demonstration. It is worth naming here what the trio finds when it relaxes the stability assumption these benchmarks hold fixed: on the Freddie Mac panel, area under the curve, the metric on which such benchmarks routinely rank models, barely moves across a regime boundary while class-conditional coverage collapses, so a leaderboard built on discrimination alone would certify as robust a model that has in fact stopped covering the decision-relevant class. That is a direct methodological criticism of the benchmark tradition's default evaluation, offered from inside its own protocol-driven idiom.

## 2.2 Dataset shift and regime change

The assumption that the joint distribution of features and labels is stable between training and deployment is the one the whole programme is built to interrogate, and the vocabulary for its failure comes from the dataset-shift literature. Quinonero-Candela et al. (2009) supply the organising distinctions between covariate shift, in which the marginal distribution of features changes while the conditional label distribution is preserved, prior-probability or label shift, and concept shift, in which the relationship between features and labels itself changes. Moreno-Torres et al. (2012) reconcile the competing terminologies into a single unifying view, and Gama et al. (2014) survey the adaptation of learning systems to concept drift over time, giving the taxonomy its temporal, streaming formulation that most closely matches the vintage-by-vintage structure of the mortgage panel. These distinctions are not merely descriptive scaffolding in the programme; they are load-bearing in the sharpest sense, because the central mechanism correction in UK-M1 turns precisely on distinguishing concept shift from covariate shift. The paper's earlier draft attributed a coverage collapse to concept shift; a referee-demanded experiment relocated the cause to a covariate shift in the defaulters' own feature distribution, the finding that crisis-era defaulters are prime-looking loans unlike their pre-crisis counterparts, and that relocation is only expressible, and only testable, within this taxonomy. The programme thus does not merely cite the dataset-shift literature; it contributes a worked empirical case in which the difference between two of its categories is the difference between a wrong explanation and a right one.

The dataset-shift literature has also produced a benchmark ecosystem, and locating the methods quartet within it identifies a specific vacancy. WILDS (Koh et al., 2021) assembled a curated suite of in-the-wild distribution-shift datasets that gave the field a common evaluation surface, and TableShift (Gardner et al., 2023) extended that surface to tabular data, the modality to which credit belongs. Neither, however, supplies what a study of credit under regime change requires: WILDS is dominated by image and text tasks, and TableShift's single credit task is a static, non-temporal split rather than a sequence of macroeconomic regimes. Credit therefore has no released, versioned, multi-crisis regime out-of-distribution benchmark analogous to what these efforts provide for other domains, and UK-M2 is built to fill precisely that vacancy, shipping as a licence-compliant build recipe because the underlying loan-level licence forbids redistributing rows. The novelty the paper claims is honestly narrow, since temporal-evaluation frameworks and TableShift are near neighbours, but the daylight is the released multi-crisis artefact itself, and the benchmark literature is the correct frame in which to see both the neighbours and the daylight.

## 2.3 Distribution-free and conformal prediction

If the dataset-shift literature names the problem, the conformal-prediction literature supplies the tool with which the methods trio measures it, and the programme engages this literature more deeply than any other. Conformal prediction originates in the inductive confidence machines of Papadopoulos et al. (2002) and receives its canonical distribution-free statement in Lei et al. (2018), with the monograph of Vovk, Gammerman and Shafer (2005) providing the foundational treatment and Angelopoulos and Bates (2023) the modern tutorial synthesis. The appeal of conformal methods for credit is exactly their promise of finite-sample, distribution-free coverage guarantees under the sole assumption of exchangeability, which is why they have begun to attract interest as a route to trustworthy credit models. The programme's contribution is to show, on real regime-change data, that the standard marginal guarantee is the wrong target for imbalanced credit outcomes. This connects to a specific technical thread within the literature. Romano et al. (2019) introduce conformalised quantile regression and thereby the concern with adaptive, heteroscedastic coverage that motivates asking whether coverage holds conditionally rather than only on average; the impossibility results on exact conditional coverage establish that the strongest conditional guarantee is unattainable in finite samples, which is why the programme pursues the achievable class-conditional and group-conditional relaxations rather than the unachievable fully conditional ideal. Two further results are directly instrumental. Tibshirani et al. (2019) develop weighted conformal prediction under covariate shift, and it is this construction, applied to the defaulter class specifically, that identifies the mechanism in UK-M1 by recovering default-class coverage from 0.769 to 0.921 in the crisis vintage, matching in-regime recalibration. Gibbs and Candes (2021) develop adaptive conformal inference for online distribution shift, which frames the recalibration repair the trio proposes, and the broader treatment of coverage beyond exchangeability establishes the theoretical warrant for expecting the marginal guarantee to degrade under a regime shift in the first place. The class-conditional target the programme adopts has its own antecedents: label-conditional and class-conditional conformal constructions have been proposed as a route to per-class validity, and the equalised-coverage line of work extends the same idea to protected groups, which is the construction UK-M1 uses when it equalises default-class coverage across credit-score bands and reduces the spread from 0.617 to 0.064. The programme's engagement is therefore not decorative: it takes the field's central guarantee, shows on real regime-change data that it is satisfied vacuously by the majority class on imbalanced credit outcomes, and reconstructs a reliability target, class-conditional coverage, that the guarantee's own machinery can deliver, distinguishing along the way between calibration decay and coverage decay as two distinct failures that require two distinct repairs, a distinction UK-M2 turns into the design principle of a benchmark.

## 2.4 Climate financial risk and supervisory stress testing

The field within which the transition-and-credit question is now most actively debated is climate financial risk, a young literature with an unusually direct policy provenance. Its framing owes much to Carney's (2015) articulation of the tragedy of the horizon, the argument that the material financial risks of climate change fall beyond the horizons of most financial and political actors, decomposed into physical, transition and liability risk. That horizon argument is a conceptual hinge for the programme, because it maps directly onto the mismatch between the thirty-year lifetime probability-of-default horizon of a supervisory scenario and the near-term realised outcomes against which UK-8 tests it, and onto the lifetime-PD survival band that UK-M1 constructs and finds inherits the same class-conditional pathology. Bolton et al. (2020), in the Bank for International Settlements study that named the green swan, press the further point that climate-related financial risks involve radical, model-defying uncertainty, which supplies the cautionary backdrop against which UK-8's disciplined negative should be read: if the deep uncertainty is real, a supervisory scenario's failure to order realised outcomes is exactly the kind of outcome the green-swan argument would predict. The supervisory apparatus itself, the Network for Greening the Financial System's scenario programme (NGFS, 2021) and the Bank of England's 2021 Climate Biennial Exploratory Scenario (Bank of England, 2022), is the direct object of UK-8, which supplies the first confrontation of the CBES sectoral impairment projections with a realised, transition-like shock. The comparable European exercise, the European Central Bank's 2022 climate stress test, belongs to the same generation of scenario-based supervision and shares its central methodological feature, that the exercises are constructed and their construction debated, but their projections are almost never checked against what subsequently occurred. The nascent literature on backtesting supervisory scenarios, to which UK-8 contributes, is small for a structural reason as much as a temporal one: climate scenarios run on thirty-year horizons, so the outcomes against which they could be validated do not yet exist, and the tragedy of the horizon is thereby reproduced inside the evaluation problem itself. UK-8's move is to exploit the 2021 to 2024 energy crisis as a near-term, transition-like realisation that arrived far inside the scenario horizon, and to test whether the CBES Late Action sectoral ranking ordered realised insolvencies. The programme's contribution here is to move the field from scenario construction, on which it has concentrated, toward scenario validation, and to identify a structural obstacle to validation, the endogenous-policy blind spot, whereby fiscal support shields exactly the sectors a scenario flags and thereby inverts the net-of-policy ordering. The finding is stated as a disciplined negative rather than an anti-informative claim, because an n equal to seven ordinal test cannot distinguish an uninformative ranking from a perverse one; that honesty is itself a methodological position on what a small-sample backtest can bear. This is a contribution the field has room for precisely because so little realised-outcome backtesting of climate scenarios yet exists, and because the green-swan literature's insistence on radical uncertainty (Bolton et al., 2020) predicts that such validation, when finally attempted, will more often disappoint than confirm.

## 2.5 The measurement of energy poverty

The distributional strand of the programme, carried by UK-11, sits in the energy-poverty measurement literature, which in the United Kingdom has been decisively shaped by the review that produced the Low Income Low Energy Efficiency indicator. The field before Hills understood fuel poverty largely through the ten-per-cent-of-income definition associated with Boardman (1991), a measure in which efficiency entered only through its effect on required spending rather than as a constitutive criterion. Hills (2012) reconceived fuel poverty as a low-income, high-cost condition and thereby embedded a dwelling-efficiency criterion at the heart of the official English metric, a move that the later Low Income Low Energy Efficiency framework carried further by counting a household as fuel-poor only if its dwelling sits below a defined efficiency band. The broader measurement literature has long noted that fuel poverty is a contested, construction-dependent quantity whose headcount responds sharply to definitional choices (Thomson, Bouzarovski and Snell, 2017), which is the general phenomenon of which UK-11 identifies a particularly consequential special case. This is exactly the design feature UK-11 interrogates. When the flagship remediation subsidy, the Energy Company Obligation, acts to raise the efficiency band that constitutes the metric, the subsidy improves the indicator partly by construction, and the question of whether it relieves underlying hardship becomes one the indicator cannot answer. The programme names this configuration metric-embedded treatment and derives from it a reflexivity result of the Goodhart family, that a naive evaluation of a well-targeted programme recovers its targeting rather than its effect. The energy-poverty literature is largely saturated by the manuscripts' own reference lists rather than by new field-level anchors, but its foundational move, the deliberate construction of a poverty metric with an efficiency criterion inside it, is precisely what makes the reflexivity result both possible and, the programme argues, general to the efficiency-conditioned metrics that European buildings policy is now assembling.

## 2.6 Explainable machine learning and model risk in credit

The methods quartet's third paper engages the literature on the evaluation of explainable machine learning, read specifically through the lens of financial model-risk regulation. Two poles organise that literature. Post-hoc explanation methods, of which the local surrogate approach of Ribeiro et al. (2016) is the canonical instance, attempt to explain the predictions of an arbitrary black-box model after the fact; against them, Rudin (2019) argues that for high-stakes decisions one should use inherently interpretable models rather than explain opaque ones, a normative challenge that the programme takes seriously by finding its explanation-robustness signal cleanest for a linear scorecard and noise-dominated for the gradient-boosting and neural models. Between assertion and evaluation sits Doshi-Velez and Kim's (2017) call for a rigorous science of interpretable machine learning, which the quartet answers in the specific setting of credit by specifying a pre-registered evaluation battery. The central-bank precedent is Bracke et al. (2019), whose Bank of England working paper applies explainability methods to default-risk analysis and thereby establishes the supervisory relevance of the exercise, while Krishna et al. (2022) document the disagreement problem, that different explanation methods disagree in practice, which motivates the battery's cross-method disagreement axis. The most widely used attribution method against which such disagreement is measured is the additive-feature-attribution family associated with Lundberg and Lee (2017), and the quartet's battery includes it alongside the local-surrogate approach so that agreement is assessed across genuinely distinct methods rather than variants of one. Underneath the specifically climate-and-explanation texts lies the general model-risk-management doctrine, of which the United States supervisory guidance on model risk (SR 11-7) is the reference instrument, insisting that a model be validated not only at inception but through ongoing monitoring as conditions change. UK-M3 can be read as operationalising that ongoing-monitoring requirement for the explanation layer specifically: it asks whether the reasons a model gives for an adverse decision survive the model being retrained on a new regime. What distinguishes UK-M3's contribution is its mapping of the battery to verbatim, page-anchored clauses of the applicable supervisory texts, the European Banking Authority's report on machine learning for internal-ratings-based models and the European Central Bank's Guide to Internal Models, and its identification of recourse robustness under a real regime retrain as the least-covered evaluation axis, with adverse-action recourse surviving a within-regime bootstrap retrain 83 to 94 per cent of the time but a genuine pre-crisis-to-crisis retrain only 51 to 66 per cent, and the top adverse-action driver flipping from credit score to interest rate. The programme thus contributes not a new explanation method but a supervisor-testable protocol tying explanation quality to the specific obligations regulation already imposes, and it does so honestly, reporting that the recourse-invalidation signal is clean for the linear scorecard at roughly eighteen sigma above its bootstrap baseline but noise-dominated at two to six sigma for the gradient-boosting and neural models, a result consistent with Rudin's (2019) case for interpretable models in high-stakes settings.

## 2.7 The PhD by publication as a scholarly form

Finally, the commentary is itself a genre with a literature, and locating the submission within it is part of meeting the doctoral standard. The QAA (2020) Doctoral Degree Characteristics Statement provides the sector framing, describing a route in which a body of published or publishable work is contextualised by a critical narrative that must demonstrate, overall, an original and coherent contribution to knowledge. The methodological literature on the form, principally Jackson (2013) on Australian policy and practice and Paltridge and Starfield (2023) on cross-country variation in the humanities and social sciences, converges on two demands that this commentary is structured to meet: that the narrative establish genuine coherence across works that were written as separable outputs, and that it make the candidate's independent contribution unambiguous. On the first demand, the programme's coherence is unusually strong because a single question and a single method of production run through all nine works. On the second, the sole authorship of every paper removes the difficulty the literature most often flags, the disaggregation of one candidate's contribution from a co-author's, and allows the commentary to spend its effort on the intellectual argument rather than on apportioning credit.

## 2.8 The gap the portfolio fills

Read together, these literatures leave a specific gap, and the portfolio is constructed to fill it. Credit risk has its benchmark tradition but assumes distributional stability; the dataset-shift literature names instability but rarely reaches the imbalanced, decision-relevant minority class that dominates credit; conformal prediction offers guarantees that, on that minority class, are satisfied vacuously; climate financial risk has built scenarios but scarcely validated them against realised outcomes; energy-poverty measurement has embedded efficiency criteria in its metrics without confronting the reflexivity that embedding creates when the remediation policy acts on the criterion; and the explainability literature has proliferated methods without tying their evaluation to the supervisory obligations that would make them testable. Cutting across all of these is a methodological gap that the public-data condition throws into relief: the field has not clearly articulated, still less enforced, the line between the measurement claims and disciplined negatives that public administrative data can defensibly support and the causal effects the same data invite. The portfolio fills the substantive gaps one field at a time, through the nine works, and fills the methodological gap through the architecture that produced them. The central claim, that under the public-data condition honest measurement and the disciplined negative are the defensible contribution, and that the same discipline redefines the credit-reliability target from marginal to class-conditional coverage, is the thread that ties the field-level contributions into one doctoral argument, and it is the argument the remaining chapters develop.

---

# Chapter 3. Methodology and methodological coherence

The methodology of this programme is not a list of estimators. It is a settlement between three things that pull against one another: an epistemic stance about what public administrative data can and cannot tell a researcher, a quality architecture designed to make surviving claims trustworthy to a hostile reader, and a set of statistical methods chosen for each specific question and, as often, abandoned when the question they were meant to answer proved unidentifiable. The argument of this chapter is that these three elements are not separable components bolted together but a single coherent programme, and that their coherence is what allows the portfolio's central contribution, honest measurement and the disciplined negative in place of the causal effect the same data invite, to be stated with confidence rather than hope. I develop the stance first, because it fixes the target the architecture and the methods are built to hit; then the seven-stage architecture, which is the methodological backbone; then the methods themselves, including the designs that failed, since a failure recorded and understood is itself a method result.

## 3.1 The epistemic stance: administrative data is built for administration, not inference

Public administrative registers are the only admissible evidence in this programme, and they were not made for it. Companies House exists to maintain a legal record of incorporation, the Energy Performance Certificate register exists to document a statutory disclosure at the point of sale or lease, the Insolvency Service publishes to discharge a duty of transparency about formal insolvency, and the Freddie Mac Single-Family Loan-Level Dataset exists so that investors can price agency mortgage-backed securities. None of these was assembled to support the counterfactual questions an empirical economist would like to pose of them. Four properties follow from that mismatch, and each recurs across the nine works as a concrete threat rather than an abstract caveat.

First, these registers record legal entities rather than economic ones. A company is an incorporation, not a business; a mortgage is a loan-level record, not a household. UK-1a is the clearest instance: joining 1.3 million non-domestic certificates to 5.7 million companies on the postal address inverts the expected efficiency-insolvency gradient because the registered office is a legal address that need not be where any economic activity occurs, and 60.5 per cent of companies share theirs with at least one other, one address hosting 75,522. The estimate is not merely noisy; it is measuring the wrong entity.

Second, these registers publish survivors and omit the dead in ways that silently truncate the sample. Companies House does not retain dissolved companies, so the discrete-time hazard design a researcher would naturally reach for is not identified on the data that exists today, and UK-1a therefore presents its surviving gradient explicitly as an association among survivors rather than a hazard. The same missing-dissolutions property blocked the sibling design UK-1b outright. Survivorship is not a nuisance to be down-weighted; it removes the population on which the intended estimand is defined.

Third, the meaning of a recorded attribute shifts across the very dimensions one wants to compare. An EPC band is not comparable across lodgement years as assessment conventions change, across fuel types, or across the address at which it is anchored. This is the administrative-data face of what the machine-learning literature calls covariate shift within a single measured variable (Quinonero-Candela et al., 2009; Moreno-Torres et al., 2012), and it is why UK-11's reclassification argument matters: when the Low Income Low Energy Efficiency indicator counts a household fuel-poor only if its dwelling sits below Band C, the band is not a fixed property of hardship but a moving boundary that the Energy Company Obligation is designed to cross.

Fourth, and most consequentially for causal work, these data are saturated by the policy responses whose effects one wants to isolate. The energy-price shock of 2021 to 2024 was met with a fiscal reaction that shielded exactly the sectors a supervisor had flagged, so UK-8's realised outcomes carry the imprint of the intervention, not just the shock; UK-11's targeting reflects a subsidy allocated toward deprivation, so a naive evaluation recovers the allocation rule rather than an effect. The register does not contain a clean counterfactual because the world it records never ran one.

A fifth property cuts across the other four and belongs to the machine-learning side of the programme: the regime itself is a form of dataset shift, and the meaning of a fitted model changes as the population it scores drifts across the macroeconomic cycle. The Freddie Mac panel's full-population default rate moves roughly fourfold, from about 2.6 per cent in the calm eras to 10.55 per cent in the global-financial-crisis vintages, with a 0.98 per cent COVID reading that is a forbearance measurement confound rather than genuinely low risk. This is concept and covariate drift in the precise sense the drift literature formalises (Gama et al., 2014; Moreno-Torres et al., 2012), and it means a credit model calibrated in one regime cannot be assumed reliable in the next, which is exactly the pathology the quartet's methods are built to expose rather than to assume away.

Taken together these properties define the stance: the honest default estimand on public administrative data is a measured quantity or a bounded negative, and any causal claim must earn its identification against data structure that is actively working to counterfeit it. This is not scepticism for its own sake. It is the specification against which the rest of the methodology is engineered.

## 3.2 The quality architecture: a seven-stage backbone for trustworthy claims

If the stance says what to aim for, the architecture is how the programme makes the surviving claims believable to a reader who assumes they are wrong. It runs as seven stages, each of which can send a paper backwards, and its distinctive property is that authority within it is subordinate to evidence.

The first stage is a real-data pipeline. Every number in every paper is computed from the primary register itself, at full population where feasible: the entire 56-event census of Great Britain supplier failures in UK-2 reconciled to National Audit Office counts, the 23.6 million-certificate EPC register enumerated for UK-5's identification check, the 48.6 million-loan Freddie Mac panel across 107 quarters for three of the methods quartet and a seeded, reproducible 856,000-loan sample of the same panel for the fourth. Nothing is illustrative or simulated unless it is labelled as such.

The second stage is an independent quality-assurance audit that reproduces every reported number from the computed results before a manuscript may cite it, and that is required to name the single statistic carrying the paper's abstract and to attack it first against the two most obvious confounds in the paper's own data. This rule, that rigour must be aimed at the load-bearing claim rather than at whatever is most tractable, is the most portable lesson the programme produced, and it came from a failure: UK-12's construction work was careful but never tested its headline against the obvious off-gas-heating confound, and the headline did not survive when it finally was.

The third stage requires that the manuscript be written from the computed results only. Prose cannot run ahead of the tables; a sentence claiming an effect must point to a number the audit has already reproduced. This is what forced UK-7 to retreat from the credit-risk language of its earlier framing to the revenue facts it actually measured.

The fourth stage is dedicated verification, in two independent passes. A reference-verification pass checks that every citation supports the specific claim attached to it, which forced the correct citation of record for a green-arrears finding across three papers and normalised rather than silently altered dashes inside published titles. A nearest-neighbour novelty search asks explicitly who has already done this, with this data, and it is why the methods quartet states its novelty as narrowing rather than wide, naming the near neighbours (a 2026 temporal-evaluation framework and TableShift for UK-M2; Ye and Chen 2025 and Shivogo John 2025 for UK-M3; a semi-structured multistate delinquency model and a spatio-temporal machine-learning default model, both published in 2026, for UK-M4) rather than claiming clear water it does not have.

The fifth stage is a self-checking document converter that renders each manuscript to its submission format and verifies mechanical integrity, including the house constraint of zero em dashes, so that presentation defects cannot masquerade as substance or corrupt a quoted title.

The sixth stage is a red team of three referees per paper, each reviewing as a referee for the paper's target journal would. This is where the sharpest corrections originate: the momentum horse race demanded of UK-2, the pre-trend tests that dissolved UK-4, and, in the methods quartet, the experiment that overturned UK-M1's own mechanism claim and the red team and self-verification passes that overturned UK-M4's organising claim not once but twice.

The seventh stage is supervisor adjudication on the record where referees conflict, and its defining feature is that the adjudication is itself overruled by the evidence. The record documents at least four rulings reversed by a pipeline running the very test that might have saved a preferred claim: the UK-8 inversion-robustness ratification reversed once the near-duplicate baseline class was exposed, the cap-attribution ruling for UK-2 reversed by the momentum benchmark, the tenure hypothesis for UK-11 refuted by direct test, and UK-M1's concept-shift mechanism replaced by a covariate shift in the defaulters' feature distribution after the demanded weighted-conformal experiment. An adjudication is treated as a hypothesis until the data answers it, and agents are required to contradict it when it does. Trust in the surviving claims therefore does not rest on the seniority of any adjudicator; it rests on the fact that every claim that ships is a residue of a process built to break it, and the process's willingness to break its own rulings is the evidence that it is not merely ratifying what the author wanted.

## 3.3 The methods, and why each was chosen or abandoned

Within that architecture the individual methods were selected question by question, and their selection is coherent because each was chosen to match an estimand the stance had already certified as reachable, and discarded when it was not.

For the failure-timing questions the natural instrument is a hazard model. UK-2 estimates a population Poisson hazard of supplier failure against the margin between the regulated price-cap allowance and contemporaneous wholesale cost, following the discrete-time and hazard-based tradition in default and failure modelling (Shumway, 2001; Allison, as codified for discrete-time survival by Singer and Willett), and reports a hazard ratio of 2.73 per 500 pounds per year of margin compression that survives excluding the entire crisis window at 1.66 to 1.68. The method was retained because failure timing against a time-varying covariate is exactly what a hazard model identifies, and because the estimand, an association between margin depth and failure intensity, is one the register can bear. Where the same family could not identify the intended object it was refused: UK-1a declines the discrete-time hazard its efficiency question invites, because the register publishes no dissolved firms and the risk set is therefore undefined, and it presents an association among survivors instead. The consistency is the point. The same modelling instinct is applied in one paper and explicitly withheld in another for a reason internal to the data.

For the policy-effect questions the programme reached, in sequence, for difference-in-differences, triple-difference, and regression discontinuity, and the instructive results are the ones where these designs failed. UK-4, the withdrawn green-redlining paper, ran three successive identification strategies (a Minimum Energy Efficiency Standard event study, a naive announcement difference-in-differences, and the theoretically motivated triple-difference the referees themselves demanded) and all three failed a pre-trend test, the triple-difference at F(24) = 7.62, with the apparent credit effect dissolving into cheaper northern houses under a house-price control drawn from the paper's own panel. The supervisor's ruling that deferral could not rescue it, because the failure was structural rather than a matter of an incomplete post-window, is a methodological statement: a design whose parallel-trends premise is violated in the pre-period does not become valid with more data. UK-11 shows the softer version of the same discipline surviving into a shipped paper. Its within-authority difference-in-differences estimate of negative 1.76 percentage points per 100 measures per 1,000 households halves under region-by-year fixed effects and becomes a precise null on pre-determined controls (positive 0.08, p = 0.69, interval negative 0.30 to positive 0.45), and the decisive move is that this null's interval excludes the entire band that definitional reclassification alone would produce (0.87 to 3.88 points, zero of 999 bootstrap draws). The design did not deliver a treatment effect; it delivered a bounded null and a reflexivity result, which is what the data could support.

Regression discontinuity enters as a Stage-0 identification check rather than as an estimator, and its most useful appearance is a refusal. UK-5's proposed Flood Re birthday discontinuity was stopped before estimation when the pipeline enumerated the full 23.6 million-certificate register and found the 2009 build cutoff falls inside an unobservable construction-age band, so the running variable cannot be cleanly located. Running the identification check, returning no, and stopping is treated as a citable result: the documented infeasibility of a widely proposed design.

For the reliability questions the programme adopts conformal prediction, and here the method selection is at its most deliberate because the naive application is precisely what the paper indicts. Split conformal prediction (Papadopoulos et al., 2002; Lei et al., 2018; Vovk, Gammerman and Shafer, 2005; Angelopoulos and Bates, 2023) delivers marginal coverage, and UK-M1 shows that on a 1 to 7 per cent base rate marginal coverage of 0.90 to 0.99 after a shock is an artefact, since a set attains it by predicting non-default while its coverage of the decision-relevant default class is near zero. The programme therefore moves to a per-class conformal threshold in the spirit of class-conditional and least-ambiguous-set constructions (Sadinle, 2019; Romano, Sesia and Candes, 2020), under which default-class coverage holds at nominal in calibration and collapses by 14 to 45 points across every regime boundary (multi-seed, at the 0.90 target: pre-crisis 0.911, GFC 0.745, post-GFC 0.533, COVID 0.440, rate-shock 0.600). Weighted conformal prediction is then used not as a repair but as a covariate-shift diagnostic: the covariate-shift weighting of Tibshirani et al. (2019) is applied to the defaulter class and recovers default-class coverage (GFC 0.769 to 0.921, matching in-regime recalibration at 0.904), which identifies the mechanism as a shift in the defaulters' own feature distribution P(x mid Y=1) rather than the concept shift the earlier draft claimed. The paper is honest that this diagnostic fits its domain classifier on a crisis-era defaulter slice and so is mechanism-identifying rather than a label-free repair, distinguishing it cleanly from label-shift correction (Podkopaev and Ramdas, 2021). Equal-reliability across credit-score bands is obtained by group-conditional Mondrian calibration in the manner of equalized coverage (Romano, Barber, Sabatti and Candes, 2020), narrowing the default-class spread from 0.617 to 0.064, and adaptive conformal inference (Gibbs and Candes, 2021) is considered as the online counterpart. Throughout, the impossibility of exact conditional coverage from finite data (Barber et al., 2021) and the behaviour of conformal methods beyond exchangeability (Barber et al., 2023) set the theoretical ceiling against which these class-conditional results are read. The method was chosen because distribution-free coverage is the right reliability language for a supervised credit model, and it was reconstructed class-conditionally because the marginal version certifies the easy majority class and conceals near-total failure on the minority.

For the explanation questions UK-M3 specifies a pre-registered evaluation battery rather than a single explainer, measuring cross-method disagreement, stability, monotonicity, recourse validity and robustness, and it draws the normative frame from the debate over whether post-hoc explanation of black boxes should be trusted at all (Rudin, 2019; Doshi-Velez and Kim, 2017) while using the standard explainers (Ribeiro et al., 2016; Lundberg and Lee, 2017) and perturbation-based evaluation (Upadhyay et al., 2021; Krishna et al., 2022) as objects of test rather than as ground truth, building on the central-bank precedent for credit explainability (Bracke et al., 2019). The battery is mapped to verbatim, page-anchored clauses of the EBA report on machine learning for IRB models and the ECB Guide to Internal Models, tying the exercise to supervisory model-risk expectations (SR 11-7). The wedge is computed on a real pre-GFC to GFC retrain, under which adverse-action recourse survives a within-regime bootstrap 83 to 94 per cent of the time but a real regime retrain only 51 to 66 per cent (scorecard 0.943 to 0.514), and the paper reports honestly that the per-instance signal is clean for the linear scorecard at about 18 sigma but noise-dominated at 2 to 6 sigma for the gradient-boosting and MLP models. The pre-specification is itself a method: it prevents the battery from being tuned to a flattering result.

## 3.4 One programme, not a toolbox

These methods are coherent because they answer to the same stance and pass through the same architecture. Hazard modelling, difference-in-differences and its triple-difference extension, regression-discontinuity identification checks, split and class-conditional and weighted conformal prediction, adaptive conformal inference, and a pre-registered explanation battery are heterogeneous as techniques, but they are homogeneous in purpose: each is deployed to reach an estimand the epistemic stance has certified as reachable on administrative data, each is abandoned or downgraded to a bounded negative when it is not, and each is subjected to a seven-stage process whose adjudicating authority is itself overruled by evidence. The failures are load-bearing. UK-4's dissolved pre-trends, UK-5's failed running variable, UK-1b's undefined risk set, UK-M1's overturned mechanism, UK-M4's twice-overturned headline, and UK-11's vanished treatment effect are not lapses in an otherwise clean record; they are the mechanism by which the programme converts the temptation to over-claim into the discipline to measure. The methodological contribution of the commentary is precisely this: that a public-data programme becomes trustworthy not by finding better estimators but by matching each estimator to what the data can bear and building an architecture that enforces the match even against the analyst's own preferences.

---

# Chapter 4. Synthesis of the submitted works: the coherent body

## 4.1 One chain, read from the asset to the household to the model

The nine works are not nine studies of nine subjects. They are nine vantage points on a single object, which is the credit that the energy transition and the crises punctuating it reprice, viewed at successive points along the chain through which that repricing travels. A generating asset earns a cash flow; an intermediary buys and resells the energy that asset produces; a supervisor projects the losses that flow when those cash flows and margins fail; every such projection is built on an administrative join whose properties decide what any estimate can mean; and the household at the end of the chain is the unit whose hardship the transition's redistributive policy is scored against. The methods quartet then lifts the reliability question that all five UK papers confront, whether a number computed in one regime still means what it claims in the next, off the United Kingdom's registers and onto the canonical United States agency-mortgage panel, where the regime signal is large, real, and directly measurable across a quarter-century.

Reading the portfolio as a chain rather than a set is how the connective tissue becomes visible. Three threads run its length and bind the works into one argument. The first is that each surviving result is a measurement claim before it is anything else: a measured cash flow, a verified census, a quantified negative, an audited join, a demonstrated null, a class-conditional coverage number. The second is that each measurement claim carries a policy consequence that the measurement, and only the measurement, licenses: a project-finance risk profile, a supervisory attribution, a scenario's informational value, an audit protocol, a Goodhart verdict on a subsidy, a redefinition of the reliability target for regulated credit models. The third is that each claim is reached through a method hardened against a specific pathology in the data before the number could be trusted, and that in several cases the hardening changed the claim. The chain is therefore also a catalogue of data pathologies and the disciplines that answer them, and that catalogue is the doctoral contribution in operational form.

One structural hinge recurs at every link and makes a set of energy-and-credit papers cohere as credit-risk scholarship rather than sector description. Carney (2015), addressing Lloyd's of London, framed climate financial risk as a tragedy of the horizon: the costs fall beyond the planning horizons of the actors who could act on them, so the market underprices them until they arrive. The accounting apparatus that governs how banks provision against credit losses, IFRS 9, answers the same horizon problem in the opposite direction, requiring a lifetime probability of default for exposures whose credit risk has deteriorated and so forcing a multi-decade view into a present impairment number. The transition, and the crises that accompany it, is precisely the event that arrives inside that lifetime horizon and revalues it. Every paper sits on some version of this mismatch. UK-7 measures a revenue stream whose contract runs fifteen years while its financing was underwritten against a price world that has already moved; UK-8 confronts a thirty-year impairment projection with four years of realised outcomes; UK-M1 conformalises a lifetime-PD survival band and finds it inherits an imbalance pathology that a short-horizon marginal metric conceals. The horizon mismatch is the reason a credit number computed today can be reliable and wrong at once, and it is the analytical spine that the class-conditional reliability finding eventually formalises.

## 4.2 The asset: revenue risk where the transition is actually measurable

The chain begins where the transition physically happens, in the assets that decarbonise the electricity system, because that is where its imprint on credit first becomes a cash flow. Renewable generation in Great Britain is financed disproportionately through non-recourse project finance, which means the credit-bearing entity is a special-purpose vehicle whose only asset is a revenue contract and whose credit quality is governed entirely by how that contract behaves across a price cycle. "When the Wind Pays Back" (UK-7) constructs, from the settlement record of the Low Carbon Contracts Company, the first realised national-scale account of how a two-way Contract for Difference performs across such a cycle, and its findings are contract facts rather than model outputs. An entire auction vintage declined its own contract: none of the twenty-two Allocation Round 3 awards had activated, and the plants behind them earned a measured merchant premium of 40.5 million pounds, bounded between 40.5 and 66.4 million, while their contracts lay dormant. That is an option exercised in the open, and it is the transition's revenue risk made visible at the exact point where it is measurable. Capture ratios for CfD wind fell from about 1.00 to 1.02 in 2017 and 2018 to 0.88 to 0.92 in 2024 to 2026, a decline that runs through the measured output-price covariance rather than the price level, and the negative-price carve-outs that were absent while the 2017 to 2019 vintages were being financed cost 111 hours of lost payment in 2025. One legal template spanned opposite economic instruments, with 2025 realised strike-minus-capture gaps running from positive 130.55 to negative 2.95 pounds per megawatt hour.

The literature on renewable market value gives these facts their credit meaning. Declining capture as penetration rises is the value-deflation mechanism that Hirth (2013) formalised and that Grubb and Newbery (2018) traced through British policy, and Fabra (2023) situates the two-way CfD as the instrument designed to insulate revenue from exactly that deflation. What UK-7 adds is the realised record of how far that insulation actually reaches and where it leaks, which is the information a project-finance lender needs and which no ex ante scenario supplies.

The discipline that makes UK-7 a doctoral contribution rather than a sector note is what it declines to claim, and that decline is the first instance of the portfolio's governing pattern. The paper's earlier framing promised credit metrics, debt-service-cover sensitivities and the like, that its own analysis never computed, and all three red-team referees converged on the over-promise. The adjudication required the paper to retitle around what it measures, to quantify the deferral premium from data already in hand, and to treat any debt-service-cover figure as an explicitly labelled illustration that must never be read as a realised credit outcome. The paper now maps its measured revenue facts onto project-finance mechanisms and stops. This is the transition reshaping credit risk observed at the cash flow, with the credit inference left as scoped further work, and every table survived independent recomputation without a single number breaking. The measurement is the claim; the credit consequence is what the measurement licenses; and the method was hardened by refusing to state more than the settlement record can bear.

## 4.3 The intermediary: solvency under a backward-priced margin

One link down the chain, the energy the asset produces is sold to households by a retail supplier, and the supplier is the intermediary whose solvency the same price regime governs. "Backward-Priced Revenue Rigidity and Energy-Supplier Failure" (UK-2) assembles and verifies a census of fifty-six Great Britain supplier-failure events over 2016 to 2025, reconciled exactly to National Audit Office counts and correcting two errors that propagate through widely cited secondary lists. Failure was extraordinarily concentrated in time: the seven months from August 2021 to February 2022 hold 51 per cent of domestic failures against 5.57 per cent of the supplier-months at risk, a rate 17.6 times that of the rest of the decade. In population Poisson hazard models the failure hazard tracks the margin between the regulated price-cap allowance and the contemporaneous wholesale cost, not the price level, at a hazard ratio of 2.73 per 500 pounds per year of margin compression, and, decisively, the gradient survives excluding the entire crisis window at 1.66 to 1.68 with p below 0.001. The hazard-based reading of failure has a long lineage in credit research, from Shumway (2001) on the superiority of hazard over static models to the retail-energy market analyses of Littlechild (2019) and the entry dynamics documented by Hortacsu et al. (2017); UK-2 supplies the first population hazard estimate for the failure event itself.

UK-2 is where the reliability-under-regime-change concern that dominates the methods quartet first appears inside a substantive UK paper, and its adjudication record is the portfolio's clearest early case of evidence overturning a preferred claim. The obvious story, and the one the paper began with, attributed the failures to the price cap: a statutory allowance set backward against stale wholesale costs squeezed suppliers when spot prices spiked. The red team demanded a horse race between that cap-squeeze account and a cap-free price-momentum benchmark, and the supervisor's first ruling held that the regulatory allowance was the dominant lever. The pipeline then ran the test and overturned the ruling with its own output: momentum fits at least as well in every specification, including within the cap era alone, and the allowance's regulatory-specific residual carries no hazard signal at all, at a hazard ratio of 0.90 with p equal to 0.70. The corrected claim is sharper and more defensible than the one it replaced: the mechanism is backward-priced revenue rigidity, of which the statutory cap is one instance and not the privileged cause, so a fixed-tariff book carrying no cap at all faces the same dynamics. A homogeneous-hazard premise that the paper's own data violate, fourteen, two and one failures at essentially the same margin depth, is resolved by composition: the margin bites hardest when the pool of thinly capitalised entrants is large, and that pool was empty by the first quarter of 2022.

The consequence for the chain is that the intermediary link generalises the asset link's lesson and adds a new pathology. The asset paper hardened its claim by refusing an inference the data could not support; the intermediary paper hardened its claim by running the confound the referees named and letting the confound rewrite the mechanism. The surviving contribution is a first peer-reviewed hazard estimate of a consensus market mechanism, corrected in its causal attribution, and the correction is what makes the estimate trustworthy rather than merely plausible.

## 4.4 The supervisor: does the apparatus that anticipates transition losses carry information?

The asset and the intermediary are where transition credit losses originate. The supervisor is the actor charged with anticipating them, and the third link turns the portfolio's question on the supervisory apparatus itself. The Bank of England's 2021 Climate Biennial Exploratory Scenario published projected thirty-year credit-impairment changes for seven climate-vulnerable sectors under a Late Action pathway, and no such projection had ever been confronted with a realised credit outcome. "Backtesting a Supervisory Climate Stress Test" (UK-8) supplies that first confrontation, using the 2021 to 2024 energy crisis as a partial, imperfect realisation of a disorderly-transition shock: a sudden, large, persistent repricing of fossil energy inputs. Working from record-level Insolvency Service data reconciled to the last digit against published official statistics, the paper asks whether the CBES Late Action sectoral ranking was informative about near-term insolvency. The answer is a disciplined negative. Every point estimate of the rank correlation is negative but none is significant, at Spearman rho equal to negative 0.32, n equal to 7, exact null probability 0.249, and the sign is not robust, reversing to positive 0.14 under sector-specific pre-trend counterfactuals and to positive 0.04 on insolvency rates per active company. The aggregate excess was large and positive at 33.4 per cent, but it fell on low-energy-intensity consumer services rather than the flagged energy-intensive industries, because targeted fiscal support shielded exactly the sectors the scenario had ranked as most vulnerable.

This is the paper's structural contribution, and it is the point at which the horizon mismatch of Carney (2015) acquires an operational corollary. Any scenario that projects sectoral losses while omitting the fiscal reaction function will systematically misorder net-of-policy outcomes, because the state intervenes precisely where the scenario points. The green-swan framing of Bolton et al. (2020), that climate risk is characterised by radical uncertainty which backward-looking models cannot price, is here given a sharper and more testable edge: the uncertainty is not only about the physical and transition shock but about the endogenous policy response that redistributes the shock's incidence across sectors after the scenario is fixed. Backtesting frameworks for supervisory stress tests, developed for solvency and market-risk scenarios, presuppose an informative baseline against which realised outcomes can be scored; UK-8 shows that for a climate scenario the baseline is entangled with a fiscal response the scenario does not model, which is the endogenous-policy blind spot.

The adjudication for UK-8 is the portfolio's clearest instance of the supervisory layer of the verification process being overruled by evidence. An earlier ruling had ratified that the rank inversion was robust in direction and instructed the manuscript to lead with it. The red team showed, and the supervisor's own correction concedes in the first person, that the inversion is robust only within the near-duplicate class of baselines the paper first computed, and that running one test six ways is not replication. The paper is now what the evidence supports: a reusable validation protocol carrying a quantified negative, with the honest floor stated in the abstract, that the compulsory-liquidation margin closest to what CBES actually projects gives rho of about negative 0.04, indistinguishable from no information. The digitisation apparatus that renders the Bank's published chart into machine-readable form was stress-tested to exhaustion, and the minimum adjacent rank gap of 2.01 percentage points makes the ordering invariant to the stated extraction error, so the negative cannot be dismissed as a measurement artefact. The supervisor link thus delivers a quantified negative about supervision, hardened against the two pathologies most likely to fake it, chart-extraction error and single-test pseudo-replication, and the negative is the contribution.

## 4.5 The measurement substrate: what an address join does to every estimate above it

The three links so far each rest, implicitly, on the ability to attach an economic fact to an economic entity through administrative data. UK-8 attaches insolvencies to sectors; any firm-level extension of UK-2 or UK-7 would attach a premises or a plant to a company. "The Registered-Office Artefact" (UK-1a) is the paper on which that ability is examined, and it is therefore the substrate beneath the whole chain rather than another link in it. It measures what happens to an estimate when a firm register is joined to place-based administrative data through the postal address. Joining 1.3 million non-domestic Energy Performance Certificates to the 5.7 million-company Companies House register and regressing insolvency on premises efficiency inverts the expected gradient: firms at the most efficient premises appear more likely to be in an insolvency process, with a naive band-A coefficient significant at a probability of about 1e-77. The cause is that the registered office need not be the trading address. 60.5 per cent of companies share their registered address with at least one other, and a single address hosts 75,522 of them.

The sharpened mechanism, established after the red team, is not concentration alone but reverse causality. The insolvency-rate curve by address concentration is a non-monotone inverted U, at 0.86, 0.92, 1.33, 1.79, 4.95 and 0.25 per cent across the concentration bands, and the inversion is driven by insolvency practitioners' mid-sized offices, to which a failed company's registered office migrates on the appointment of an office-holder. The address is insolvent by construction of the field, and 74.1 per cent of unfiltered insolvency events sit at addresses that are insolvent by that construction; the outcome has moved the regressor. The adjudication confirmed the finding three ways, corrected the mechanism the paper had originally told backwards, and forced a second lesson that generalises across the whole portfolio: the naive model's headline significance was an artefact of treating firms that share one premises as independent observations. Under address clustering the naive coefficient collapses, its probability moving from about 1e-77 to 0.08, while the filtered model survives, with band-F odds 2.03 times band C on a premises-clustered interval of 1.38 to 3.00.

Two features make UK-1a the keystone of the chain rather than a technical aside. First, it presents the surviving gradient as an association among survivors and not as a hazard, because the register publishes no dissolved companies, so the survival design a researcher would want is not identified with data that exists today. Stating what cannot be identified, and why, is itself the contribution, and it is the same structural humility that blocked the sibling design UK-1b for the identical missing-dissolutions reason. Second, the audit protocol it yields, screen registered-office concentration before any firm-to-premises join, cluster on premises, and refuse the survival reading the register cannot support, is the procedure on which the credibility of every firm-level estimate elsewhere in the portfolio depends. The measurement substrate is where the portfolio proves that its numbers are attached to the entities it claims, and where it demonstrates that a naive join can invert a sign by seventy-seven orders of magnitude of apparent significance if the pathology is not screened.

## 4.6 The household: an indicator that cannot validate the policy it scores

At the end of the chain is the household whose hardship the transition's redistributive policy is meant to relieve, and "Retrofitting the Metric" (UK-11) is the portfolio's sharpest demonstration that a policy conclusion can be reached entirely through a measurement argument. England's official fuel-poverty indicator, Low Income Low Energy Efficiency, counts a household as fuel-poor only if its dwelling sits below energy-efficiency Band C, and the Energy Company Obligation is the subsidy whose function is to raise that band. When the instrument acts on a constitutive term of the measure that scores it, the subsidy improves the indicator partly by construction, and whether it relieves the underlying deprivation becomes a question the indicator cannot answer. The paper names this configuration metric-embedded treatment and quantifies it on an open panel of 296 English local authorities linking 3.64 million ECO measures to official fuel poverty and possession claims. Delivery is strongly targeted, correlating at 0.70 with deprivation. A within-authority estimate of negative 1.76 percentage points per 100 measures per 1,000 households halves under region-by-year fixed effects and, on controls fixed before delivery began, becomes a precise null at positive 0.08, p equal to 0.69, with a 95 per cent interval of negative 0.30 to positive 0.45. Crucially, that null's interval excludes the entire band that pure definitional reclassification alone would produce, 0.87 to 3.88 percentage points, with zero of 999 bootstrap draws falling inside it: the published local rate registers less movement than mechanical reclassification would require, and the hardship question cannot be adjudicated at this resolution, because detection would need treated households' claims to fall by 49 to 245 per cent of plausible baselines.

The result is a reflexivity theorem in the tradition that runs from Boardman (1991) and Hills (2012) on the construction of fuel-poverty measures to the Goodhart-law reading of targets: a naive evaluation of a targeted programme recovers targeting rather than effect, and an efficiency-conditioned indicator is structurally incapable of validating the efficiency subsidy scored against it. The adjudication trail is the densest in the portfolio and cuts both ways. The first red team invalidated the local-level causal narrative and forced the region-by-year test, which killed the headline evaluation claim outright; the evaluation paper was ruled dead and the measurement paper real, so ECO may no longer be said to reduce official fuel poverty. A second ruling caught the pipeline burying two surviving positive coefficients under a fragility label applied to a whole table, enforcing the symmetry rule against the paper's own convenience, and recorded the supervisor's own tenure hypothesis being refuted by direct test. A third moved the headline null onto clean, pre-determined controls after discovering that 55 per cent of the ECO stock predated the supposed baseline, and made the factual correction that the analysis is England-only rather than Britain-wide. The paper that results generalises to every efficiency-conditioned energy-poverty metric, a configuration European buildings policy is now assembling, and closes the UK chain with the same signature as the four links above it: a measured null, hardened against the reclassification pathology that would otherwise have manufactured a spurious effect, carrying a policy consequence the measurement alone can license.

## 4.7 The methods quartet: generalising the reliability question to the mortgage panel

The five UK papers share a single unstated worry. Each computes a number in one regime, an efficiency gradient, a failure hazard, a scenario ranking, an address-screened odds ratio, a subsidy null, and each must ask whether that number still means what it claims when the regime changes. The UK registers can pose that worry but cannot resolve it cleanly, because their regime variation is confounded, sparse, or saturated by policy. The methods quartet lifts the worry onto a substrate where the regime signal is large, real, and directly measurable: the Freddie Mac Single-Family Loan-Level Dataset, 1999 to 2025, partitioned into six vintage regimes whose full-population default rates move roughly fourfold across the cycle, 10.55 per cent in the global-financial-crisis vintages against about 2.6 per cent in the calm eras, with the 0.98 per cent COVID reading a CARES-Act forbearance measurement confound rather than genuinely low risk. Three of the four papers use the near-complete population, 48.6 million loans across 107 origination quarters; the fourth draws a fixed, seeded sample of the same panel to make a full multistate specification tractable. This is the same question the UK papers ask, how a macroeconomic regime reshapes credit risk and what it takes to measure that honestly on public data, carried onto twenty-five years of real administrative data at national scale, and it is the portfolio's strongest-grounded evidence for exactly that reason.

UK-M1 ("Marginal Coverage Is Not Reliability", target EJOR) is the quartet's sharpest measurement result and the point at which the portfolio's reliability worry becomes a formal redefinition of the reliability target. Split-conformal probability-of-default sets, calibrated on a calm pre-crisis era in the distribution-free tradition of Papadopoulos et al. (2002), Lei et al. (2018) and Vovk, Gammerman and Shafer (2005), keep their marginal coverage and even over-cover across the 2008, post-crisis, COVID and 2022 regimes, rising from 0.90 to as high as 0.99. This is an artefact of a 1 to 7 per cent base rate: a set attains marginal coverage by predicting non-default, while its coverage of the default class, the decision-relevant object, is essentially zero. Under a per-class threshold in the sense of Sadinle, Lei and Wasserman (2019), default-class coverage holds at nominal in the calibration era and collapses across every regime boundary in both macro directions, by 14 to 45 points, with multi-seed default-class coverage at the 0.90 target running pre-crisis 0.911, GFC 0.745, post-GFC 0.533, COVID 0.440 and rate-shock 0.600; the finer orderings between crises fall within overlapping confidence intervals and are not claimed. This is the transferable finding that reframes the field's reliability target from marginal to class-conditional coverage, and it is a measurement point of exactly the kind the UK papers produce: a metric everyone reports is satisfied by the easy majority class and conceals near-total failure on the minority default class.

The mechanism behind the collapse is where the quartet's verification discipline matches the UK record and, in one respect, exceeds it. The paper's earlier draft attributed the collapse to concept shift, reasoning that weighted conformal did not repair marginal coverage. A red-team referee showed that this tested the wrong object, and the demanded experiment overturned the mechanism claim: weighted conformal in the covariate-shift construction of Tibshirani et al. (2019), run on the defaulter class, recovers default-class coverage, moving GFC from 0.769 to 0.921 and matching in-regime recalibration at 0.904. The failure is therefore a covariate shift in the defaulters' own feature distribution, crisis defaulters being prime-looking loans unlike their pre-crisis counterparts, which is the class-conditional analogue of the covariate-shift and label-shift vocabulary of Quinonero-Candela et al. (2009) and Moreno-Torres et al. (2012). The paper is honest that this diagnostic fits its domain classifier on a crisis-era defaulter slice and so uses the same in-regime information as recalibration: it identifies the mechanism rather than supplying a label-free repair. The practical repair is in-regime recalibration on about 2,000 loans, roughly 140 realised defaults, and group-conditional calibration in the manner of Romano, Barber, Sabatti and Candes (2020) equalises default-class coverage across credit-score bands, narrowing the spread from 0.617 to 0.064. A conformalised lifetime-PD survival band inherits the same imbalance pathology and is reported as a limitation, which is where the horizon mismatch of Section 4.1 returns: the lifetime-PD object that IFRS 9 demands is exactly the object on which a short-horizon marginal metric is most dangerously reassuring.

UK-M2 ("CreditShift", target International Journal of Forecasting) turns the UK-M1 finding into shared infrastructure, and in doing so instantiates the portfolio's public-data epistemics at the level of a released artefact. It is the first released, versioned, multi-crisis regime out-of-distribution benchmark for credit default, a gap the field has left open because credit has no WILDS (Koh et al., 2021) or TableShift (Gardner et al., 2023) analogue and TableShift's single credit task is a non-temporal split. Because the dataset licence forbids redistributing rows, the benchmark ships as a licence-compliant build recipe, a deterministic split rule with a baseline zoo and a decay suite, reproducing byte-identically from a licensed download, which is the reproducibility discipline of the whole programme rendered as an object other researchers can run. Across all five baselines, logistic regression, gradient boosting, MLP, XGBoost and LightGBM, class-conditional default-class coverage decays across every regime boundary while marginal coverage rises, often where AUC barely moves. The paper's second contribution is to separate two failures the field conflates: calibration decay and coverage decay are distinct, needing distinct repairs, because recalibration fixes the expected calibration error but, under a stale conformal threshold, wrecks the prediction sets, a conformal re-fit fixes coverage but not calibration, and only doing both fixes both. A robustness-aware leaderboard places the three boosted trees ahead of logistic regression and the MLP, though no model is robust in absolute terms, which updates the Lessmann et al. (2015) benchmarking tradition for the regime-shift setting. The paper is honest that its novelty is narrowing, with a 2026 temporal-evaluation framework and TableShift as near neighbours, and that the daylight it claims is the released multi-crisis artefact itself.

UK-M3 ("Explanations a Supervisor Can Test", target EJOR) carries the quartet into the supervisory-explainability question and so returns the chain to the supervisor link of Section 4.4, now on the model rather than the scenario. It specifies a pre-registered evaluation battery, cross-method disagreement, stability, monotonicity, recourse validity and robustness, mapped to verbatim page-anchored clauses of the EBA report on machine learning for IRB models and the ECB Guide to Internal Models of July 2025. The wedge is computed on a real pre-GFC to GFC regime retrain rather than a within-dataset stub: adverse-action recourse computed under the pre-GFC model survives a within-regime bootstrap retrain 83 to 94 per cent of the time but a real GFC regime retrain only 51 to 66 per cent, with the scorecard's recourse-survival falling from 0.943 to 0.514, the effect persisting under a threshold-neutralised variant matched on reject rate, explanation stability dropping, and the top adverse-action driver flipping from credit score to interest rate. This is recourse robustness under retraining, an axis the explainable-AI evaluation literature has left least covered even as it debates post-hoc explanation itself, from the interpretability-first challenge of Rudin (2019) to the central-bank credit application of Bracke et al. (2019). The paper is honest about where the signal is clean and where it is not: the per-instance recourse-invalidation signal sits about 18 sigma above the bootstrap baseline for the linear scorecard but is noise-dominated at roughly 2 to 6 sigma for the gradient-boosting and MLP models, and it reports this rather than smoothing it; and because the dataset carries no protected attributes, its adverse-action reasons are observable features only, which bounds the fairness claim honestly. The contribution is the specific combination mapped to EU supervisory text, with recourse robustness under retraining as its distinguishing axis.

UK-M4 ("What a Multistate Mortgage Model Can Learn from Public Loan-Level Data, and What It Cannot", target the International Journal of Forecasting) is the quartet's fourth paper, and it takes up the survival extension the other three leave open by replacing the single default label with a full six-state transition structure, current, early delinquency, serious delinquency, forbearance or modification, prepayment and credit event, estimated by three model families on a seeded sample of 856,000 loans and 45,643,356 monthly transitions drawn from the same panel. It set out to show the same duality the rest of the portfolio has already demonstrated, that a model can look reliable on a pooled statistic while failing on a conditional one, and its first draft found exactly that: pooled calibration passing in every regime while the transition out of forbearance failed by a factor of sixteen. That headline did not survive the programme's own gates, and it did not survive them once. A red team and an independent panel audit showed, first, that the borrower-assistance field defining most of the forbearance state records zero loan-months before 2014 and the payment-deferral flag zero before 2016, so the apparent change in the state's composition across the financial crisis is substantially a change in what the data recorded rather than in what borrowers did; second, that the state's calibration-era duration is degenerate, every year before 2014 having a maximum forbearance spell of one month, so evaluating it on pandemic spells of up to twenty-five months is extrapolation beyond covariate support rather than measured drift; third, that the gradient-boosted hazard on which the headline rested collapses to near-chance discrimination in exactly the regimes where the calibration collapse was measured, 0.448 post-crisis and 0.499 in the pandemic, so its calibration statistic described the drift of a near-constant; and fourth, that the same conditional miscalibration already appears in a held-out in-distribution control before any regime changes, and on the credit-event transition improves rather than worsens out of regime. The paper was rebuilt around these four constraints, plus the one positive result they leave standing, that the high-volume transition from current to early delinquency discriminates at 0.745 to 0.843 for every family across two crises and a rate shock, with a calibration index moving by at most 0.0008 for the boosted family. A second draft, written after that rebuild, then committed the identical class of error in miniature: it generalised the boosted model's chance-level discrimination on the rare transitions into a claim that the covariate set itself carries no signal about them. The programme's own verification pass refuted this from its own stored output, a neural hazard on the identical rows reaches an area under the curve of up to 0.757 on the same credit-event transition, and the claim was corrected to what the paper now argues explicitly, that discrimination is estimator-dependent and must be checked across families before a null is asserted about the data.

UK-M4 is, in this respect, the sharpest instance in the portfolio of the claim Chapter 5 develops formally. UK-4, UK-5 and UK-12 were discontinued because no honest repair of their headline existed once the programme's gates found the defect. UK-M1's mechanism claim was corrected once, by a single referee-demanded experiment. UK-M4 is the only constituent work whose organising claim was destroyed twice by the programme's own architecture and rebuilt, stronger, both times, its two abandoned headlines reported candidly in its own appendices rather than quietly dropped.

## 4.8 What the chain adds up to

Read as a chain, the nine works make an argument no one of them makes alone. From the asset to the household, the UK papers show that the transition's imprint on credit is measurable at each link and that the defensible product there is a measured quantity or a disciplined negative rather than the causal effect the register invites; the substrate paper proves that the numbers above it are attached to the entities they claim, and specifies the audit that keeps them so. The methods quartet then takes the reliability worry running through all five UK links and resolves it on a substrate clean enough to bear the resolution, redefining the reliability target for regulated credit models from marginal to class-conditional coverage, releasing the benchmark that lets the field test that target, mapping the resulting model-risk axis to the supervisory text that will govern it, and, in its fourth paper, carrying the same resolution from a single default label onto the full transition structure a lifetime model actually requires, where it finds one transition that supports the resolution and several that do not, and reports both candidly. The connective tissue is uniform along the whole length: every surviving claim is a measurement claim, carrying a policy consequence the measurement licenses, reached through a method hardened against the one pathology, over-promise, cap-attribution, single-test pseudo-replication, address concentration, mechanical reclassification, base-rate coverage inflation, redistribution across rows, within-dataset retrain stubs, single-estimator generalisation, that would otherwise have faked it. The horizon mismatch that Carney named binds the two ends: the transition arrives inside the lifetime horizon that IFRS 9 forces into a present number, and the class-conditional collapse of UK-M1 is the formal statement of why a number computed for that horizon can be reliable by the field's standard metric and near-worthless on the class that matters. That is the coherent body: one credit chain, measured honestly at every link, and one reliability standard, redefined where the data could bear it.

---

# Chapter 5. Original contribution to knowledge, significance and impact

A PhD by publication is assessed on whether the portfolio, read through its
commentary, makes an original contribution to knowledge that a reader can name,
defend and cite (QAA, 2020; Jackson, 2013). The temptation in a portfolio built
from seven outlets is to let the contribution dissolve into a list, one
finding per paper, and to present coherence as a matter of shared subject matter.
That is not the claim this thesis makes. The subject matter is shared, credit
risk under the energy transition and the crises that punctuate it, but the
original contribution is not a fact about that subject; it is a pair of load-
bearing claims about how the subject can be known at all from public data, and
each of the nine works is evidence for one or both. This chapter states the two
claims explicitly, then establishes their significance through the standing of
the outlets, their currency for policy and practice, and the reusable artefacts
the programme leaves behind.

## 5.1 The first original claim: measurement and the disciplined negative, not the causal effect the data invite

The first contribution is methodological and it is general. With large public
administrative data the defensible empirical contribution is honest measurement
and the disciplined negative, secured by an adversarial-verification
architecture, rather than the causal effect that the same data appear to offer.
This is not a counsel of caution dressed up as a finding. It is a claim with a
specific evidentiary structure, and the programme earns it in two ways that a
single paper cannot: by the pattern of what died against what survived, and by
the record of the programme overruling its own authorities when the evidence
required it.

The claim is visible first in the attrition. Public registers are built for
administration, not inference; they record legal rather than economic entities,
publish survivors and omit the dead, carry attributes whose meaning shifts across
an address or a fuel type or a lodgement year, and are saturated by the very
policy responses one wishes to isolate. When a design leaned its headline on a
causal counterfactual that these features could not support, the claim did not
survive contact with the data's own structure. The green-redlining study ran
three successive identification strategies, event studies around the Minimum
Energy Efficiency Standard, a naive announcement difference-in-differences, and
the theoretically motivated triple-difference the referees themselves demanded,
and all three failed the same pre-trends test, the last at an F-statistic of 7.62
on twenty-four restrictions, with the apparent credit contraction dissolving into
cheaper northern houses under a house-price control drawn from the paper's own
panel. A second design lost not only its causal but its descriptive limb when its
headline cross-area non-correlation turned out to be an off-gas artefact and a
Simpson's paradox across twenty-two Welsh authorities, its distress contrast
evaporating under a single region dummy. In both cases the part that could not be
identified was precisely the causal or cross-sectional rank claim, and the
construction work beneath it was sound. The lesson that generalises, and that the
programme adopted as a standing rule, is that rigour aimed at a component that was
never under threat is not rigour: a paper must first name the single statistic
that carries its abstract and attack that statistic against the two most obvious
confounds in its own data.

The claim is equally visible in what survived, because in every surviving case
the object that lived through the attack was a measured quantity or a quantified
negative, not an estimated causal effect. The registered-office study ships a
measured artefact, the inversion of the insolvency-on-efficiency gradient that
appears at a p-value near ten to the minus seventy-seventh and collapses to 0.08
the moment firms sharing a premises are no longer treated as independent, together
with the surviving filtered association (band F odds 2.03 times band C, premises-
clustered interval 1.38 to 3.00) and an audit protocol for firm-to-premises
address joins; it explicitly refuses the survival design it cannot identify,
because the register carries no dissolved companies. The supplier-failure study
ships a verified census of fifty-six Great Britain failures reconciled to the
National Audit Office and a hazard association (2.73 per five hundred pounds per
year of margin, surviving exclusion of the crisis window at 1.66 to 1.68), and it
withdrew the cap attribution the instant a cap-free momentum benchmark matched it.
The Contracts for Difference study ships measured contract cash flows, a deferral
premium of 40.5 million pounds bounded to 66.4 million and capture ratios falling
from about 1.00 to 1.02 in 2017 and 2018 to 0.88 to 0.92 in 2024 to 2026, and
declines to compute the credit metrics its title once promised. The stress-test
backtest ships a reusable validation protocol and a quantified negative (Spearman
rho negative 0.32, n equals seven, exact P equals 0.249), stating in its own
abstract that an ordinal test on seven sectors cannot separate an uninformative
ranking from an anti-informative one. The fuel-poverty study ships a demonstrated
null (positive 0.08, p equals 0.69, interval negative 0.30 to positive 0.45)
whose interval excludes the entire band that definitional reclassification alone
would produce, and a reflexivity result naming the indicator structurally
incapable of validating the policy it scores. A null with a confidence interval,
a rank correlation with an exact permutation p-value, and a minimum-detectable-
effect calculation are all statements a register can support; a clean
counterfactual for a national policy shock at local-authority resolution, in the
presence of a saturating fiscal response, generally is not.

What raises this from a description of the portfolio to an original methodological
claim is the second body of evidence: the programme repeatedly overruled its own
supervisor and its own red team when a demanded computation contradicted a
preferred ruling, and it did so on the record. A supervisory ruling that the
stress-test rank inversion was robust in direction was reversed when the referees
showed that running one test six ways within a near-duplicate class of baselines
is not replication, and the honest floor, a rank correlation near negative 0.04 on
the margin closest to what the scenario actually projects, was written into the
abstract. A ruling that the regulated price-cap allowance was the dominant lever
of supplier failure was overturned by the momentum horse race, after which the
allowance's regulatory-specific residual carried no hazard signal at all (hazard
ratio 0.90, p equals 0.70) and the claim narrowed to backward-priced revenue
rigidity, of which the cap is one instance and not the privileged cause. A
supervisory tenure hypothesis in the fuel-poverty work was refuted by direct test
and the refutation recorded rather than smoothed. Most consequentially for the
methods contribution, a red-team referee on the conformal paper showed that its
pre-registered concept-shift mechanism had been tested against the wrong object,
and the demanded experiment overturned the mechanism: weighted conformal applied
to the defaulter class recovered coverage (from 0.769 to 0.921 in the global-
financial-crisis regime, against an in-regime 0.904), locating the failure in a
covariate shift of the defaulters' own feature distribution rather than in concept
drift. The programme reports, rather than conceals, that this diagnostic fits its
domain classifier on a crisis-era defaulter slice and therefore identifies the
mechanism rather than supplying a label-free repair.

Sharper still is the multistate mortgage paper, because there the reversal was
not one adjudication but two, applied by the programme to its own successive
drafts rather than to a single preferred ruling. Its first headline, that pooled
calibration passes while the transition out of forbearance fails by a factor of
sixteen, was retracted once the programme's own red team and panel audit showed
that the failing state's defining fields did not exist before 2014, that its
calibration-era duration was degenerate, and that the model carrying the headline
did not discriminate on the transition at all. Its replacement then repeated the
same class of error in miniature, generalising one estimator's chance-level
discrimination into a claim that the data carry no signal, and a second
verification pass overturned it a second time by recovering, from the programme's
own stored output, a discriminating score on the identical rows under a different
estimator. Where UK-4, UK-5 and UK-12 were discontinued because no honest repair
of their headline existed once the defect was found, the multistate paper is the
portfolio's demonstration that a headline can be destroyed twice by the
programme's own gates and still survive, smaller and better specified, because
what remained after both retractions, four constraints on what the panel can
support and one transition it robustly can, was true and was not what the paper
had set out to claim. A methodological claim that
measurement is more defensible than causation on public data is worth little from
an author who never let the data contradict him; it is worth a great deal from a
programme whose own reversals are part of the evidence, because the discipline is
demonstrated by track record and not merely asserted.

## 5.2 The second original claim: reliability reframed from marginal to class-conditional coverage

The second contribution is specific to quantitative credit-risk methods, and it
redefines the target that a credit model under regime change is asked to hit. The
prevailing distribution-free reliability guarantee is marginal coverage: a
conformal prediction set is calibrated so that, averaged over the population, it
contains the realised label at the nominal rate (Vovk, Gammerman and Shafer, 2005;
Lei et al., 2018; Angelopoulos and Bates, 2023). On the full Freddie Mac Single-
Family Loan-Level Dataset, 48.6 million loans across 107 origination quarters and
six vintage regimes whose full-population default rates move roughly fourfold
across the cycle (10.55 per cent in the global-financial-crisis vintages against
about 2.6 per cent in the calm eras, with the 0.98 per cent COVID reading a CARES-
Act forbearance confound), marginal coverage does exactly what it promises and is
worthless for the decision at hand. Split-conformal probability-of-default sets
calibrated on a calm pre-crisis era keep their marginal coverage, and even over-
cover, across every subsequent regime, rising from 0.90 to as high as 0.99. This
is an artefact of a one-to-seven per cent base rate: a set attains marginal
coverage by predicting non-default, while its coverage of the default class, the
only decision-relevant object, is essentially zero.

The original claim is that reliability under regime change must be measured class-
conditionally to be believed, and that when it is, the guarantee fails in a
structured and diagnosable way. Under a per-class threshold, default-class
coverage holds at nominal in the calibration era and collapses across every regime
boundary in both macroeconomic directions, by fourteen to forty-five points (at
the 0.90 target, multi-seed: pre-crisis 0.911, global financial crisis 0.745,
post-crisis calm 0.533, COVID 0.440, rate-shock 0.600, with the finer orderings
between crises falling inside overlapping confidence intervals and not claimed).
Exact class-conditional coverage cannot be guaranteed distribution-free without
either a class-conditional calibration set or auxiliary assumptions (Barber et al.,
2021; Sadinle, 2019), which is precisely why the marginal guarantee is the one the
field defaults to and precisely why its silent failure on imbalanced credit data
matters. The mechanism, corrected on the record from concept shift to a covariate
shift in the defaulters' feature distribution P(x given Y equals one), is
recovered by weighted conformal in the manner of Tibshirani et al. (2019), and it
carries a repair that is operationally cheap: in-regime recalibration on about two
thousand loans, roughly one hundred and forty realised defaults, restores coverage;
and group-conditional, Mondrian-style calibration equalises default-class coverage
across credit-score bands, compressing the spread from 0.617 to 0.064 in the
manner Romano, Barber, Sabatti and Candes (2020) formalise as equalised coverage.
The programme is candid that a conformalised lifetime probability-of-default
survival band inherits the same imbalance pathology, and reports that as a
limitation rather than a contribution.

This reframing is not confined to a single estimator or a single crisis. The
released benchmark demonstrates that class-conditional default-class coverage
decays across every regime boundary for all five baselines (logistic regression,
gradient boosting, a multilayer perceptron, XGBoost and LightGBM) while marginal
coverage rises, frequently where the area under the curve barely moves, so the
pathology is a property of the reliability target and the data's imbalance rather
than of any one model. The benchmark also isolates a distinction the literature on
dataset and concept shift had left implicit for credit (Quinonero-Candela et al.,
2009; Moreno-Torres et al., 2012; Gama et al., 2014): calibration decay and
coverage decay are distinct failures requiring distinct repairs, because
recalibration corrects the expected calibration error but, under a stale conformal
threshold, wrecks the prediction sets, a conformal re-fit corrects coverage but
not calibration, and only performing both corrects both. Set against the standard
credit-scoring benchmark literature, which ranks classifiers by discrimination on
static splits (Lessmann et al., 2015), and against the general distribution-shift
benchmarks that credit has until now lacked an analogue of (Koh et al., 2021;
Gardner et al., 2023), the contribution is a shift in the object of evaluation
itself: from how well a model discriminates on average to whether its stated
reliability holds for the minority class it exists to catch, once the regime
turns. That is the sense in which the programme redefines the reliability target,
and it is a claim the twenty-five-year national-scale panel can bear.

## 5.3 Significance: outlet quality and currency

The significance of these contributions is partly evidenced, in the manner a
publication portfolio is designed to allow, by the standing of the outlets to
which the works are directed and the currency of the questions they answer
(Mason and Merga, 2018; Paltridge and Starfield, 2023). The methods quartet targets
the European Journal of Operational Research and the International Journal of
Forecasting, two papers each, the former being the outlet of the reference
credit-scoring benchmark the programme positions against (Lessmann et al., 2015)
and the latter now carrying both the released regime benchmark and the multistate
diagnostic study; the stress-test backtest targets the Journal of Financial
Stability; the four remaining UK works target Energy Economics, Energy Policy,
Ecological Economics and Data and Policy. These are not incidental placements.
Each work is aimed at the community whose standards it must satisfy, an
operational-research readership for the conformal and explainability results, a
forecasting readership for the released benchmark and the multistate diagnostic
study, a financial-stability readership for the supervisory backtest,
energy-economics and energy-policy readerships for the asset and intermediary
studies, and an ecological-economics readership for the indicator-reflexivity
result, and each is single-authored, which examiners of a publication portfolio
scrutinise most closely and which here is a strength rather than a liability,
because the intellectual responsibility for every claim, every withdrawal and
every recorded reversal rests unambiguously with one author.

The currency is immediate. The supervisory backtest is the first confrontation of
a published central-bank climate scenario, the Bank of England's 2021 Climate
Biennial Exploratory Scenario (Bank of England, 2022), with a realised credit
outcome, at a moment when climate scenario analysis has become a standing
supervisory instrument across jurisdictions (NGFS, 2021; ECB, 2022) and when the
foundational case for it rested on the tragedy of the horizon and the radical
uncertainty of green swans (Carney, 2015; Bolton et al., 2020). The methods quartet
speaks directly to the live supervisory question of how machine-learning credit
models are to be governed under the internal-ratings-based approach, mapping its
explainability battery to verbatim, page-anchored clauses of the European Banking
Authority's 2023 report on machine learning for internal-ratings-based models and
the European Central Bank's July 2025 Guide to Internal Models, and locating all
three within the model-risk-management expectations of the United States
supervisory letter SR 11-7. The fuel-poverty result lands as European buildings
policy assembles exactly the configuration it warns about, an anti-poverty metric
made conditional on an efficiency band that the flagship subsidy is designed to
raise. Currency of this kind is what makes a portfolio's contribution not merely
original but consequential now.

## 5.4 Impact: policy, practice and supervisory model risk

The programme's impact claims are deliberately scoped to what each result can
support, which is itself an instance of the first contribution. For indicator
design, the fuel-poverty study offers a transferable diagnostic and a warning:
when a policy instrument acts on a constitutive term of the metric that scores it,
metric-embedded treatment, the instrument improves the metric partly by
construction and the metric cannot in principle validate the policy, so evaluation
must move to an outcome the metric does not define, or acknowledge that the
hardship question is unanswerable at the available resolution (here, detection
would require treated households' claims to fall by 49 to 245 per cent of
plausible baselines). This generalises beyond England's Low Income Low Energy
Efficiency indicator to every efficiency-conditioned energy-poverty metric, and it
sits within a long methodological caution about how fuel-poverty indicators are
constructed and what they can bear (Boardman, 1991; Hills, 2012).

For supervisors, the stress-test backtest supplies a reusable validation protocol
and a structural warning: the endogenous-policy blind spot, whereby any scenario
that omits the fiscal reaction function will systematically misorder net-of-policy
outcomes, because the flagged energy-intensive sectors were shielded by targeted
fiscal support while the aggregate excess (positive 33.4 per cent) fell on low-
energy-intensity consumer services. This is an actionable specification lesson for
the next generation of exploratory scenarios, not a verdict on any one exercise.

For model-risk governance, the class-conditional reliability finding and the
explainability battery together offer credit-model validators a concrete change of
practice. Reliability of a probability-of-default model under regime change should
be reported class-conditionally, because a marginal coverage statistic will pass
while default-class coverage collapses; and adverse-action explanations should be
tested for robustness under a genuine regime retrain, not merely a within-sample
bootstrap, because recourse that survives a bootstrap retrain 83 to 94 per cent of
the time survives a real pre-crisis-to-crisis retrain only 51 to 66 per cent
(scorecard 0.943 to 0.514), with the top adverse-action driver flipping from
credit score to interest rate. Both map onto existing supervisory expectations
(SR 11-7; EBA, 2023; ECB, 2025) rather than proposing new ones, which is what
makes them adoptable. The programme is careful to state where the explanation
signal is clean and where it is not, roughly eighteen sigma above the bootstrap
baseline for the linear scorecard but noise-dominated at two to six sigma for the
gradient-boosting and multilayer-perceptron models, a candour consistent with the
long-running argument that high-stakes decisions may be better served by
interpretable models than by post-hoc explanation of opaque ones (Rudin, 2019;
Ribeiro et al., 2016; Lundberg and Lee, 2017; Doshi-Velez and Kim, 2017; Krishna
et al., 2022; Bracke et al., 2019).

## 5.5 Reusable public artefacts

Finally, the programme's contribution is partly instrumental: it leaves behind
public artefacts that others can use. The released benchmark is, on the programme's
evidence, the first released, versioned, multi-crisis regime out-of-distribution
benchmark for credit default, a gap the field had left open because credit has no
established distribution-shift benchmark of the kind general tabular machine
learning enjoys (Koh et al., 2021; Gardner et al., 2023), whose single credit task
is a non-temporal split. Because the loan-level licence forbids redistributing
rows, the benchmark ships as a licence-compliant build recipe, a deterministic
split rule with a baseline zoo and a decay suite that reproduces byte-identically
from a licensed download, rather than as a redistributed dataset. Alongside it the
programme releases the firm-to-premises address-join audit protocol, the
supervisory-scenario validation protocol, and the four-check diagnostic the
multistate mortgage paper distils from its own two retractions, field
availability by calendar year, calibration-era support, discrimination reported
beside calibration, and an in-distribution benchmark, all directly reusable by
researchers and practitioners facing the same administrative-data pathologies.
These artefacts convert single findings into standing infrastructure, and
infrastructure is the most durable form a methodological contribution can take.

# Chapter 6. Critical evaluation, limitations and ethics

The preceding chapter states the contribution at its strongest. A doctoral
commentary is obliged to state it at its most exposed as well, and to be specific
about what the evidence cannot bear, where referee demands were declined rather
than met, and what ethical constraints governed the work. The programme's
governing discipline, that public data supports measurement and the disciplined
negative more defensibly than causation, is not only its contribution; it is also
the source of its sharpest limitations, because the same features of
administrative registers that make honest measurement possible make many desirable
inferences unavailable. This chapter treats those limitations without softening
them.

## 6.1 The identification frontier

The programme's causal reach is bounded, and the boundary is not a matter of
sample size or estimator choice but of what the registers structurally omit. The
clearest instance is the Companies House dissolved-firm problem. The register
publishes live and recently dissolved companies but does not retain the full
population of firms that have ever existed, so a company that fails and is struck
off leaves the observable frame. The registered-office study is therefore explicit
that its surviving gradient is an association among survivors, not a hazard: the
survival design a researcher would want, tracking firms from formation to
dissolution and modelling the transition, is not identified with the data that
exists today, and the sibling design that would have required it was blocked for
exactly this reason. This is a genuine ceiling. The measured artefact and the
audit protocol are real contributions, but they do not license a statement about
the rate at which inefficient premises cause firm failure, and the paper does not
make one. A related ceiling governs the reverse-causality mechanism itself: that
insolvency practitioners' offices accrue failed firms' registered addresses is
established by the non-monotone inverted-U shape of insolvency rate by address
concentration and by the fact that a large share of unfiltered events sit at
addresses insolvent by construction, but it is an inference from the cross-section
of addresses, not from observed migration of individual firms' registered offices
over time, which the snapshot data cannot show.

The green-redlining and Welsh-distress designs sit beyond the frontier entirely.
Their withdrawal is reported in Chapter 5 as evidence for the measurement claim,
but it is also a limitation to be owned plainly: the programme did not deliver a
credible estimate of whether energy-efficiency mandates contract mortgage credit,
nor of the relationship between modelled and metered domestic energy across areas,
because the identification available from public data could not support either.
An honest commentary does not recode a failure to identify as a positive finding;
it records that two questions the programme set out to answer remain unanswered,
and that the contribution in their place is the documented infeasibility of the
designs that were tried.

Two further designs were stopped before estimation by identification checks rather
than by failed estimation, and they mark the frontier from the other side. A
regression-discontinuity design keyed to a Flood Re eligibility cutoff at a 2009
construction date was halted at a Stage-0 check when the pipeline enumerated the
full 23.6 million-certificate register and found that the build-date cutoff falls
inside a construction-age band that the register records only as an interval, so
the running variable is not observed at the resolution the discontinuity requires;
the sibling firm-level design was blocked, as already noted, because the register
carries no dissolved companies. In both cases the documented infeasibility of a
design that a reader might otherwise propose is the modest, citable result, and the
process credit is that the check was run, returned a negative, and the design was
abandoned rather than forced onto an unidentified running variable or an
unobservable population. That these checks were performed and recorded, rather than
skipped in favour of an estimate that would have looked publishable, is consistent
with the programme's governing claim, but it does not convert the blocked questions
into answered ones, and the commentary counts them as limitations, not results.

## 6.2 Sampling versus population, and the survival arm

Three of the methods quartet rest on a near-complete population rather than a
sample, which is a strength for the reliability claims but carries its own
limitations. The Freddie Mac Single-Family Loan-Level Dataset covers loans
acquired by one government-sponsored enterprise; it is not the universe of
United States mortgage credit, and it excludes, by construction, the
non-conforming and non-agency segments where much of the global-financial-crisis
credit stress actually originated. The regime signal the programme exploits is
therefore real and large within the conforming population, but the coverage
collapse it documents is a statement about models trained and evaluated on that
population, and its magnitudes should not be read as the reliability of any
specific lender's book. The fourth of the quartet departs from the population
design deliberately, for a stated computational reason: fitting three model
families across six states and six calendar regimes at full population scale was
not attempted, and the paper instead draws a fixed, seeded sample of 8,000 loans
per origination quarter, 856,000 loans and 45,643,356 monthly transitions, which
reproduces byte-identically under the same seed but whose point estimates could
differ from a full licensed download, a caveat the paper states itself rather
than leaving for a reader to discover. The class-conditional-coverage finding is a
claim about the reliability target and the behaviour of standard estimators under
imbalance and regime change, and it generalises as a methodological point; the
exact decay figures are conditional on the panel, and, for the fourth paper, on
the sample drawn from it as well.

The survival arm is the original trio's frankest internal limitation. The
conformalised lifetime probability-of-default band, which would be the object of
most direct interest for IFRS-9 lifetime expected-loss purposes and for the
horizon-mismatch argument that bridges the credit and climate strands (Carney,
2015), inherits the same imbalance pathology as the single-horizon sets and is
reported as a limitation rather than a repaired contribution. The programme does
not claim to have solved class-conditional reliability for lifetime survival
bands; it demonstrates that the pathology propagates there and leaves the repair
as scoped further work, which UK-M4 subsequently takes up on the same panel, by
a different route, as Chapter 7 discusses.

A further limitation of the mechanism identification deserves emphasis, because it
is the point at which the programme is most exposed to a charge of over-claiming
and is the point it is most careful about. The covariate-shift mechanism is
recovered by a weighted-conformal diagnostic in the manner of Tibshirani et al.
(2019), and that diagnostic fits its domain classifier on a crisis-era defaulter
slice. It therefore uses the same in-regime label information that in-regime
recalibration uses, and the programme states plainly that it is a mechanism-
identifying diagnostic rather than a separate, label-free repair. A reader who
wanted a repair requiring no in-regime default labels would not find one here, and
the programme does not pretend to offer one; the operational repair it does offer,
recalibration on about two thousand in-regime loans, is honest about its data
requirement. The distinction matters because a label-free repair would be a much
stronger and much less defensible claim, and the programme declines to make it.

## 6.3 The COVID forbearance confound

The 0.98 per cent default rate in the COVID vintages is not a measurement of low
credit risk; it is an artefact of the CARES-Act forbearance regime, under which
missed payments were not recorded as delinquencies in the manner that defines the
default label elsewhere in the panel. The programme treats the COVID boundary as a
measurement confound throughout and does not interpret the low COVID default rate
as evidence about borrower quality or macroeconomic resilience. This is handled
correctly, but it is a limitation on the completeness of the regime coverage: one
of the six vintage regimes carries a label whose meaning differs from the others,
so conclusions that would require the COVID default rate to be comparable to the
crisis and calm rates are not available, and the finer orderings among crisis
regimes are reported as falling within overlapping confidence intervals rather
than claimed as a ranking.

## 6.4 The honest declines

Adversarial review generated referee demands that the revising process could not
execute, and the programme's response was to decline them explicitly and with
documentation rather than to fabricate a result. This is a methodological virtue,
but it leaves genuine gaps that a critical evaluation must name. Several referee
asks required pipeline runs that the revising agents could not perform within the
window, and these were declined on the record rather than answered with invented
numbers. The programme's policy of running the highest-value of the declined asks
is what produced the conformal mechanism correction, which is the strongest
possible demonstration that the declines were made in good faith; but the
symmetric truth is that the asks which were not run remain open, and the papers
carry them as acknowledged rather than resolved. In the supplier-failure work a
homogeneous-hazard premise that the paper's own data violate is addressed by a
compositional argument, that the margin bites hardest when the pool of thinly
capitalised entrants is large and that pool was empty by the first quarter of
2022, rather than by a fully specified time-varying-frailty model, and the paper
says so. Declining to compute is preferable to computing dishonestly, but it is
not the same as having computed, and the commentary does not present it as such.

The declines also bound the strength of some surviving claims in ways worth naming
individually. The supplier-failure hazard is estimated on population Poisson models
whose homogeneity premise the data contradict, so the composition argument, while
plausible and consistent with the observed emptying of the entrant pool, is a
narrative reconciliation rather than an estimated frailty structure, and a referee
who insisted on the latter would be correct that it was not supplied. The stress-
test backtest rests on n equals seven sectors, a sample so small that the exact
permutation null is the honest inferential object and no asymptotic claim is
available; the programme reports the exact P of 0.249 and the sign instability
across counterfactuals precisely because the small sample forbids anything
stronger, but the corollary is that the negative result, though disciplined, is
low-powered against a genuinely informative ranking, and the programme says so in
the abstract rather than burying it. In each case the decline is the correct call,
and in each case it leaves a residual the commentary records rather than resolves.

## 6.5 Research integrity, licence compliance and reproducibility

The programme's integrity constraints are concrete and were binding. The loan-
level licence forbids redistributing rows, and the programme complied without
exception: no benchmark, no replication package and no supplementary file ships a
single licensed loan record. Results are released as build recipes, deterministic
split rules and baseline and decay suites, together with aggregate outputs, that
reproduce byte-identically from a download the user has licensed independently.
This is a real reproducibility cost, because a reader cannot simply run the code
against bundled data; it is accepted deliberately, because the alternative,
redistributing rows under a permissive reading of the licence, would be a breach
the programme was not willing to make. The UK works rest on genuinely open
registers (Companies House, Energy Performance Certificates, Insolvency Service,
the Low Carbon Contracts Company settlement record, and local-authority fuel-
poverty and Energy Company Obligation statistics), and their reproducibility is
correspondingly higher, but the same principle governs: the programme ships the
recipe and the aggregate, and reconciles its counts to published official
statistics (the fifty-six-failure census to the National Audit Office, the
insolvency records to the last digit against published series) so that a reader can
audit the join without re-identifying any entity beyond what the public registers
already disclose. Reference verification was itself part of the integrity
architecture, forcing the correct citation of record for a shared finding across
three papers and normalising rather than silently altering punctuation inside
published titles, so that the reference list is checkable and not merely asserted.

## 6.6 The ethics of measurement claims about hardship

The distributional work carries an ethical obligation distinct from the technical
limitations, because it makes claims about household hardship at coarse resolution,
and coarse claims about hardship can mislead policy that affects real households.
The fuel-poverty study is scrupulous on this point, and the scruple is itself part
of the contribution. It does not conclude that the Energy Company Obligation fails
to relieve fuel poverty; it concludes that the official indicator cannot answer the
question, because the subsidy raises the very efficiency band the indicator
conditions on, and because at local-authority resolution, with 296 authorities and
3.64 million measures, the minimum detectable effect is 49 to 245 per cent of
plausible baselines. The ethically important move is the refusal to convert an
underpowered null into a claim that the policy does not work, which would be a
misreading with direct consequences for a programme aimed at vulnerable
households. The commentary states the corresponding limitation without evasion:
the programme has not established whether ECO relieves underlying hardship, only
that the indicator scoring it cannot validate it, and any reader who wants the
hardship question answered must look to household-level outcomes the public
aggregates do not contain. Measurement at coarse resolution is legitimate when its
claims are scoped to what the resolution supports, and illegitimate when they are
not, and the programme holds to the former throughout.

A parallel obligation governs the credit-methods work, because a reliability claim
about a default model is, in the end, a claim about who will be denied credit and
on what basis. The finding that marginal coverage passes while default-class
coverage collapses is not a neutral technicality; a validator who certifies a model
on marginal coverage alone is certifying a guarantee that holds for the borrowers
the model was always going to approve and fails for the borrowers it was built to
identify, and the human cost of that failure falls on the minority class in both
the statistical and the ordinary sense. The programme frames its contribution in
exactly these terms, and it extends the same care to the explainability work, where
the honest reporting of a clean signal for the linear scorecard and a noise-
dominated one for the opaque models is not merely a statistical scruple but a
refusal to over-certify an adverse-action explanation that a rejected applicant
might rely on. The ethical posture throughout is that a claim about a person's
creditworthiness, or a household's hardship, must be as strong as the evidence and
no stronger, and that the discipline which enforces this on the causal questions is
the same discipline that must govern the reliability and fairness questions.

# Chapter 7. Conclusions and future work

This commentary has argued that nine single-authored works, spread across seven
outlets and two national data substrates, cohere around one question and deliver
one original contribution in two load-bearing parts. The question is how regime
change, the energy transition and the macroeconomic crises that punctuate it,
reshapes credit risk, and what it takes to measure that honestly when the only
admissible evidence is public data. The answer, and the first part of the
contribution, is that with public administrative data the defensible product is
honest measurement and the disciplined negative, secured by an adversarial-
verification architecture, rather than the causal effect the same data invite; the
programme earns this not by assertion but by the pattern of what died against what
survived and by the record of its own supervisor and red team being overruled by
evidence, including the reversal of a pre-registered mechanism claim. The second
part is that the same discipline, carried onto twenty-five years of national-scale
mortgage data, redefines the reliability target for credit models under regime
change from marginal to class-conditional coverage: marginal coverage is satisfied
by the majority non-default class and conceals a fourteen-to-forty-five-point
collapse in default-class coverage across every regime boundary, a collapse driven
by a covariate shift in the defaulters' own feature distribution and repairable by
in-regime recalibration on about two thousand loans. The nine works instantiate
this across the asset, the intermediary, the supervisor, the measurement substrate,
the household, and the methods, and they leave behind reusable artefacts, a
released multi-crisis benchmark and three audit protocols, that turn findings into
standing infrastructure.

The trajectory that follows is defined by the same discipline, because the most
valuable next steps are precisely those that lift the identification ceilings this
programme was honest about rather than those that extend its reach on data that
cannot bear it. Four directions are immediate. The first is temporal: the programme
has begun accruing a forward-dated Companies House snapshot panel, capturing the
live register at intervals so that dissolutions become observable as transitions
rather than as disappearances from a single cross-section. That panel, once it has
accumulated sufficient span, unblocks the survival design the registered-office
study had to refuse, converting an association among survivors into an identified
hazard and allowing the reverse-causality mechanism to be tested through observed
migration of registered offices rather than inferred from the cross-section of
addresses. The second is fairness: the mortgage methods rest on a panel that
carries no protected attributes, so the explainability battery reports adverse-
action reasons over observable features only, and linking the loan-level record to
Home Mortgage Disclosure Act data would allow the class-conditional-coverage and
recourse-robustness results to be evaluated for equalised reliability across
protected groups, extending the Mondrian calibration that already equalises
default-class coverage across credit-score bands (Romano, Barber, Sabatti and
Candes, 2020) to the fairness question the current data cannot address. The third
is the COVID vintages: as the forbearance regime unwinds and post-forbearance
performance is observed, the origination vintages currently confounded by the
CARES-Act measurement artefact can be re-labelled against realised outcomes, giving
the benchmark a sixth genuinely comparable regime and testing whether the class-
conditional collapse behaves as the covariate-shift mechanism predicts under a
shock of a different character. The fourth direction, in the version of this argument first drafted, was to
extend the class-conditional-coverage programme to a conformalised lifetime
survival band. That step has since been taken directly, by UK-M4, which replaces
the trio's single default label with a full six-state multistate hazard model of
mortgage performance estimated on the same panel and asks the identical
reliability question of every transition in it. The result is negative and
diagnostic in the register the programme's other disciplined negatives share,
rather than a repair of the survival band's documented pathology: the fields
defining the forbearance state are unpopulated before 2014 and 2016, the state's
calibration-era support is degenerate before 2014, discrimination on the rare
loss-relevant transitions collapses to chance for a gradient-boosted hazard while
a neural hazard on the identical rows recovers an area under the curve of up to
0.757, and conditional calibration already fails inside a held-out
in-distribution control before any regime changes at all. Against this, the
high-volume transition into early delinquency discriminates at 0.745 to 0.843 for
every family across two crises and a rate shock, the one transition on which the
multistate extension can report the reliability finding with the same confidence
as the trio's binary label. What this in turn opens is narrower than the original
ambition and better specified for it: whether a tuned or macro-augmented
specification, adding time-varying covariates such as current loan-to-value or a
refinancing incentive, recovers more of the rare-transition signal that the
untuned defaults left undetected, and the standing requirement, now demonstrated
rather than merely recommended, that discrimination be reported beside
calibration on any transition before its calibration drift is read as evidence of
anything. The class-conditional-coverage programme's other unresolved extension,
to online regime detection rather than a fixed panel of known vintages, remains
open: the adaptive and label-shift branches of the conformal literature (Gibbs and
Candes, 2021; Podkopaev and Ramdas, 2021) supply natural tools for it, in which
the regime is not known to have changed but must be detected from the stream, and
the released benchmark provides the multi-crisis testbed on which such methods
can be compared on a class-conditional target rather than the marginal one they
were largely designed against. The ambition throughout is not a single better
estimator but a change in what validation reports, so that a model, or a
transition, certified as reliable under regime change has been shown to be
reliable for the class or the transition whose misprediction carries the cost.

Taken together these four directions describe a single research programme rather
than four disconnected projects, and the connective tissue is the same as that of
the portfolio: each direction removes a specific, named obstacle that the current
work was honest about, and each is admissible only because it can be pursued on
public data without the identification compromises the programme has refused
elsewhere. The forward-accruing register panel and the re-labelled COVID vintages
lift measurement confounds that are dissolving with time; the disclosure-linked
fairness arm and the survival-band extension lift attribute and horizon gaps that
richer public linkage can close; and none asks the data to bear a counterfactual it
cannot support. The through-line is that the reliability question the programme
reframed, whether a credit model's stated guarantee holds for the class it exists
to catch once the regime turns, is not settled by any one panel or estimator, and
that settling it across horizons, groups, asset classes and detection regimes is
the natural continuation of a doctoral contribution whose whole point is that the
target of evaluation, not merely its precision, was wrong.

Two further extensions follow from the UK strand rather than the methods quartet, and
they are shaped by the same identification discipline. The supervisory-scenario
validation protocol built for the stress-test backtest is reusable against the next
generation of climate exploratory scenarios as their thirty-year projections meet
progressively longer runs of realised outcomes, and the endogenous-policy blind
spot it names, that a scenario omitting the fiscal reaction function will misorder
net-of-policy losses, is a specification hypothesis that future scenario designs
can be built to test rather than to repeat. The indicator-reflexivity result, in
turn, becomes directly applicable as European buildings policy assembles further
efficiency-conditioned hardship metrics, and the natural next step is to carry the
metric-embedded-treatment diagnostic across those metrics as they are legislated,
identifying in advance which of them will be structurally incapable of validating
the subsidies scored against them. Neither extension requires new data the public
record cannot supply; each requires only that the protocols already built be
applied as the policy and outcome records lengthen.

These are not gestures at an open-ended future; each is a design that the current
programme has shown to be identifiable once a specific, named data constraint is
lifted, or a protocol the programme has already built and validated once. Each
carries forward the governing rule that a claim ships only when the data can bear
it and adversarial verification cannot break it. The programme's willingness to
withdraw designs that failed, to reframe papers into the ones their data supported,
and to record the reversals of its own authorities, is the same behaviour applied
at the level of a research trajectory that it applied at the level of each paper.
It is worth restating, in closing, why this matters for a doctoral judgement. The
temptation in work of this kind is to treat the causal question as the only one
worth answering and every retreat from it as a failure to be minimised. The
programme's claim is the opposite: that on public administrative data the honest
measurement and the disciplined negative are the durable contributions, that they
are secured only by an architecture designed to break the analyst's preferred
claims, and that a reliability guarantee which passes marginally while failing on
the class it exists to protect is not a guarantee at all. The nine works
demonstrate this across the asset, the intermediary, the supervisor, the
measurement substrate, the household, and the methods, and the reusable benchmark
and protocols carry it beyond the portfolio. The contribution is not a larger count
of outputs; it is a demonstrated way of knowing credit risk under regime change
from public data, and the future work is the set of questions that same way of
knowing can next be trusted to answer.

---

## References

Allison, P. D. (1982). Discrete-time methods for the analysis of event histories. Sociological Methodology, 13, 61-98.

Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. Journal of Finance, 23(4), 589-609.

Angelopoulos, A. N., and Bates, S. (2023). Conformal prediction: a gentle introduction. Foundations and Trends in Machine Learning, 16(4), 494-591.

Bank of England (2022). Results of the 2021 Climate Biennial Exploratory Scenario (CBES). London: Bank of England, 24 May 2022.

Barber, R. F., Candes, E. J., Ramdas, A., and Tibshirani, R. J. (2021). The limits of distribution-free conditional predictive inference. Information and Inference, 10(2), 455-482.

Barber, R. F., Candes, E. J., Ramdas, A., and Tibshirani, R. J. (2023). Conformal prediction beyond exchangeability. Annals of Statistics, 51(2), 816-845.

Board of Governors of the Federal Reserve System and Office of the Comptroller of the Currency (2011). Supervisory Guidance on Model Risk Management. SR Letter 11-7 / OCC Bulletin 2011-12.

Boardman, B. (1991). Fuel Poverty: From Cold Homes to Affordable Warmth. London: Belhaven Press.

Bolton, P., Despres, M., Pereira da Silva, L. A., Samama, F., and Svartzman, R. (2020). The Green Swan: Central Banking and Financial Stability in the Age of Climate Change. Basel: Bank for International Settlements.

Bracke, P., Datta, A., Jung, C., and Sen, S. (2019). Machine learning explainability in finance: an application to default risk analysis. Bank of England Staff Working Paper No. 816.

Carney, M. (2015). Breaking the tragedy of the horizon: climate change and financial stability. Speech at Lloyd's of London, 29 September 2015. London: Bank of England.

Doshi-Velez, F., and Kim, B. (2017). Towards a rigorous science of interpretable machine learning. arXiv:1702.08608.

European Banking Authority (2023). Follow-up Report on Machine Learning for Internal Ratings-Based Models. EBA/REP/2023/28, 4 August 2023. Paris: European Banking Authority.

European Central Bank (2022). 2022 Climate Risk Stress Test. Frankfurt: ECB Banking Supervision, July 2022.

European Central Bank (2025). Guide to Internal Models. Frankfurt: European Central Bank, July 2025 revision.

Fabra, N. (2023). Reforming European electricity markets: lessons from the energy crisis. Energy Economics, 126, 106963.

Gama, J., Zliobaite, I., Bifet, A., Pechenizkiy, M., and Bouchachia, A. (2014). A survey on concept drift adaptation. ACM Computing Surveys, 46(4), Article 44.

Gardner, J., Popovic, Z., and Schmidt, L. (2023). Benchmarking distribution shift in tabular data with TableShift. Advances in Neural Information Processing Systems, 36.

Gibbs, I., and Candes, E. J. (2021). Adaptive conformal inference under distribution shift. Advances in Neural Information Processing Systems, 34, 1660-1672.

Grubb, M., and Newbery, D. (2018). UK electricity market reform and the energy transition: emerging lessons. The Energy Journal, 39(6), 1-26.

Hills, J. (2012). Getting the Measure of Fuel Poverty: Final Report of the Fuel Poverty Review. CASE Report 72. London: London School of Economics.

Hirth, L. (2013). The market value of variable renewables: the effect of solar wind power variability on their relative price. Energy Economics, 38, 218-236.

Hortacsu, A., Madanizadeh, S. A., and Puller, S. L. (2017). Power to choose? An analysis of consumer inertia in the residential electricity market. American Economic Journal: Economic Policy, 9(4), 192-226.

Jackson, D. (2013). Completing a PhD by publication: a review of Australian policy and implications for practice. Higher Education Research and Development, 32(3), 355-368.

Koh, P. W., et al. (2021). WILDS: a benchmark of in-the-wild distribution shifts. Proceedings of the 38th International Conference on Machine Learning, PMLR 139, 5637-5664.

Krishna, S., Han, T., Gu, A., Pombra, J., Jabbari, S., Wu, S., and Lakkaraju, H. (2022). The disagreement problem in explainable machine learning: a practitioner's perspective. arXiv:2202.01602.

Lei, J., G'Sell, M., Rinaldo, A., Tibshirani, R. J., and Wasserman, L. (2018). Distribution-free predictive inference for regression. Journal of the American Statistical Association, 113(523), 1094-1111.

Lessmann, S., Baesens, B., Seow, H.-V., and Thomas, L. C. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring: an update of research. European Journal of Operational Research, 247(1), 124-136.

Littlechild, S. (2019). Promoting competition and protecting customers? Regulation of the GB retail energy market 2008-2016. Journal of Regulatory Economics, 55, 107-139.

Lundberg, S. M., and Lee, S.-I. (2017). A unified approach to interpreting model predictions. Advances in Neural Information Processing Systems, 30, 4765-4774.

Mason, S., and Merga, M. (2018). A current view of the thesis by publication in the humanities and social sciences. International Journal of Doctoral Studies, 13, 139-154.

Moreno-Torres, J. G., Raeder, T., Alaiz-Rodriguez, R., Chawla, N. V., and Herrera, F. (2012). A unifying view on dataset shift in classification. Pattern Recognition, 45(1), 521-530.

Network for Greening the Financial System (2021). NGFS Climate Scenarios for Central Banks and Supervisors (Phase II). June 2021.

Paltridge, B., and Starfield, S. (2023). The PhD by publication in the humanities and social sciences: a cross country analysis. Journal of Further and Higher Education, 47(7).

Papadopoulos, H., Proedrou, K., Vovk, V., and Gammerman, A. (2002). Inductive confidence machines for regression. Machine Learning: ECML 2002, LNCS 2430, 345-356. Berlin: Springer.

Podkopaev, A., and Ramdas, A. (2021). Distribution-free uncertainty quantification for classification under label shift. Proceedings of the 37th Conference on Uncertainty in Artificial Intelligence, PMLR 161, 844-853.

Quality Assurance Agency for Higher Education (2020). Doctoral Degree Characteristics Statement. Gloucester: QAA.

Quinonero-Candela, J., Sugiyama, M., Schwaighofer, A., and Lawrence, N. D. (eds.) (2009). Dataset Shift in Machine Learning. Cambridge, MA: MIT Press.

Ribeiro, M. T., Singh, S., and Guestrin, C. (2016). "Why should I trust you?" Explaining the predictions of any classifier. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 1135-1144.

Romano, Y., Barber, R. F., Sabatti, C., and Candes, E. J. (2020). With malice toward none: assessing uncertainty via equalized coverage. Harvard Data Science Review, 2(2).

Romano, Y., Patterson, E., and Candes, E. J. (2019). Conformalized quantile regression. Advances in Neural Information Processing Systems, 32, 3538-3548.

Romano, Y., Sesia, M., and Candes, E. J. (2020). Classification with valid and adaptive coverage. Advances in Neural Information Processing Systems, 33, 3581-3591.

Rudin, C. (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. Nature Machine Intelligence, 1, 206-215.

Sadinle, M., Lei, J., and Wasserman, L. (2019). Least ambiguous set-valued classifiers with bounded error levels. Journal of the American Statistical Association, 114(525), 223-234.

Shivogo John (2025). Fair and explainable credit-scoring under concept drift: adaptive explanation frameworks for evolving populations. arXiv:2511.03807.

Shumway, T. (2001). Forecasting bankruptcy more accurately: a simple hazard model. Journal of Business, 74(1), 101-124.

Singer, J. D., and Willett, J. B. (1993). It's about time: using discrete-time survival analysis to study duration and the timing of events. Journal of Educational Statistics, 18(2), 155-195.

Thomson, H., Bouzarovski, S., and Snell, C. (2017). Rethinking the measurement of energy poverty in Europe: a critical analysis of indicators and data. Indoor and Built Environment, 26(7), 879-901.

Tibshirani, R. J., Foygel Barber, R., Candes, E. J., and Ramdas, A. (2019). Conformal prediction under covariate shift. Advances in Neural Information Processing Systems, 32, 2526-2536.

Upadhyay, S., Joshi, S., and Lakkaraju, H. (2021). Towards robust and reliable algorithmic recourse. Advances in Neural Information Processing Systems, 34, 16926-16937.

Vovk, V., Gammerman, A., and Shafer, G. (2005). Algorithmic Learning in a Random World. New York: Springer.

Ye, R., and Chen, J. (2025). Unlocking the black box: a five-dimensional framework for evaluating explainable AI in credit risk. arXiv:2511.04980.

