# Not Built to Be Checked: A Pre-Registered Scoreability Standard for Supervisory Climate Exercises, and the First Generation Measured Against It
Target journal: Climate Policy (ladder: Journal of Financial Stability; Global Environmental Change)
Manuscript type: Full-length research article
Status: Draft for submission. Every reported figure is produced by a deterministic seeded pipeline run on the supervisors' own public results documents and on open realisation registers, and is frozen in the project results file. The originally specified five-jurisdiction backtest failed its own pre-committed feasibility gate; this manuscript is the fallback object that gate named, and it is written to that outcome.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

That first-generation supervisory climate exercises model too little is established; this paper concedes it and measures something else, whether what they published can be placed against an observation at all. Four criteria are imported from the generic requirements of forecast evaluation, a quantified cross-section at a stated resolution, an elapsed evaluation window, a verifying observation obtainable without an unpublished counterfactual, and an open outcome register at the projection's resolution, each graded machine-readable (1.0), chart-only or convention-dependent (0.5), or absent (0). The rubric was fixed before any document was scored; the census of five exercises (Bank of England, ECB, Federal Reserve, Bank of Canada with OSFI, APRA) was then scored arm by arm from the results documents. Three of five score exactly zero, none exceeds 0.25 of 1.0, and all 19 criterion cells rest on passages verified verbatim in the source PDFs. Both pre-registered attacks returned WEAKENED. The zero-versus-nonzero gate is carried entirely by the horizon criterion; under a strict horizon reading the count is four of five, and requiring machine-readable publication makes it five of five. The one new confrontation the rubric enables, the ECB 2022 sectoral projection against realised euro-area credit outcomes, reaches at most an absolute rank correlation of 0.500 at nine sections against an exact critical value of 0.700, with zero of 20,000 stress draws reaching it and the pre-registered digitisation certificate failed at 0.358. Its cuts are not distinguishable from each other or from zero, so it is a capacity demonstration and no informativeness verdict is issued. The contribution is the reusable rubric and the finding that the first generation was not built to be checked.

## 1 Introduction

Between 2021 and 2024 five major prudential authorities completed their first system-wide climate exercises. The Bank of England published the results of its 2021 Climate Biennial Exploratory Scenario in May 2022 [1]. The European Central Bank published its 2022 supervisory climate risk stress test in July 2022 [2]. The Federal Reserve published the summary of its pilot Climate Scenario Analysis in May 2024 [3]. The Bank of Canada, with the Office of the Superintendent of Financial Institutions, published its scenario-analysis pilot in January 2022 [4]. The Australian Prudential Regulation Authority published the results of its Climate Vulnerability Assessment in November 2022 [5]. Together these five constitute the census of the first generation of supervisory climate exercises in the major advanced-economy jurisdictions, and the policy expectation attached to them is that the next generation will be improved by learning from the first.

That the first generation fell short is not news, and this paper does not claim it as such. The Financial Stability Board and the Network for Greening the Financial System jointly stocktook 67 climate scenario analysis exercises reported by 53 authorities across 36 jurisdictions and devoted a section of that stocktake to the deficient comparability of outcomes [6]. The Basel Committee has set out, ex ante and addressed to banks and supervisors, the design features that a climate scenario analysis exercise should have, covering objectives, scenario selection, baseline, granularity, balance-sheet assumptions and analytical frameworks [7]. The academic literature classifies climate risk stress tests into shock types and approaches and identifies four structural limitations, neglected shock types, overreliance on low-granularity macro models, incomplete modelling and limited scope, which together imply that system-wide losses are understated [8]. The canonical conceptual review sets out why validating these exercises matters and why it is hard, and calls for empirical evaluation as they mature [9]. A methodological review asks whether the existing methodologies are suited to the risk at all and identifies blind spots such as liquidity risk and the inadequate handling of deep uncertainty [10]. For the Bank of England exercise specifically, a participant-survey and workshop exercise has already produced the constructive lessons-learned document [11].

Every one of those critiques is a critique of what the exercises model. None of them is a measurement of what the exercises published. That distinction is the whole of this paper. In the non-climate literature, backtesting a supervisory exercise is a recognised and executed design: European banking stress tests have been confronted with realised losses [12], and macroprudential stress-test models have been backtested against historical bank data [13]. The single existing backtest of a supervisory climate exercise is a companion single-jurisdiction study that confronts the Bank of England's sectoral projection with realised insolvencies in England and Wales and returns a null under a pre-registered convention lattice [14]. Before any of that machinery can be pointed at the first generation as a whole, a prior question has to be answered from the documents: given only what each supervisor published, could a realised outcome be placed against the projection at all, and if not, what exactly blocks it.

This paper answers that question with a pre-registered, criterion-based instrument. A published projection can be confronted, independently of any bank-internal data, only if the publication itself satisfies four generic requirements that the forecast-evaluation literature imposes on any predictive object: an ex-ante quantified prediction recorded at a stated resolution, the precondition of every exceptions-count or rank test [15][16]; a defined evaluation window that has elapsed at scoring time, the precondition of any out-of-sample comparison [17][18]; a verifying observation that can be read without reconstructing an unpublished counterfactual, the anchoring requirement implicit in proper-scoring evaluation [19]; and an open outcome register in which that observation exists at the projection's own resolution. Each requirement becomes one graded criterion, and the index of an exercise is the largest value the product of the four attains over any of that exercise's published projection arms. We call the property scoreability rather than backtestability. Backtestability already has an established technical meaning in risk measurement, where it is a formal property of a statistic and of the conditions under which that statistic can be tested at all [20][21], and this paper makes no claim on that term: its object is a document, not an estimator.

The paper reaches this design by a route that should be stated plainly, because it constrains what may be claimed. The study was specified as a five-jurisdiction comparative backtest with a feasibility gate requiring at least three quantitatively scoreable legs. That gate returned an honest failure: only two legs, the Bank of England and the ECB, are scoreable on the published record, and the two nearest substitutes fail on calendar dates rather than on effort, so no amount of build work rescues a third leg before 2031. The fallback object named in advance of that gate, and executed here, is the standards paper: what supervisory climate exercises would have to publish in order to be checkable, measured on the five exercises' own documents.

The statistic that carries the paper was named in a pre-registration script that runs before any document is scored: the number of the five exercises whose scoreability index is exactly zero, reported alongside the maximum index any exercise achieves. Three of five score zero, and no exercise scores above 0.25 of the attainable 1.0. Every non-register criterion score behind those numbers is tied to a passage quoted verbatim from the source PDF, and all 19 such passages verified with zero failures.

Because a scoreability rubric that awards its two nonzero grades to exactly the two exercises this programme can confront invites the charge of circularity, the rubric was attacked before it was defended, with two attacks and their decision rules fixed in advance. Both attacks weakened the headline in the pre-registered sense, and the paper is written to that outcome. The first attack finds that on these five documents the zero-versus-nonzero partition is reproduced by the horizon criterion alone, so the four-criterion gate is one-dimensional on this sample, and that a strictness lattice turns the headline count into a range from three to five. The second attack finds that the one new confrontation the rubric enables, the ECB leg, cannot bear any informativeness reading: its digitisation fails a pre-registered stress certificate, and no correlation in its grid comes close to the exact minimum detectable effect at its own sample size. Neither attack overturned the headline, and neither is buried: the collapse to the horizon criterion is the paper's most actionable finding, because a horizon failure is a pure publication choice and is therefore cheap to fix, while the modelling-ambition failures identified by the incumbent literature are not.

Three contributions follow, each stated at the altitude the evidence supports. The first is the rubric: a pre-registered, tailoring-tested instrument that decides from a supervisory publication alone whether the projection it contains can be confronted, applied here to the census of the first generation and, unchanged, to a sixth out-of-sample exercise. The second is diagnostic: the criteria grade the severity of each failure and name the per-exercise fix, and they show that every clause of the standard is already met by at least one of the five exercises, so the standard asks for no capability the first generation lacked. The third is a set of reusable artefacts, two realisation registers and one certified chart digitisation with its retained failed certificate, assembled from open sources with recorded provenance, against which the second generation can be scored as its windows elapse. We are explicit throughout about what the design cannot support: no informativeness verdict on any exercise, because every confrontation sits below its detectability floor; no causal claim about why supervisors chose these publication forms; and no scoring of the three zero-index exercises before their windows open, which is 2031 at the earliest.

## 2 Related work and position

The space around this paper is crowded on three of its four flanks. This section concedes what is occupied before stating what is not, because the delta only survives contact with the incumbents if the concessions are made first and explicitly.

### 2.1 What is already occupied, and is conceded here

The claim that first-generation exercises are deficient, incomparable, or that they understate losses, is occupied. The FSB and NGFS stocktake is the largest existing comparative object over the same population, it is in the official record, and its section on comparability of outcomes already establishes that cross-exercise comparability is deficient [6]. The critical survey and classification of climate risk stress testing establishes the modelling deficiencies and their consequence for system-wide loss estimates [8]. The methodological review reaches a compatible conclusion from the direction of scenario design and deep uncertainty [10]. The conceptual review states why validation is hard and calls for it [9]. This paper adds nothing to that claim and does not present it as news.

The claim to be articulating what these exercises should look like is occupied ex ante by the Basel Committee's discussion paper, whose feature list covers objectives, scenario selection, baseline, granularity, balance-sheet assumptions and analytical frameworks for the conduct of an exercise [7]. Any standard proposed here has to be positioned as complementary to that list rather than as its first instance.

The constructive-recommendation slot for the Bank of England exercise specifically is occupied by the participant-derived lessons and recommendations document, which runs to data gaps, third-party model and scenario-assumption transparency, capability, and a research agenda [11]. The comparative-stocktake slot over the same population is occupied by the FSB and NGFS work [6] and by the earlier cross-jurisdiction comparison of supervisory climate stress-testing practices across three completed pilots and several planned exercises [22]. The institutional assessment of whether macroprudential climate stress testing can do the job asked of it, argued in a regulation journal close to this paper's ladder, is likewise already in place [23].

### 2.2 What is not occupied: the object is the published document

What none of those works does is measure what the exercises published. The distinction is evidentiary as well as conceptual. The FSB and NGFS stocktake is built from authorities' survey responses about their exercises, not from the exercises' published results documents, and it grades nothing. The Basel Committee's features are design features addressed to the conduct of an exercise, not properties of its published output. The critical survey works from method descriptions. The lessons-learned document works from participant interviews and workshops. None of them scores an exercise.

The gap is visible in the incumbents' own vocabulary. In the full texts extracted for this programme's novelty gate, none of the FSB and NGFS stocktake [6], the Basel Committee discussion paper [7], the critical survey [8] or the lessons-learned document [11] contains a single occurrence of the string "backtest" or of "ex post", and the Basel Committee paper additionally contains no occurrence of "validat", "publish" or "disclos". The existing critique is a critique of what the exercises model. This paper measures what they published, arm by arm, against generic requirements fixed before any document was opened for scoring, with each of the 19 criterion cells anchored to a passage verified verbatim in the source PDF. That shift of object, that evidentiary base and that order of operations are the unentered ground.

Two further parts of the delta are separable from the first. The diagnosis here is sharper than, and cuts against, the incumbent critiques: they say the exercises are insufficiently granular, insufficiently complete and insufficiently severe, all of which are modelling-ambition failures requiring years of methodological work, whereas the attack reported in Section 5.2 shows that the binding constraint on these five documents is one dimension, the horizon criterion, and that it is a pure publication choice. And the apparatus is reusable: the realisation panels, the certified digitisation with its retained failed certificate, and the exact enumerated critical values are on-disk objects that let the second generation be scored as its windows elapse. No incumbent in this space ships an artefact.

### 2.3 Grading institutional documents: the design ancestor

The instrument's methodological ancestor is not in the climate literature. The transparency index for central banks scores institutions directly from their own published documents, aggregating graded sub-criteria into a comparable per-institution score across a small census [24]. The subject matter differs and the present index adds a product-of-criteria gate rather than a sum, but the move is the same, and that literature is the natural defence against the charge that a criterion-based index is ad hoc. The closest analogue within climate policy is the scoring of official net-zero commitments against pre-set transparency and robustness criteria, with the headline reported as how few commitments meet them [25]. This paper's headline has the same shape, applied to supervisory publications rather than to national or corporate pledges.

### 2.4 The backtesting antecedents, and a terminological cession

The four criteria are imported, not invented. The requirement of an ex-ante quantified prediction at a stated resolution is the precondition of the exceptions-count tests that underpin supervisory model validation [15][16]. The requirement of an elapsed and defined evaluation window is the precondition of predictive-accuracy comparison [17] and of forecast-efficiency regression [18]. The requirement that the verifying observation be obtainable without reconstructing an unpublished counterfactual is the anchoring requirement implicit in proper-scoring evaluation [19].

Two acknowledgements are owed. First, the modern statement of the conditions under which a predictive object can be backtested at all, written for banking regulation, runs through elicitability [20]; this paper does not adjudicate elicitability and does not need to, because its question is prior and weaker, namely whether the publication contains an object and a window at all. Second, backtestability is an established formal property of a risk statistic, with an associated test [21]. The property measured here is a property of a document. To avoid a naming collision, the index is called a scoreability index throughout, and no claim is made on the term backtestability or on the results attached to it.

The point of citing the executed backtests of non-climate supervisory exercises [12][13] is to show what a real backtest looks like and to make the paper's own finding legible: that design cannot be executed on three of the five first-generation climate exercises from what they published, and on four of five under a strict reading of the horizon criterion.

### 2.5 Scenario paths, disclosure, and what this paper deliberately does not score

A separate strand confronts the paths of climate scenarios, rather than the projections of any supervisory exercise, with the 2022 energy shock, and draws lessons for scenario design [26]. It scores no exercise and computes no credit-loss confrontation. The question it addresses, whether the realisation resembled the scenario, is the activation question. This paper records activation as a design property of each exercise and deliberately does not score it, because no informativeness verdict is issued here that would require it.

The wider literature on supervisory stress testing supplies the standards against which the exercise of publishing results is normally judged: whether macro stress testing lives up to expectations [27], what stress tests can and cannot deliver as forecasting objects [28], the costs and benefits of disclosing bank stress-test results [29], whether supervisory disclosure reduces bank opaqueness [30], and what information the published results actually convey [31]. The criteria used here are about the form of that disclosure rather than its desirability, and the two literatures are complementary: the value of disclosure is precisely what is lost when results are published in a form no observation can be placed against.

Finally, the ECB 2022 exercise is not an untouched object. At least one study takes it as its subject, studying market and bank-default-risk reactions around the disclosure event [32]. That study does not address the projection-versus-realisation question, but its existence is recorded here so that no sentence in this paper implies the exercise has never been studied.

### 2.6 The delta, stated narrowly, with no priority claim

Stated so that it survives contact with all of the above: no existing study measures, across the census of first-generation supervisory climate exercises, whether each exercise's own published results document satisfies the generic requirements for an ex-post confrontation; none reports such a measurement as a pre-registered criterion-based index attacked for tailoring and for detectability; and none ships the realisation registers and certified digitisation that make the measurement repeatable as further windows elapse. The deficiency claim belongs to [6][8][9][10]; the ex-ante design-feature claim belongs to [7]; the recommendation slot for the Bank of England exercise belongs to [11]; the comparative stocktake belongs to [6][22]. This paper occupies the intersection and is written as an intersection paper.

No first-mover claim is made. Adjacent work on the same exercises continues to appear, including recently posted versions of the lessons-learned material whose content could not be retrieved and verified for this draft, and any such work that adds an ex-post or scoring element would sit directly on top of one leg of this study. The contribution is stated as an instrument and a measurement, not as a priority.

## 3 Data

### 3.1 The exercise reports

The scored objects are the five supervisors' own public results publications, plus a sixth report used only as an out-of-sample check on the rubric. All six are public PDFs retrieved from official supervisor websites on 2026-07-23, with no account, wall or CAPTCHA on any route. Byte counts, sha256 digests, source URLs, licence terms and page counts are recorded in the project data manifest and reproduced in the machine-readable Stage-0 output; Table 1 summarises provenance. Every classification in this paper is anchored to strings verified present in the corresponding PDF text: the feasibility gate passed 16 of 16 named anchors across the five exercises, all 22 ECB Chart 14 sector labels and all 9 Bank of Canada Chart 16 sector labels were found in the extracted text, and the scoring stage verified 19 of 19 quoted passages.

Table 1. Exercise reports scored. All are open PDFs on official supervisor sites. The ACPR report is used only as the out-of-sample sixth exercise in Section 5.2. Bytes and sha256 digests are in the project data manifest.

| exercise | jurisdiction | report | published | pages | scored object |
|---|---|---|---|---:|---|
| BoE CBES | United Kingdom | Results of the 2021 Climate Biennial Exploratory Scenario [1] | May 2022 | 78 | Chart 4.4: 7 sectors x 3 scenarios, cumulative 30-year impairment |
| ECB 2022 CST | euro area | 2022 climate risk stress test [2] | Jul 2022 | 57 | Chart 14: 22 GHG-intensive sectors, cumulative loan losses in bp of REA, short-term disorderly by 2024 |
| Fed pilot CSA | United States | Pilot Climate Scenario Analysis summary [3] | May 2024 | 46 | Figure 10: participant-average PD, 2 portfolios x 2 scenarios, 2023-2032 |
| BoC/OSFI pilot | Canada | Using Scenario Analysis to Assess Climate Transition Risk [4] | Jan 2022 | 62 | Charts 16-18: 9 sectors, PD change vs baseline, nodes 2030/2040/2050 |
| APRA CVA | Australia | Climate Vulnerability Assessment Results [5] | Nov 2022 | 43 | Figure 12: ANZSIC-division loss rates, changes 2030 to 2050; Figures 3-8: SA4 mortgage loss rates |
| ACPR pilot | France | 2020 climate pilot exercise, main results, English edition [33] | Jun 2021 | 61 | sectoral cost-of-risk dynamics, intervals 2025/2035/2050 (out-of-sample only) |

### 3.2 Language and classification mappings

The corpus is international, and two kinds of translation are involved.

The first is linguistic and is minimal. Five of the six reports are published in English by their issuing authority. The sixth, the ACPR pilot, is used in its official English edition, whose source URL and hash are recorded in the manifest; the French edition remains the original of record. No field names, sector labels or quoted passages used anywhere in this paper required translation, and the programme rule that original-language field names and their mapping be recorded applies only if the ACPR leg is ever activated for confrontation, which it is not here.

The second is classificatory and is substantive, because the five jurisdictions publish sectoral results in five different taxonomies: NACE Rev 2 sector groupings in the euro area, the 2007 Standard Industrial Classification in the United Kingdom, the North American Industry Classification System in Canada, the Australian and New Zealand Standard Industrial Classification in Australia, and asset classes rather than sectors in the United States. Three concordances are used and all were fixed before any correlation was computed. The ECB's 22 GHG-intensive sectors map to 9 NACE Rev 2 sections, with A receiving 2 sectors, B 1, C 10, D 1, E 1, F 1, G 1, H 4 and L 1. Those 9 sections map onward to Eurostat activity groupings, of which 5 are joinable (B-E, F, G, H and K-N); section A is not covered by the Eurostat series, and 20 of the 22 ECB sectors fall within covered groupings. The Bank of England sector labels map to SIC 2007 section sets under the companion study's pre-registered mapping, which itself carries a 36-mapping perturbation grid [14]. The would-be mappings for the Canadian and Australian exercises, pilot sector to NAICS division set and ANZSIC division to ANZSIC division respectively, are recorded in the forward register but are not exercised, because those legs are unscoreable on horizon grounds and will not become scoreable before 2031.

One further decoding is documented because the confrontation depends on it: the EBA transparency credit template's dimension codes, in which NACE codes 1 to 19 denote sections A to S and the performing-status flag takes value 0 for the total and 2 for the non-performing stock, are read from the metadata workbook shipped with the 2025 vintage.

### 3.3 The realisation registers

Two open registers support the one exercise whose window has elapsed and whose projection is at joinable resolution. The imported Bank of England leg carries its own register from the companion study.

Register A is the European Banking Authority EU-wide transparency exercise credit template [34]. From the vintages already on disk in a companion workspace, with no new download, the non-performing ratio (item x21301, non-performing over total) and the accumulated-impairment ratio (item x21302 over x21301) are computed by NACE section for the fixed set of 76 euro-area banks that report the sectoral breakdown at both the 2021-12 reference date (2022 vintage) and the 2024-12 reference date (2025 vintage). All 19 NACE sections are populated at both dates; the confrontation uses the 9 sections into which the ECB's 22 sectors map.

Register B is the Eurostat quarterly series on business registrations and bankruptcy declarations [35], indicator BKRT, geography EA20, seasonally unadjusted, unit index with 2021 equal to 100, covering 2020-Q1 to 2026-Q2 across 9 activity groupings. It was retrieved once from the Eurostat dissemination API on 2026-07-24 and cached; 5 of its groupings join the ECB sections.

The imported Bank of England leg uses the United Kingdom Insolvency Service record-level company-insolvency register by SIC section [36], assembled and pre-registered in the companion study as a 902-row section-by-quarter panel covering 41 quarters from 2016-Q1 to 2026-Q1 across 22 sections; it is not re-downloaded here. Four further registers, the Canadian Office of the Superintendent of Bankruptcy insolvency statistics, the Australian ASIC insolvency statistics, the APRA quarterly authorised deposit-taking institution statistics and the US FFIEC call-report facility, were checked for reachability only, all returning HTTP 200 on 2026-07-23; they enter the analysis solely through the register criterion and are not downloaded, because the legs they would serve are unscoreable on other criteria.

### 3.4 What the registers can and cannot match

The registers are recorded with their mismatches rather than smoothed. The EBA transparency population of 76 banks reporting the NACE breakdown is not the ECB stress test's 41-bank bottom-up module aggregate. The change in the non-performing stock ratio is not cumulative loan losses, which is the quantity the ECB projected. The Eurostat bankruptcy index is a count-based activity indicator, not a loss rate. One of the mismatches is internal to the projection: the ECB chart's own title leaves ambiguous whether its bars are loss levels or excesses over a model baseline, and that ambiguity is itself scored by the rubric as a half-graded anchoring criterion rather than resolved by assumption. These gaps are precisely why the ECB leg is reported as a capacity demonstration and not as a verdict. The registers are adequate to demonstrate that the confrontation machinery runs and to bound its detectability. They are not adequate to license a directional statement about the exercise, and none is made.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in a pre-registration script that runs before any document is scored and before any confrontation is computed. It is the number of the five first-generation exercises whose scoreability index is exactly zero, reported with the maximum index value achieved by any exercise. The index of an exercise is the maximum over its published projection arms of the product of four graded criteria,

$$ I(e) \;=\; \max_{a \in \mathcal{A}_e} \; G_a \cdot H_a \cdot C_a \cdot R_a, \qquad G_a, H_a, C_a, R_a \in \{0,\; 0.5,\; 1\}, $$

where $\mathcal{A}_e$ is the set of exercise $e$'s published projection arms. The headline count and its companion quantity are

$$ Z \;=\; \#\{\, e \in \mathcal{E} : I(e) = 0 \,\}, \qquad \mathcal{E} = \{\text{CBES},\, \text{ECB},\, \text{Fed},\, \text{BoC/OSFI},\, \text{APRA}\}, \qquad I^{\max} = \max_{e \in \mathcal{E}} I(e). $$

The multiplicative form is deliberate and is the one substantive departure from the additive transparency indices this instrument descends from [24]. Scoreability is a conjunction: a projection that is finely granular but whose window has not elapsed cannot be confronted, and neither can one whose window has elapsed but which is published only relative to an undisclosed baseline. A sum would award partial credit for properties that, alone, buy nothing. The cost of the multiplicative form is that a single zero determines the index, which is why the criterion-level scores are reported in full alongside it and why the leave-one-out and degeneracy tests of Section 4.5 are pre-registered rather than optional.

The order of operations is the point of the design. Naming and fixing the statistic, the criteria and the two attacks before any passage is scored is what prevents the criterion definitions from being tuned to a preferred partition of the five documents.

### 4.2 The four criteria

Each criterion maps one generic requirement of the forecast-evaluation literature onto a generic publication form. No criterion references any property specific to one of the five documents, and the three grading levels are the same publication forms for every exercise: a machine-readable numeric table scores 1.0, a chart-only or convention-dependent form scores 0.5, and absence scores 0.

Criterion G, granularity, asks whether the exercise published numeric projections as a sub-aggregate cross-section with at least 5 cells, that being the smallest cross-section at which a two-sided rank test at the 5 per cent level can ever reject. It scores 1.0 for a machine-readable numeric table, 0.5 for a numeric cross-section published chart-only and recoverable by digitisation carrying a perturbation certificate, and 0 for an aggregate-only, qualitative or below-5-cell object [15][16].

Criterion H, horizon, asks whether the earliest published projection node's end-date has elapsed by the evaluation date of 2026-07-24. It scores 1.0 for an elapsed stated end-date; 0.5 where no node has elapsed but the published object is a cross-sectional ordering confrontable now under a documented ordinal-stability convention imported from a pre-registered protocol, with the strict reading of that case scoring 0 and carried through the attack; and 0 where no node has elapsed and no such convention exists [17][18].

Criterion C, anchoring, asks whether the published quantity can be arithmetically confronted with a realised quantity without reconstructing an unpublished counterfactual baseline or conditioning on a counterfactual event. It scores 1.0 for levels or for changes from an observed starting point; 0.5 for scenario-versus-baseline objects that survive only ordinally under the auxiliary assumption that baseline differences do not reorder the cross-section, and for charts that leave level-versus-excess ambiguous; and 0 for quantities published only relative to an unpublished counterfactual, or conditional on an event that did not occur [19].

Criterion R, register, asks whether an open realised-outcome register exists at the projection's own resolution. It scores 1.0 at matching resolution, 0.5 where only part of the projection's cells or arms are covered, and 0 where no open register exists at that resolution.

### 4.3 Scoring discipline

Every criterion score of every scored arm must be reproducible from a passage quoted verbatim, or matched by a fixed regular expression, in the extracted PDF text, failing which the cell is void and the headline with it. The register criterion is the one exception in kind, because it records a fact about register existence and this programme's holdings rather than a fact of the exercise's text; its evidence is the on-disk register or the recorded reachability check. The scoring stage checked 19 passages and recorded 0 failures.

### 4.4 The ECB first-cut confrontation

The one leg the rubric newly enables is the ECB short-term disorderly sectoral projection, and it is executed as a capacity demonstration. The chart is digitised from the PDF vector layer: the 22 sector bars are recovered exactly from vector path primitives, the value axis is calibrated by least squares on the seven printed axis labels, and an in-text anchor check requires the four sectors the report names above 200 basis points to exceed 200 basis points in the digitised values.

The digitisation must carry a pre-registered perturbation certificate. Writing $\pi^{(0)}$ for the section ordering implied by the point-digitised values and $\pi^{(b)}$ for the ordering implied by draw $b$ of $B = 20{,}000$ seeded draws in which every bar top is jittered, the certificate statistic and its threshold are

$$ S \;=\; \frac{1}{B} \sum_{b=1}^{B} \mathbf{1}\!\left\{ \pi^{(b)} = \pi^{(0)} \right\} \;\ge\; 0.95 . $$

The jitter magnitude was fixed in advance at plus or minus 0.75 points on the bar top, about plus or minus 6 basis points, which is a deliberately conservative stress level rather than an estimate of digitisation error. The pre-registered consequence of failure was also fixed in advance: full section-ranking statements are voided and may not be quoted, and the confrontation may report only rank-correlation objects with the stress draws propagated into them.

The 22 sectors are aggregated to 9 NACE sections by the concordance of Section 3.2, with the unweighted section mean as the primary aggregation and the section median as a robustness aggregation. A third, income-share-weighted aggregation was pre-registered conditional on an unambiguous bar-to-sector assignment being recoverable from the report's income-share chart, with a guard requiring the digitised bar order to reproduce the report's own narrative statement of the three largest income shares.

The projected section ordering is confronted with the realised change in each section's non-performing ratio, and in robustness with the accumulated-impairment ratio and the Eurostat bankruptcy index, by the Spearman rank correlation

$$ \rho \;=\; 1 - \frac{6 \sum_{k=1}^{n} d_k^{2}}{n\,(n^{2}-1)}, $$

where $d_k$ is the rank difference in section $k$ and $n$ the number of joined sections. Because $n$ is small, inference is exact rather than asymptotic. Under the permutation null in which all $n!$ orderings are equally likely,

$$ p_{\text{exact}} \;=\; \frac{1}{n!} \sum_{\sigma \in \mathcal{S}_n} \mathbf{1}\!\left\{ |\rho(\sigma)| \ge |\rho_{\text{obs}}| \right\}, \qquad \rho^{*}_{n,\alpha} \;=\; \min\left\{ c : \Pr\!\left( |\rho| \ge c \right) \le \alpha \right\}, $$

both computed by full enumeration. The critical value $\rho^{*}_{n,0.05}$ is reported beside every estimate as the minimum detectable effect, following the programme rule that a minimum detectable effect accompanies every null. The stress draws are propagated by recomputing $\rho^{(b)}$ from each jittered draw and reporting the 2.5th and 97.5th percentiles of $\{\rho^{(b)}\}$, its full range, and the share of draws reaching the critical value,

$$ \hat{s} \;=\; \frac{1}{B}\sum_{b=1}^{B} \mathbf{1}\!\left\{ \left| \rho^{(b)} \right| \ge \rho^{*}_{9,0.05} \right\}. $$

The Bank of England leg is imported from the companion study rather than recomputed, with an integrity check that recomputes its headline correlations from that study's processed files on disk and compares them with its published values [14].

### 4.5 The two pre-registered attacks

Both attacks, and both decision rules, were fixed before scoring.

Attack 1 asks whether the rubric is constructed so that the two confrontable exercises win by definition. It runs five tests. T1 recomputes the zero set dropping each criterion in turn and records which exercises flip. T2 asks whether any single criterion, used alone, reproduces the graded zero-versus-nonzero partition of the five. T3 recomputes the zero count under a strictness lattice: a strict horizon reading in which auxiliary conventions score 0, a strict granularity reading in which only machine-readable publication scores at all, and both together; a supplementary check T3b varies the chart-only credit between 0.25 and 0.75. T4 applies the unchanged rubric to a sixth exercise not among the named five. T5 requires every headline-feeding passage to verify, and requires the graded nonzero set to equal the set of exercises whose first-cut confrontation actually computes, that being the only external check the rubric can be put to.

The decision rule declares the headline overturned if T5 fails for any headline-feeding cell, or if the graded nonzero set differs from the computable-confrontation set, since the rubric would then be misclassifying at the only point where it can be checked. It declares the headline weakened if T2 finds the partition reproduced by a single criterion, the gate then being one-dimensional on this sample, or if T3's lattice moves the headline count. It declares the headline surviving only if the partition is genuinely multi-criterion, the count is a point rather than a range, and T4 and T5 pass.

Attack 2 asks whether the ECB first-cut confrontation could be read as an informativeness verdict when its precision cannot support one. It requires the digitisation certificate of Section 4.4 to hold; it computes the exact critical absolute correlation at the leg's sample size by full enumeration, replacing the sampled approximations used at the feasibility gate; and it compares the confrontation grid's maximum absolute correlation with that critical value. The decision rule declares the demonstration leg overturned if the certificate fails and the registers do not join at the pre-registered cell count, and otherwise reports the leg as a capacity demonstration in which every statement is verdict-withheld and no directional informativeness claim is permitted anywhere in the paper, including the abstract.

### 4.6 Determinism and reproduction

The pipeline runs as six deterministic scripts with a fixed seed of zero, in the order pre-registration, document scoring, digitisation and certificates, register construction, confrontation, attacks. The only stochastic elements are the certificate and propagation draws, taken from a seeded generator. The full pipeline re-runs end to end in about five seconds from cache and reproduced identical figures on a second run. Machine-readable outputs are written to one JSON file per stage, and the project results file is the single source of truth for every number reported below.

## 5 Results

### 5.1 Three of five exercises score zero, and the best index achieved is 0.25 of 1.0

Table 2 reports the criterion scores and index of each exercise's best-scoring published arm. Three exercises, the Federal Reserve pilot, the Bank of Canada and OSFI pilot and the APRA vulnerability assessment, score an index of exactly zero. The two that do not, the Bank of England and the ECB exercises, each reach 0.25, which is the maximum index any exercise achieves. No exercise attains more than a quarter of the attainable 1.0, because even the two partially scoreable exercises published their sectoral projections chart-only, and each carries one further half-graded criterion: the Bank of England leg is confrontable on horizon only under an imported ordinal-stability convention, and the ECB chart leaves level-versus-excess ambiguous.

Table 2. Scoreability index of each exercise's best-scoring published arm. Criteria are granularity (G), horizon (H), anchoring (C) and register (R), each in {0, 0.5, 1.0}; the index is their product. "Binding zeros" lists the criteria scored 0. Every non-register cell rests on a passage quoted verbatim from the source PDF; all 19 such passages verified with 0 failures.

| exercise | best-scoring arm | G | H | C | R | index | binding zeros |
|---|---|---:|---:|---:|---:|---:|---|
| CBES | sectoral 30-year cumulative impairment (Chart 4.4) | 0.5 | 0.5 | 1.0 | 1.0 | 0.25 | none |
| ECB 2022 CST | short-term disorderly sectoral losses by 2024 (Chart 14) | 0.5 | 1.0 | 0.5 | 1.0 | 0.25 | none |
| Fed pilot CSA | transition module PD paths 2023-2032 (Figure 10) | 0.0 | 0.0 | 1.0 | 1.0 | 0.00 | G, H |
| BoC/OSFI pilot | sectoral PD change vs baseline, nodes 2030/2040/2050 | 0.5 | 0.0 | 0.0 | 1.0 | 0.00 | H, C |
| APRA CVA | ANZSIC-division loss rates, changes 2030 to 2050 | 0.5 | 0.0 | 1.0 | 0.5 | 0.00 | H |

The zero set is the Federal Reserve, the Bank of Canada with OSFI, and APRA, so $Z = 3$ of 5 and $I^{\max} = 0.25$. The count of 3 carries a Wilson 95 per cent interval of 0.231 to 0.882 on the zero share [37], reported by programme rule. Because the five exercises are the census of the first generation rather than a sample drawn from it, that interval is a formality and carries no sampling interpretation; the appropriate reading of the count is descriptive.

### 5.2 The pre-registered attacks and their outcomes

Both attacks weakened the headline. Neither overturned it. The outcomes are reported here, immediately after the headline rather than in a robustness annexe, because the first attack's finding is the paper's most policy-relevant result and the second attack's finding determines what may be said about the ECB leg in Section 5.3.

#### 5.2.1 Attack 1: the four-criterion gate collapses to the horizon criterion (WEAKENED)

Table 3 reports the five tests.

Table 3. Attack 1, construction. T1 records which exercises leave or enter the zero set when each criterion is dropped. T2 records whether each criterion, used alone, reproduces the graded zero-versus-nonzero partition in which exactly the CBES and ECB exercises are nonzero. T3 records the zero count under the strictness lattice.

| test | result |
|---|---|
| T1 drop G | zero set unchanged (Fed, BoC/OSFI, APRA) |
| T1 drop H | APRA flips to nonzero; zero set becomes (Fed, BoC/OSFI) |
| T1 drop C | zero set unchanged |
| T1 drop R | zero set unchanged |
| T2 G alone | 4 exercises nonzero; does not reproduce the partition |
| T2 H alone | exactly CBES and ECB nonzero; reproduces the partition |
| T2 C alone | 4 exercises nonzero; does not reproduce the partition |
| T2 R alone | 5 exercises nonzero; does not reproduce the partition |
| T3 graded | zero count 3 (indices: CBES 0.25, ECB 0.25, others 0) |
| T3 strict horizon | zero count 4 (only ECB nonzero) |
| T3 machine-readable required | zero count 5 (no exercise nonzero) |
| T3b chart-only credit at 0.25 or at 0.75 | zero set unchanged |
| T4 ACPR out-of-sample | index 0 via horizon; consistent with its 2035 first interval |
| T5 passages and external check | 19 of 19 verified; graded nonzero set equals the computable-confrontation set |

The attack's real hit is T2. The horizon criterion, used alone, reproduces the graded partition of the five exactly, and no other single criterion does: granularity alone passes four exercises, anchoring alone passes four, and register alone passes all five. On this sample the four-criterion gate is therefore one-dimensional. T1 confirms the same fact from the other side: the horizon criterion is binding for all three zeros and is uniquely binding for APRA, whose index would become nonzero if horizon were dropped. T3 turns the headline count into a range. Under the graded rubric three of five score zero; under a strict horizon reading with no auxiliary conventions the count is four of five, with only the ECB exercise nonzero; and requiring machine-readable publication makes it five of five, with no exercise scoreable to publication standard at all. The zero count therefore ranges over 3, 4 and 5, and varying the chart-only credit between 0.25 and 0.75 leaves the zero set unchanged.

The rubric is nonetheless not tailored to its two winners. T4 applied the unchanged rubric to a sixth exercise not among the named five, the ACPR 2020 pilot, which scored an index of zero via the horizon criterion, consistent with the independently recorded calendar fact that its first projection interval ends in 2035. T5 verified all 19 headline-feeding passages and confirmed that the graded nonzero set is exactly the set of exercises whose first-cut confrontation actually computes, at 7 and 9 cells respectively.

Under the pre-registered decision rule the outcome is therefore weakened, not overturned: the rubric is not tailored and its grading is insensitive to the chart-only credit, but its gate collapses to a single criterion on this sample and the strictness lattice turns the headline count into a range. The four-factor structure still grades severity, the Federal Reserve failing three ways, the Bank of Canada and OSFI two and APRA one, and it still dictates the per-exercise fix, but it does not gate multi-dimensionally on these five documents.

The constructive content of that concession is larger than the concession itself. If a single dimension decides whether a first-generation exercise can be confronted, and that dimension is whether any published node lies near-term, then the binding constraint on the whole first generation is a publication choice rather than a modelling capability. That is a cheaper and more actionable diagnosis than the modelling-ambition deficiencies the incumbent literature identifies [6][7][8], and it is stated here as the paper's leading finding rather than as a defeat.

#### 5.2.2 Attack 2: the ECB leg carries its precision and withholds its verdict (WEAKENED)

The pre-registered digitisation certificate failed. At its deliberately conservative stress level, a bar-top jitter of plus or minus 0.75 points, about plus or minus 6 basis points, over 20,000 seeded draws, the section-ranking stability was 0.358 against the threshold of 0.95. The reason is visible in the projection itself: four adjacent section pairs sit within 2.0 to 6.3 basis points of each other, with the A-to-C gap at 2.24 basis points, G-to-E at 2.0, F-to-G at 4.8 and H-to-D at 6.3. At a vector-precision jitter of plus or minus 0.15 points, still nine times the 0.134-basis-point maximum calibration residual of the exact path coordinates, stability is 0.978 and would clear the threshold, but that quantity is a diagnostic and is not the pre-registered certificate. Both certificates are retained on the record, and the pre-registered consequence was applied without discretion: all full section-ranking statements are voided and are nowhere quoted in this paper, and only rank-correlation objects with the stress draws propagated into them are reported.

Exact permutation inference replaced the sampled approximations used at the feasibility gate. Full enumeration gives an exact two-sided 5 per cent critical absolute correlation of 0.700 at nine sections, rather than the 0.667 that a 200,000-draw quantile convention had produced, with 0.738 at eight sections, 0.786 at seven and 0.900 at five. The superseded sampled values are recorded here once and are not used anywhere in this paper. The confrontation grid of Section 5.3 has a maximum absolute correlation of 0.500; no cut reaches its exact minimum detectable effect, and zero of the 20,000 stress draws produce an absolute correlation reaching 0.700.

Under the pre-registered decision rule the outcome is weakened. The leg is not overturned, because the digitisation joins the registers at the pre-registered nine cells and the confrontation computes, but it survives only as a capacity demonstration: no informativeness verdict is available at the published granularity, and none is issued in either direction. The near-ties that the failed certificate exposed are themselves a finding for the standards question, and are reported as one in Section 6.4: even the best-published first-generation exercise resolves its own sectoral ordering only to within a few basis points at chart precision.

#### 5.2.3 The headline as it must now be stated

Under the standing least-favourable rule, and with both attack outcomes folded in, the headline is this. Three of five first-generation exercises score zero under the graded rubric, and the maximum index achieved is 0.25 of 1.0. The zero-versus-nonzero gate is carried entirely by the horizon criterion on this sample. Under a strict horizon reading the count is four of five, and requiring machine-readable publication makes it five of five. The two nonzero legs' confrontations compute, at nine and seven cells, but sit below exact minimum detectable effects of 0.700 and 0.786. The rubric therefore separates publication forms, not informativeness.

### 5.3 The ECB first cut: a capacity demonstration, verdict withheld

The ECB leg is the one first-cut confrontation the rubric newly enables, and Section 5.2.2 has already fixed how it may be read. The digitisation recovered all 22 sector bars exactly from the report's vector layer, with the value axis calibrated by least squares on the seven printed labels to a maximum label residual of 0.134 basis points. The in-text anchor check passed: the four sectors the report names above 200 basis points, refined petroleum products at 533.6, mining at 343.0, minerals at 272.7 and land transport at 239.4, all exceed 200 in the digitised values. Table 4 reports the confrontation grid.

Table 4. ECB first-cut confrontation. The projected section ordering, 22 sectors aggregated to 9 NACE sections, is confronted with realised euro-area sectoral outcomes by Spearman rank correlation, with exact two-sided permutation p-values from full enumeration and the exact critical absolute correlation at the 5 per cent level at each sample size. No cut reaches its floor. Registers: EBA transparency non-performing and impairment ratios by NACE section for a fixed set of 76 euro-area banks at 2021-12 and 2024-12; Eurostat bankruptcy index, EA20.

| cut | n | rho | exact p | exact critical (MDE) |
|---|---:|---:|---:|---:|
| primary: unweighted mean aggregation vs EBA change in NPE ratio, 2021-12 to 2024-12 | 9 | -0.367 | 0.336 | 0.700 |
| median aggregation vs EBA change in NPE ratio | 9 | -0.500 | 0.178 | 0.700 |
| mean aggregation vs EBA change in impairment ratio | 9 | -0.267 | 0.493 | 0.700 |
| drop L (real estate), mean aggregation vs EBA change in NPE ratio | 8 | -0.095 | 0.840 | 0.738 |
| Eurostat bankruptcy index change 2022-2024 vs 2021 | 5 | +0.100 | 0.950 | 0.900 |

The point estimates lean negative, and the direction has an intuitive reading: the sectors the ECB projected to lose most, mining above all, are among the sectors whose non-performing ratios fell most through the energy-price windfall years. The paper does not make that reading. The largest absolute correlation in the grid is 0.500, against an exact critical value of 0.700 at nine sections, and the five cuts are not statistically distinguishable from one another or from zero at the sample sizes available: every exact p-value in Table 4 lies between 0.178 and 0.950. Propagating the primary correlation through the 20,000 stress draws of the failed certificate gives a 95 per cent interval of -0.467 to -0.333, a full range of -0.567 to -0.333, and a share of draws reaching the 0.700 critical value of exactly zero. Framed by the pre-registered rule, the leg is a capacity demonstration: the confrontation computes, its uncertainty is quantified, and no verdict in either direction is available at the published granularity.

The pre-registered income-share-weighted variant was dropped by its own guard rather than by discretion. The digitised income-share chart's bar order does not reproduce the report's own narrative statement of the three largest income shares, so an unambiguous bar-to-sector assignment is not available and no weighted number is reported.

### 5.4 The imported Bank of England leg: a robustness-checked null below its floor

The Bank of England leg is imported unchanged from the companion single-jurisdiction study and integrity-checked against that study's processed files on disk [14]. Recomputed here, the sectoral levels correlation is -0.321, against a published value of -0.321, and the rates correlation is +0.036, against a published value of +0.04. The convention lattice, including the companion study's baseline family, ranges over -0.714 to +0.143 at seven sectors, with an exact critical absolute correlation of 0.786. The imported verdict stands: the Late Action sectoral ranking was not positively informative about near-term realised insolvency stress, the sign does not survive trend or rate conventions, and no cell of the lattice reaches its minimum detectable effect.

The two nonzero exercises are therefore the two whose confrontations run, not the two whose confrontations conclude. That is the precise sense in which the rubric separates publication forms rather than informativeness, and it is why the T5 external check in Section 5.2.1 is a check on classification rather than a validation of any exercise.

### 5.5 The criteria grade severity and dictate the fix per exercise

The three zero-index exercises fail differently, and the criterion structure records how, which is what the product form buys back after the degeneracy result.

The Federal Reserve pilot fails granularity and horizon together. It published participant-average probabilities of default for two portfolios only, a two-cell cross-section below the floor at which a rank test can ever reject, over a 2023 to 2032 window that has not elapsed, and its physical module is conditional on a hypothetical 2023 hurricane that did not occur, which is an anchoring failure on that second arm.

The Bank of Canada and OSFI pilot fails horizon and anchoring. Its earliest published node is 2030, so nothing has elapsed, and all its credit outputs are percentage changes in probability of default measured against an undisclosed 2019-policies counterfactual baseline, so no realised quantity can be placed against them arithmetically without first reconstructing the baseline.

APRA fails horizon alone on its sectoral arm, because the Delayed Transition scenario equals current policies until 2030 by construction and the published quantitative changes are measured from 2030 to 2050, and it additionally fails register existence on its regional arm, because no open bank-loss register exists at the SA4 resolution at which its mortgage loss rates are published.

The universal minimal fix follows from the degeneracy result: a single elapsed-horizon numeric node, because horizon gates every zero. The full standard, a machine-readable near-term level-anchored register-matched projection, is met by none of the five. But every clause of it is satisfied by at least one exercise: the ECB satisfies horizon, the Bank of England and Federal Reserve exercises satisfy anchoring, all five have an open register for at least part of their projection, and all five publish a numeric cross-section of some kind. The standard is therefore demonstrably feasible piecewise, and asks for no capability the first generation lacked.

### 5.6 Reusable artefacts

Three artefacts are left behind, all built from the open sources of Section 3 and all reusable to score the second generation as its windows elapse.

The EBA section realisation panel gives the non-performing and accumulated-impairment ratios by NACE section for the fixed set of 76 euro-area banks at 2021-12 and 2024-12, across all 19 sections. Over that window the largest improvements in the non-performing ratio are in section R at -3.90 percentage points, section I at -3.40, section B at -1.84 and section H at -1.81, and the only deteriorations are section L at +0.80, section Q at +0.70 and section D at +0.21.

The Eurostat bankruptcy realisation gives the change in the bankruptcy-declaration index over 2022 to 2024 relative to 2021 by activity grouping: +42.6 per cent for industry (B-E), +46.0 for construction (F), +47.9 for trade (G), +62.9 for transport and storage (H), +53.3 for the financial, real estate, professional and administrative grouping (K-N), +73.9 for accommodation and food (I), +61.7 for information and communication (J) and +89.8 for the education, health and other services grouping (P-S), against an economy-wide +50.1 per cent.

The digitised projection gives the 22 sector values in basis points of risk-weighted exposure amount, each with a per-sector stress standard deviation of about 3.6 to 3.8 basis points, alongside the 20,000-draw stress matrix used for propagation and both certificates, the failed pre-registered one and the vector-precision diagnostic. Retaining the failed certificate rather than replacing it with the passing diagnostic is deliberate: the artefact is only useful to a future scorer if the conditions under which it fails travel with it.

## 6 Discussion

### 6.1 What the measurement establishes, and what it concedes

The first generation of supervisory climate exercises, taken as a census, published in forms that cannot yet be confronted with realised credit outcomes. Three of five are unscoreable on their own publications under the graded rubric, four of five under a strict horizon reading, and five of five if machine-readable publication is required; the best-scoring exercise reaches a quarter of the attainable index; and the two exercises that can be confronted can be confronted only as demonstrations that the machinery runs.

Two concessions frame that result. The first is to the incumbent literature: that the first generation fell short is established, in the official record and in the academic one [6][8][9][10], and this paper contributes no new evidence to that proposition. What it contributes is a different object and a different instrument. The critiques measure what the exercises model; the rubric measures what they published, from the documents, with each cell anchored to a verified passage. The second concession is to the reader who suspects a scoring instrument of doing the work its author wants: the instrument was pre-registered before scoring and then attacked on its own terms, and the attack succeeded to the extent recorded in Section 5.2.1. The four-criterion gate is one-dimensional on these five documents. That is reported as a result rather than repaired by redefinition.

It is worth stating what the measurement is not. The criteria score publication choices, not model quality. An exercise can be methodologically excellent and score zero because it published its results only relative to an undisclosed baseline, or only for horizons that have not elapsed, or only as portfolio aggregates. Nothing in Table 2 is a judgement about any supervisor's modelling, and nothing in this paper should be quoted as one.

### 6.2 The binding constraint is a publication choice

The degeneracy result is the finding with the shortest path to action. The incumbent diagnoses, insufficient granularity, incomplete modelling, insufficient severity, neglected shock types, each imply a multi-year methodological programme before the next exercise can be improved. The diagnosis here implies a single decision at publication time: include at least one numeric projection node whose end-date falls within a few years of publication, at a cross-section of at least five cells, in a machine-readable annexe.

That is not a claim that horizon is the only thing that matters in general. It is a claim about these five documents, and the strictness lattice shows how quickly it generalises in the direction of severity rather than leniency: once machine-readable publication is required, the horizon criterion stops being the only binding one and no exercise passes at all. The policy content is therefore ordered. The cheapest change, an elapsed near-term node, moves three exercises off zero under the graded reading. The change that actually makes a projection usable without digitisation, a machine-readable annexe, is what the five-of-five result asks for. Both are publication decisions, and neither requires a better model.

### 6.3 The standard, clause by clause

The constructive output is a standard whose clauses are the criteria. A next-generation exercise is scoreable from its own publication if, for at least one projection arm, it publishes: a numeric sub-aggregate cross-section of at least five cells as a machine-readable table rather than only as a chart; a projection node whose end-date falls within a few years of publication, so that a window elapses while the exercise is still policy-relevant; the projected quantity as a level, or as a change from an observed starting point, rather than only as an excess over an undisclosed counterfactual baseline; and at a resolution for which an open realised-outcome register exists, which in practice means publishing to a standard statistical classification rather than to a bespoke sector taxonomy.

The fourth clause deserves emphasis because it is the one an exercise designer is most likely to treat as someone else's problem. The confrontation in Section 5.3 was possible only because the ECB's 22 bespoke sectors could be mapped to NACE sections for which an open register exists, and it lost most of its power in that mapping, falling from a 22-cell projection to a 9-cell confrontation. APRA's regional arm is blocked permanently on current publications for the same reason in a stronger form: no open bank-loss register exists at the SA4 resolution at which its results are published. Publishing at a classification that no outcome register uses is a decision to be unscoreable.

Positioned against the standard-setter's existing feature list for the conduct of exercises [7], these clauses are complementary rather than competing: that list governs how an exercise is run, and these four govern whether its output can later be checked. Positioned against the comparability findings of the official stocktake [6], they are an operationalisation: comparability across exercises and confrontability against outcomes are both properties of publication form, and both are measurable from documents.

### 6.4 What the ECB leg shows, and what the failed certificate shows

The ECB leg shows that the confrontation is executable end to end on open data: a chart-only projection digitised with a certificate, a bespoke sector taxonomy mapped to a statistical classification, two independent realisation registers, exact small-sample inference, and stress propagation into the reported estimate. It shows nothing about whether the ECB's projection was informative. The largest absolute correlation anywhere in the grid is 0.500 against a floor of 0.700, the five cuts are not distinguishable from each other or from zero, and no stress draw reaches the floor. A reader who wants a verdict will not find one here, and the pre-registered rule that produced that refusal was fixed before the numbers existed.

The failed certificate is a finding in its own right for the standards question. At the precision at which the ECB published its sectoral projection, four adjacent aggregate pairs are separated by 2.0 to 6.3 basis points, and a conservative stress on the bar tops reorders them in roughly two draws in three. Even the best-published first-generation exercise therefore resolves its own sectoral ordering only to within a few basis points at chart precision. That is an argument for the machine-readable clause of Section 6.3 that does not depend on any convenience to the analyst: the information needed to distinguish those sectors exists inside the supervisor's own results and is destroyed by the act of publishing them as a chart.

### 6.5 Limits, and the forward register

The limits are structural and are stated rather than argued away.

The rubric is a census instrument over five exercises, not an inference from a sample, and the Wilson interval reported in Section 5.1 carries no sampling meaning. No informativeness verdict is issued on any exercise, because every confrontation sits below its detectability floor, and both computable legs are reported as capacity demonstrations. No causal claim is made about why supervisors chose these publication forms; the paper measures the forms and does not model the choice. The comparison across exercise designs is descriptive at five observations and is not offered as inference.

The three zero-index exercises cannot be scored before their windows open. The Bank of Canada and OSFI sectoral node and the APRA sectoral arm become scoreable in 2031 at the earliest, the Federal Reserve transition window closes in 2032 with the earliest scoreable date in 2033 and then only if numeric outputs are published, and the out-of-sample ACPR pilot's first projection interval ends in 2035. The APRA regional arm is blocked permanently on current publications by the absence of an SA4 register. That forward register is part of the contribution: it says exactly when each entry in Table 2 can next be revisited, and with which artefact.

The activation question, whether the 2022 to 2024 realisation resembled the disorderly-transition shock, is recorded as a design property and is deliberately not scored, because no verdict requiring it is issued. Where an exercise is later found to be scoreable and is confronted, that gate becomes binding, and the scenario-path literature [26] is where it should be built from.

Two mismatches in the ECB leg are recorded rather than smoothed and would have to be closed before any verdict could ever be attempted on it: the transparency population of 76 banks is not the exercise's 41-bank bottom-up aggregate, and the change in a non-performing stock ratio is not the cumulative loan loss the exercise projected. Both are consequences of confronting a supervisory projection with the only open registers that exist, which is itself an argument for the register clause of the standard.

## 7 Conclusion

Before a supervisory climate exercise can be judged right or wrong, it has to be published in a form that a realised outcome can be placed against, and most of the first generation was not. On the census of five first-generation exercises, three score exactly zero on a scoreability rubric fixed before any document was scored and imported from the generic requirements of forecast evaluation, and the best any exercise achieves is a quarter of the attainable score, with all 19 quoted passages behind those scores verified in the source documents.

Both pre-registered attacks weakened that headline in the exact senses recorded. The four-criterion gate collapses to the horizon criterion on these five documents, so that under a strict horizon reading the count is four of five and under a machine-readable requirement it is five of five. The one new confrontation the rubric enables, the ECB leg, fails its digitisation stress certificate at a ranking stability of 0.358 and produces no correlation reaching its exact minimum detectable effect of 0.700, with zero of 20,000 stress draws reaching it, so it is reported as a capacity demonstration with its verdict withheld; the imported single-jurisdiction leg is likewise a robustness-checked null below its own floor of 0.786. The paper separates publication forms, not informativeness, and stands behind that rather than reaching for a verdict the published record cannot support.

What the collapse to a single criterion buys is a cheap and specific recommendation, and it is the paper's main policy output. The literature already establishes that these exercises model too little; this measurement establishes that they publish too little to be checked, and that the binding constraint is one publication decision within each supervisor's control. Every clause of the resulting standard is already met by at least one of the five exercises, so the standard is feasible piecewise and asks for no new capability. The realisation registers, the certified digitisation with its retained failed certificate and the exact enumerated critical values are left on disk so that the second generation can be scored as its windows elapse, beginning in 2031. Every number reported here is reproducible by re-running a seeded pipeline on open documents and open registers with recorded provenance.

## References

[1] Bank of England (2022). Results of the 2021 Climate Biennial Exploratory Scenario (CBES). Bank of England, May 2022. https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario

[2] European Central Bank (2022). 2022 climate risk stress test. ECB Banking Supervision, July 2022. https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.climate_stress_test_report.20220708~2e3cc0999f.en.pdf

[3] Board of Governors of the Federal Reserve System (2024). Pilot Climate Scenario Analysis Exercise: Summary of Participants' Risk-Management Practices and Estimates. Federal Reserve, May 2024. https://www.federalreserve.gov/publications/files/csa-exercise-summary-20240509.pdf

[4] Bank of Canada and Office of the Superintendent of Financial Institutions (2022). Using Scenario Analysis to Assess Climate Transition Risk: Final Report of the BoC-OSFI Climate Scenario Analysis Pilot. Bank of Canada, January 2022. https://www.bankofcanada.ca/wp-content/uploads/2021/11/BoC-OSFI-Using-Scenario-Analysis-to-Assess-Climate-Transition-Risk.pdf

[5] Australian Prudential Regulation Authority (2022). Climate Vulnerability Assessment Results. APRA Information Paper, November 2022. https://www.apra.gov.au/system/files/2022-11/Information%20Paper%20-%20Climate%20Vulnerability%20Assessment%20Results_0.pdf

[6] Financial Stability Board and Network for Greening the Financial System (2022). Climate Scenario Analysis by Jurisdictions: Initial Findings and Lessons. FSB and NGFS, 15 November 2022. https://www.fsb.org/uploads/P151122.pdf

[7] Basel Committee on Banking Supervision (2024). The role of climate scenario analysis in strengthening the management and supervision of climate-related financial risks. Discussion Paper, Bank for International Settlements, 16 April 2024. https://www.bis.org/bcbs/publ/d572.pdf

[8] Reinders, H. J., Schoenmaker, D., and van Dijk, M. A. (2025). Climate risk stress testing: A critical survey and classification. Journal of Climate Finance, 10, 100061. https://doi.org/10.1016/j.jclimf.2025.100061

[9] Acharya, V. V., Berner, R., Engle, R., Jung, H., Stroebel, J., Zeng, X., and Zhao, Y. (2023). Climate Stress Testing. Annual Review of Financial Economics, 15, 291-326. https://doi.org/10.1146/annurev-financial-110921-101555

[10] Cartellier, F. (2025). Climate stress testing. In Handbook of Quantitative Sustainable Finance, pp. 59-79. Chapman and Hall/CRC. https://doi.org/10.1201/9781032636252-4

[11] Ranger, N., Bloomfield, H., Caldecott, B., and Clacher, I. (2023). Learning from the 2021/22 Climate Biennial Exploratory Scenario (CBES) Exercise in the UK: Recommendations for Central Banks, Supervisors, Financial Institutions and Researchers. UK Centre for Greening Finance and Investment and Climate Financial Risk Forum, 28 March 2023. https://cgfi.ac.uk/wp-content/uploads/2023/05/CBES-Reports-Recommendations.pdf

[12] Philippon, T., Pessarossi, P., and Camara, B. (2017). Backtesting European Stress Tests. NBER Working Paper 23083. https://doi.org/10.3386/w23083

[13] Ramadiah, A., Fricke, D., and Caccioli, F. (2022). Backtesting macroprudential stress tests. Journal of Economic Dynamics and Control, 137, 104333. https://doi.org/10.1016/j.jedc.2022.104333

[14] Zhane, K. (2026). Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings. Working paper (companion study, this programme).

[15] Kupiec, P. H. (1995). Techniques for Verifying the Accuracy of Risk Measurement Models. The Journal of Derivatives, 3(2), 73-84. https://doi.org/10.3905/jod.1995.407942

[16] Basel Committee on Banking Supervision (1996). Supervisory framework for the use of backtesting in conjunction with the internal models approach to market risk capital requirements. Bank for International Settlements, January 1996.

[17] Diebold, F. X., and Mariano, R. S. (1995). Comparing Predictive Accuracy. Journal of Business and Economic Statistics, 13(3), 253-263. https://doi.org/10.1080/07350015.1995.10524599

[18] Mincer, J., and Zarnowitz, V. (1969). The Evaluation of Economic Forecasts. In J. Mincer (ed.), Economic Forecasts and Expectations: Analysis of Forecasting Behavior and Performance. National Bureau of Economic Research, New York, pp. 3-46. https://www.nber.org/chapters/c1214

[19] Gneiting, T., and Raftery, A. E. (2007). Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association, 102(477), 359-378. https://doi.org/10.1198/016214506000001437

[20] Nolde, N., and Ziegel, J. F. (2017). Elicitability and backtesting: Perspectives for banking regulation. The Annals of Applied Statistics, 11(4). https://doi.org/10.1214/17-aoas1041

[21] Acerbi, C., and Szekely, B. (2023). Backtestability and the ridge backtest. Frontiers of Mathematical Finance, 2(4), 497-521. https://doi.org/10.3934/fmf.2023019

[22] Baudino, P., and Svoronos, J.-P. (2021). Stress-testing banks for climate change: a comparison of practices. FSI Insights on policy implementation No 34, Bank for International Settlements, July 2021. https://www.bis.org/fsi/publ/insights34.htm

[23] DeMenno, M. B. (2022). Environmental sustainability and financial stability: can macroprudential stress testing measure and mitigate climate-related systemic financial risk? Journal of Banking Regulation, 24(4), 445-473. https://doi.org/10.1057/s41261-022-00207-2

[24] Eijffinger, S. C. W., and Geraats, P. M. (2006). How transparent are central banks? European Journal of Political Economy, 22(1), 1-21. https://doi.org/10.1016/j.ejpoleco.2005.09.013

[25] Hale, T., Smith, S. M., Black, R., Cullen, K., Fay, B., et al. (2022). Assessing the rapidly-emerging landscape of net zero targets. Climate Policy, 22(1), 18-29. https://doi.org/10.1080/14693062.2021.2013155

[26] Network for Greening the Financial System (2022). Not too late: Confronting the growing odds of a late and disorderly transition. NGFS, September 2022.

[27] Borio, C., Drehmann, M., and Tsatsaronis, K. (2014). Stress-testing macro stress testing: Does it live up to expectations? Journal of Financial Stability, 12, 3-15. https://doi.org/10.1016/j.jfs.2013.06.001

[28] Schuermann, T. (2014). Stress testing banks. International Journal of Forecasting, 30(3), 717-728. https://doi.org/10.1016/j.ijforecast.2013.10.003

[29] Goldstein, I., and Sapra, H. (2014). Should Banks' Stress Test Results be Disclosed? An Analysis of the Costs and Benefits. Foundations and Trends in Finance, 8(1), 1-54. https://doi.org/10.1561/0500000038

[30] Petrella, G., and Resti, A. (2013). Supervisors as information producers: Do stress tests reduce bank opaqueness? Journal of Banking and Finance, 37(12), 5406-5420. https://doi.org/10.1016/j.jbankfin.2013.01.005

[31] Flannery, M., Hirtle, B., and Kovner, A. (2017). Evaluating the information in the Federal Reserve stress tests. Journal of Financial Intermediation, 29, 1-18. https://doi.org/10.1016/j.jfi.2016.08.001

[32] Agbodji, A. S. S., Nys, E., and Paimanova, V. (2024). Climate Threats to Bank Default Risk and Financial Stability: Any Market Concern about the ECB 2022 Climate Risk Stress Test? SSRN Working Paper. https://doi.org/10.2139/ssrn.4968336

[33] Autorite de controle prudentiel et de resolution (2021). A first assessment of financial risks stemming from climate change: main results of the 2020 climate pilot exercise (English edition). Banque de France and ACPR, June 2021. https://acpr.banque-france.fr/system/files/2025-02/20210602_as_exercice_pilote_english.pdf

[34] European Banking Authority. EU-wide transparency exercise, credit-risk templates, vintages 2022 and 2025. Dataset. https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise

[35] Eurostat. Quarterly registrations of new businesses and declarations of bankruptcies (sts_rb_q), indicator BKRT, EA20. Dataset. https://ec.europa.eu/eurostat/databrowser/product/view/sts_rb_q

[36] Insolvency Service. Company insolvency statistics, record-level by Standard Industrial Classification. Dataset, accessed via the companion study. https://www.gov.uk/government/collections/insolvency-service-official-statistics

[37] Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212.

## Appendix

### Appendix A. The digitised ECB projection and the section concordance

The 22 digitised Chart 14 values, in basis points of risk-weighted exposure amount, are: crop and animal production 216.0, forestry 86.0, mining 343.0, food, beverages and tobacco 75.3, textiles, wood and paper 87.0, refined petroleum products 533.6, chemicals 92.8, pharmaceutical and rubber 92.8, minerals 272.7, basic metals 152.5, electronics and machinery 68.4, motor vehicles 59.6, furniture 97.7, electricity and energy supply 196.4, water collection 86.0, constructions 79.2, wholesale and retail trade 84.0, land transport 239.4, water transport 213.1, air transport 198.4, storage and post 109.5, real estate 45.0. The maximum axis-label calibration residual is 0.134 basis points, and the recovered primitives are recorded in the results file as 18 rectangles and 2 closed polygons.

Aggregated by the pre-registered concordance, the unweighted section-mean projection values in basis points are A 151.0, B 343.0, C 153.2, D 196.4, E 86.0, F 79.2, G 84.0, H 190.1 and L 45.0. The adjacent gaps in the implied section ordering, in basis points, are L to F 34.2, F to G 4.8, G to E 2.0, E to A 65.0, A to C 2.24, C to H 36.86, H to D 6.3 and D to B 146.6. The four gaps at or below about 6 basis points are why the pre-registered stress certificate failed at a section-ranking stability of 0.358. Consistent with the pre-registered consequence of that failure, no statement anywhere in this paper asserts an ordering among these sections; the values are reported so that a future scorer can reproduce the propagation, and each carries a stress standard deviation of about 3.6 to 3.8 basis points.

### Appendix B. The realised euro-area sectoral registers

Table B1. EBA transparency realisation panel: fixed set of 76 euro-area banks, change in the non-performing ratio and in the accumulated-impairment ratio by NACE section, 2021-12 to 2024-12, in percentage points. The nine sections used in the confrontation are A, B, C, D, E, F, G, H and L.

| section | change in NPE ratio (pp) | change in impairment ratio (pp) |
|---|---:|---:|
| A | -0.28 | -0.04 |
| B | -1.84 | -0.92 |
| C | -0.05 | -0.37 |
| D | +0.21 | -0.08 |
| E | -0.75 | -0.16 |
| F | -1.70 | -1.27 |
| G | -0.20 | -0.34 |
| H | -1.81 | -0.90 |
| I | -3.40 | -2.00 |
| J | +0.05 | -0.26 |
| K | -0.55 | -0.37 |
| L | +0.80 | -0.03 |
| M | -0.01 | -0.29 |
| N | -0.86 | -0.48 |
| O | -0.53 | -0.44 |
| P | +0.07 | -0.20 |
| Q | +0.70 | +0.08 |
| R | -3.90 | -2.32 |
| S | -0.53 | -0.54 |

Table B2. Eurostat bankruptcy-declaration index (2021 = 100, EA20, not seasonally adjusted): percentage change of the 2022 to 2024 mean relative to 2021, by activity grouping.

| grouping | change (per cent) |
|---|---:|
| B-E (industry) | +42.6 |
| F (construction) | +46.0 |
| G (trade) | +47.9 |
| H (transport and storage) | +62.9 |
| I (accommodation and food) | +73.9 |
| J (information and communication) | +61.7 |
| K-N (financial, real estate, professional, administrative) | +53.3 |
| P-S (education, health, other services) | +89.8 |
| B-S excluding O and S94 (economy-wide) | +50.1 |

### Appendix C. Reproduction

The analysis runs as six deterministic scripts with a fixed seed of zero, executed in order: pre-registration of the rubric, the headline statistic and the two attacks, which runs before any scoring; document scoring against quoted passages; vector digitisation of the ECB chart with both perturbation certificates; realisation-register construction, including one cached live Eurostat pull; the two first-cut confrontations with exact permutation inference; and the two pre-registered attacks. The full pipeline re-runs end to end in about five seconds from cache and reproduced identical figures on a second run. Machine-readable outputs are written to one JSON file per stage, and the project results file is the single source of truth for every number reported above.

Source documents are the six supervisor PDFs of Table 1, recorded in the project data manifest with byte counts and sha256 digests. The realisation inputs are the on-disk EBA transparency vintages reused byte-for-byte from a companion workspace, the companion study's processed insolvency files, and one cached Eurostat API pull. Four further registers were touched only by a reachability check. No account, wall or CAPTCHA was involved on any route, and total new downloads for the analysis stage are well under 1 MB.
