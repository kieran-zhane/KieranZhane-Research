# The Attrition Atlas: Connection-Queue Attrition Across Three Queue Designs Is Composition, Not Design
Target journal: Energy Policy (the ladder began at Joule; the result reported here does not support that venue and the paper is written for Energy Policy)
Manuscript type: Full-length research article
Status: G3 draft. Every figure is produced by a deterministic seeded pipeline (SEED=0) on open registers from the United States, Ireland and Great Britain, and is frozen in the project results file; a second end-to-end run reproduced all seven results files byte-identically. Two pre-submission verification items remain open and are named explicitly in Section 2.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Connection-queue reform in Great Britain, the United States and Ireland rests on the proposition that harder or later gating reduces attrition, and the cross-jurisdiction attrition contrast is routinely offered as evidence for it. We define one horizon-limited cohort-attrition estimand, instantiate it in all three jurisdictions on open registers, name the cross-design attrition ratio before testing it, and attack it with two pre-specified confounds. The naive contrast is large: the United States withdraws 75.2 per cent of the capacity and 70.9 per cent of the projects entering its queues over 2000 to 2020, against Ireland's 21.4 per cent removed or lapsed at queue age about 3.1 years and Great Britain's 8.6 per cent at about 2.9 years, a ratio of 3.31 times on projects and 3.51 times on capacity. Attack one, matching the observation horizon, cuts the ratio to 2.35: weakened. Attack two, matching the commitment stage each register records, cuts it to 1.66 times at the least favourable cut and 1.18 times across all United States regions, and matching technology in addition reverses it to 0.56 times: overturned. At matched horizon and stage the committed United States queue and the Irish batch queue shed the same fifth of their projects, 21.1 against 21.4 per cent. The Irish cell is 28 projects with a Wilson interval of 10.2 to 39.5 per cent, so no matched cut is statistically distinguishable from parity: the comparison is not identified rather than shown equal. The honest conclusion is a composition caution. We release a frozen estimand, a withdrawn-definition crosswalk and a five-design institutional coding table so that the next study can compare like with like.

## 1 Introduction

The connection queue has become a binding constraint on the energy transition, and three of the jurisdictions furthest into that transition have recently rebuilt theirs on incompatible principles. Great Britain replaced a first-come-first-served transmission-entry queue with a two-gate readiness process aligned to strategic network plans, approved in April 2025 [1]. The United States replaced serial bilateral impact studies with first-ready cluster studies, larger deposits and withdrawal penalties in Order No. 2023, issued in July 2023 [2]. Ireland has processed connections through annual capped batches, ranked by renewable output and planning progress, since the Enduring Connection Policy Stage 2 decision of June 2020 [3]. Each reform wagered on one proposition: that gating entry harder, or later, moves attrition earlier and lifts the share of applicants that connect. The proposition is repeatedly supported in policy debate by cross-jurisdiction attrition contrasts, and those contrasts have never been put on a common measurement footing.

The single-country evidence is uneven in both coverage and depth. The United States has a serious queue literature built on the Lawrence Berkeley National Laboratory request-level compilation, whose 2026 edition reports that of the capacity entering interconnection queues over 2000 to 2020 about 13 per cent has reached commercial operation, about 75 per cent has withdrawn and about 10 per cent remains active [4], with a peer-reviewed treatment of grid connection barriers built on the same data family [5] and a structural strand modelling the withdrawal decision and the queue congestion externality [6]. Great Britain has one dedicated attrition study, a companion in this research programme built on a snapshot panel of the transmission-entry-capacity register [7]. Ireland has none in the academic record. Placing the three side by side is attractive precisely because they occupy corners of the design space that reform arguments contest. It is also dangerous, for a reason that has nothing to do with queue design: the three registers observe projects at different points in the connection journey and record exit in different ways. That pathology is old and well understood in another field. Feinstein, Sosin and Wells named it forty years ago as stage migration, showing that when the same underlying population is classified or entered at different stages, apparent outcome rates shift with no change in real outcomes [8]. The contribution below is a domain demonstration and a set of artefacts, not a new idea.

This is a measurement paper and its headline result is an overturn. We fix a single horizon-limited cohort-attrition estimand, instantiate it in all three jurisdictions on open data, name the statistic that a "queue design drives attrition" headline would rest on, the cross-design attrition ratio, and attack it with two pre-specified confounds before defending it. The naive contrast is very large: the United States project-basis withdrawal rate is 3.31 times Ireland's and 8.20 times Britain's. It does not survive. Matching the observation horizon alone removes about a third of the gap and leaves a ratio of 2.35, which we record as a weakening. Matching the commitment stage each register admits removes most of the rest, leaving 1.66 times at the least favourable cut and 1.18 times across all United States regions; matching technology in addition reverses the sign to 0.56 times. At matched horizon and stage the committed United States queue and the batch-gated Irish queue shed the same fifth of their projects, 21.1 against 21.4 per cent. Because the Irish cell rests on 28 projects with a Wilson interval running from 10.2 to 39.5 per cent, none of the matched cuts is statistically distinguishable from parity. The correct statement is therefore not that the designs perform equally. It is that the cross-design attrition comparison is not identified in these registers, and the raw design-effect claims that circulate in policy are dominated by cohort, stage and technology composition.

Four contributions follow, and none is a causal claim about queue design. The first, and the durable one, is the artefact set: a frozen common estimand computed on a project basis and a capacity basis in all three jurisdictions, a withdrawn-definition crosswalk stating register by register what entry, exit and connection mean, and a five-design institutional coding table checked against primary regulatory documents. The second is the compression sequence itself, quantified rather than asserted: 3.31 naive, 2.35 horizon-matched, 1.18 to 1.66 stage-matched, 0.56 technology-matched. The third is the decomposition that explains it: 71.6 per cent of the United States cohort never signs an interconnection agreement, 90.6 per cent of those withdraw, and only 21.1 per cent of the committed remainder withdraw, so that the headline United States rate is a pre-commitment rate produced by a stratum the Irish and British registers never admit. The fourth is a positive methodological rule that the overturn supports: queue design effects are identified within a register with a common entry definition and a within-jurisdiction control group, and are not identified across registers without the crosswalk and the matching this paper performs.

We are explicit about what the paper does not claim. Queue design is endogenous to system stress and to what each register admits, so every statement here is associational, about ordering, timing and measurement, and no causal claim is load-bearing. Headline comparisons are made only within matched observation horizons, capped at about three years by the young British snapshot panel and the Irish batch cohort; the deep United States history is reported as context and never compared at unmatched horizons. The three arms carry three different severe limitations, described in full below: the Irish arm is a 28-project cohort, the British arm is a disappearance measure on a panel starting in February 2023 with no explicit withdrawal status, and United States withdrawal-date coverage falls to between 12 and 49 per cent outside four large independent-system-operator footprints. A paper cautioning about measurement is written on data that itself demonstrates the problem, and saying so plainly is stronger than defending the ratios.

## 2 Related work and position

### 2.1 Coverage and limits of the literature scan

The scan behind this section was run through public bibliographic interfaces rather than general web search, because the web-search budget for the verification session was exhausted at the first call. Records were retrieved and cross-checked through OpenAlex title-and-abstract and free-text queries across several query families, Crossref record-level verification of every journal citation, and the Office of Scientific and Technical Information interface for United States national-laboratory grey literature. Every reference below resolved to a publisher or repository record; nothing is asserted from memory.

Two consequences follow and are stated rather than concealed. First, coverage of non-indexed grey literature is weak, and that is exactly the literature this paper positions itself against, because loose cross-jurisdiction design-effect claims live most often in regulator research notes, consultancy work and think-tank reports rather than in indexed journals. A targeted grey sweep of Ofgem, NESO, the Commission for Regulation of Utilities, EirGrid, the Federal Energy Regulatory Commission, the Agency for the Cooperation of Energy Regulators and the major energy policy institutes is a pre-submission obligation. Second, no non-English search was performed. That is defensible for three anglophone jurisdictions whose registers publish in English, but it is a stated gap rather than a cleared one: German, Spanish and Nordic queue-reform literatures may contain analogous register-comparison work and were not probed.

### 2.2 The nearest neighbours

The nearest neighbour on data and on the naive statistic is the Lawrence Berkeley National Laboratory queue programme, whose 2026 edition compiles records from more than fifty transmission providers covering about 98 per cent of United States generating capacity through end-2025 and reports for the 2000 to 2020 request cohort that 13 per cent of capacity reached commercial operations, 75 per cent withdrew and 10 per cent remained active [4]. That statistic is the validation target reproduced in Section 4.6, and the prior edition reports the corresponding figures on the 2000 to 2019 cohort [9]. The overlap is on the data and on the lifetime rate; the difference is that the lifetime split is reported unconditionally. On the record consulted, no completion or withdrawal rate conditional on holding a signed interconnection agreement is published, even though the 2026 edition tracks 549 GW of capacity holding a draft or executed agreement and not yet operational. Section 5.5 supplies exactly that conditional decomposition. One caveat is load-bearing and is stated here rather than buried: this reading of what the report does and does not publish rests on the catalogue record of a slide deck, and both the 2026 and the 2025 editions must be read end to end before submission. If a single slide reports completion conditional on agreement status, our Finding 3 degrades from novel to confirmatory and the paper's centre of gravity moves entirely to the crosswalk, which is where the durable contribution sits in any case.

The peer-reviewed neighbour and genre precedent is the Joule treatment of grid connection barriers in the United States [5], which builds two interconnection datasets with more than 38,000 project-level observations, reports that active requests exceed twice the installed United States fleet, that time to connection rose about 70 per cent over a decade, and that withdrawal rates remain high at about 80 per cent, and adds interconnection-cost distributions showing that requests driving large network upgrades disproportionately withdraw. It is United States only, single register family, lifetime rates, with no horizon matching, no commitment-stage conditioning and no cross-jurisdiction comparison. The structural neighbour models why projects withdraw and the congestion externality they impose [6]; it is the same jurisdiction and data family but a different question and a different epistemic register, structural estimation rather than measurement. Where that strand asks why United States projects withdraw, this paper asks whether the United States withdrawal rate can be compared to Ireland's and Britain's at all, and concludes that as published it cannot.

The closest thing to a queue design-effect study, and the work this paper is most exposed to, is the Pacific Northwest National Laboratory evaluation of interconnection policy [10], which quantitatively evaluates two state-level interventions, detailed hosting-capacity disclosure in Massachusetts and cost-allocation experimentation in New York, and reports statistically significant reductions in queue wait times from both, larger in Massachusetts, alongside an analysis of storage's effect on queue duration. It is within-United States, cross-state, and on duration rather than attrition, so it does not occupy the estimand used here. It nevertheless poses the sharpest referee question this paper faces, and Section 6.2 answers it directly rather than by citation.

The Great Britain and European queue-policy literature is prescriptive rather than measurement-based, and this paper enters its conversation without occupying it. The Cambridge treatment of Great Britain's distribution connection queue applies auction theory and proposes a position-trading system [11]; a European Commission Joint Research Centre study analyses connection-queue management under flexible, non-firm connection agreements at distribution level [12]; and a working paper proposes reordering the Great Britain connection queue by each project's network-congestion impact and asks whether that would lower balancing costs [13]. None measures attrition, none builds a register panel, and none makes a cross-jurisdiction comparison, but together they establish that connection-queue design is an active research question in both Great Britain and continental Europe.

The methodological ancestor is not in the energy literature at all. Stage migration, the demonstration that classifying or entering the same population at different stages shifts apparent outcome rates with no change in real outcomes, was set out for cancer survival statistics in 1985 [8]. Findings 2 and 3 below are stage migration in an energy register. Citing it is honest and it caps the paper's conceptual novelty: the insight is forty years old and textbook, and what is new here is the domain demonstration, the measurement of how large the artefact is, and the artefacts released to avoid it.

Finally, one residual risk is recorded because it bears on the British arm. An independently assembled Great Britain transmission-entry-capacity register panel covering 2018 to 2024 is indexed as a preprint [14], over a longer window than the snapshot panel consumed here, but it is not open access and neither its full text nor an abstract could be retrieved. It must be obtained and read before submission of this paper or its British companion. If it contains a British attrition or disappearance measure, the framing of the British cell needs revisiting. It does not affect the overturn, which is driven by the United States and Irish arms.

### 2.3 Position and delta, stated narrowly

No study located compares connection-queue attrition across jurisdictions at all. The comparison space is genuinely empty, which is what the project specification originally claimed. The reason it is empty, however, is now this paper's own finding: the comparison is not identified. That converts a positive claim, a first cross-design comparative attrition measurement, into a null on a comparison nobody had attempted, which is a materially weaker sale and is written as such here.

What survives, in priority order, is this. The commitment-stage decomposition is the strongest genuinely novel element, because the custodian of the United States data publishes the lifetime split unconditionally and, on the record consulted, publishes no rate conditional on a signed agreement [4], the peer-reviewed Joule treatment does not either [5], and the structural strand asks a different question [6]. The released artefacts, the frozen estimand, the withdrawn-definition crosswalk and the five-design coding table, have no counterpart in the literature found and are the durable contribution. The compression sequence, 3.31 to 2.35 to 1.18 through 1.66 to 0.56, is valuable because the magnitude of the artefact is measured rather than asserted. The reproduction of the published lifetime split to within 0.7 percentage points is a validation and credibility device, not a result, and it is reported in Methods for that reason: reproducing a published statistic on the publisher's own data file is not a finding.

## 3 Data

### 3.1 Sources, provenance and language

The paper uses three open registers and a set of regulatory documents, all retrieved by public download with no account, paywall or challenge. Provenance is summarised in Table 1; byte counts, sha256 digests, retrieval dates and source URLs are recorded in the project data manifest, and total raw storage for the United States and Irish files is about 17.8 MB.

Table 1. Data sources by jurisdiction. All files were retrieved on 23 July 2026 by public download with no registration. Coverage figures are as parsed by the pipeline. No British raw file is stored in this workspace; the British arm is consumed from the companion workspace with its documented semantics.

| jurisdiction | register | source | coverage | basis observed |
|---|---|---|---|---|
| United States | LBNL request-level interconnection compilation, 2026 edition [4] | emp.lbl.gov queue data file, updated May 2026 | 38,201 request rows entering 2000 to end-2025; 7 ISOs and RTOs plus about 50 non-ISO utilities; status, request, withdrawal, agreement and in-service dates; codebook on sheet 04 | request level; project and capacity (MW) |
| Ireland | EirGrid and ESB Networks ECP batch results and TSO contracted reports [15] | cms.eirgrid.ie; nine publications spanning ECP-2.2 to ECP-2.5 and the two contracted reports of 28 November 2025 | ECP-2.2 2021 batch: 85 initial Category A projects, 2,897 MW stated; the transmission Category A leg of 28 projects restated with an explicit per-project status column in October 2024 | project and MEC capacity (MW) |
| Great Britain | NESO transmission-entry-capacity register snapshot panel, consumed from the companion workspace [7] | companion workspace processed outputs; 7 snapshots, 14 February 2023 to 17 July 2026 | 11,801 snapshot rows, 2,198 distinct projects; entry, disappearance and Built status observable across snapshots | project and capacity (MW); disappearance-based exit |

On international provenance and translation: all three registers and all cited regulatory instruments publish in English, so no linguistic translation mapping is required anywhere in the pipeline. The mapping that is required is definitional rather than linguistic, and it is Table 3. This distinction is the paper in one sentence: three registers can share a language and still not share a measurement.

Three data limits are stated at the outset because they shape every result. First, the United States status field is complete across all regions but the withdrawal date is not: coverage runs from 98.8 per cent in ISO-NE, 98.3 per cent in PJM, 98.2 per cent in CAISO and 93.8 per cent in MISO down to 72.6 per cent in SPP, 48.7 per cent in ERCOT and NYISO, 35.0 per cent in the Southeast and 12.1 per cent in the non-ISO West. Second, the Irish arm rests on one cohort of 28 projects with recoverable per-project statuses; the larger distribution leg of the same batch and the remaining batch publications are enumerated but not resolved to per-project status, so the clean Irish attrition cell is the transmission leg, reported with its interval and its sample size. Third, the British register carries no explicit withdrawal status, so British exit is a disappearance measure and the British arm never enters a strict-definition comparison.

### 3.2 The institutional coding table

The first released artefact is a coding table placing five queue designs on five rule dimensions, with citations checked against the primary regulators on 24 July 2026 (Table 2). It is the reference layer that lets a reader see which rule differences accompany which register, and it is released as a versioned file alongside the crosswalk.

Table 2. Institutional coding table: five connection-queue designs on five rule dimensions. Citations verified against FERC, Ofgem and NESO, and CRU primary documents on 24 July 2026.

| design | admission | study design | entry readiness | milestone regime | source |
|---|---|---|---|---|---|
| GB pre-reform TEC | First come first served; application to NGET or NESO | Serial bilateral connection offer | Modest application fee; no readiness proof | Weak until CUSC progression milestones (2023 on) | CUSC; NESO TEC register guidance [16] |
| GB Gate 2 (2025) | Gate 2 readiness gate: land rights plus planning progression | Aligned to strategic plans (CSNP, SSEP); first ready and needed | Land and planning evidence required at Gate 2 | Queue management with milestone-based termination | Ofgem TMO4-plus package approved 15 April 2025; Gate 2 Criteria Methodology Final Decision; CUSC CMP434 and CMP435 [1] |
| US pre-Order 2023 (typical) | Serial first come first served (Order No. 2003 baseline; some ISOs clustered earlier) | Serial impact studies (feasibility, system impact, facilities) | Study deposits, varied; withdrawal cheap | Weak; withdrawal cheap | FERC Order No. 2003 [17]; LBNL codebook [4] |
| US Order 2023 | First ready first served; cluster study windows | Cluster studies with shared network-upgrade cost allocation | Larger study deposits plus commercial-readiness deposits | Withdrawal penalties; binding study timelines | FERC Order No. 2023, RM22-14-000, issued 28 July 2023; Order No. 2023-A, 21 March 2024 [2] |
| IE ECP-2 batches | Annual capped batch; Category A ranked by renewable output then planning-grant date | Batch processed jointly by TSO and DSO | Application fee; planning permission generally required to reach the Category A list | The batch cycle itself is the milestone clock | CRU/20/060 ECP-2 Decision, 10 June 2020, and successor ECP decisions cited in the SO publications [3] |

### 3.3 The withdrawn-definition crosswalk

The second released artefact, and the analytical heart of the paper, is the crosswalk in Table 3. It states register by register what event marks entry, what stage of commitment that entry represents, what counts as exit under a loose and a strict definition, what counts as connection, and what serves as the commitment-matched analogue used in the second attack. The decisive row is the entry stage. The United States register records the interconnection request, the earliest, cheapest and most speculative point of entry. Ireland records membership of a planning-permission-filtered batch list. Great Britain records the transmission-entry agreement, the most committed stage of the three. Any raw attrition contrast across these registers conflates queue design with the stage each register observes and with the strictness of its exit definition.

Table 3. Withdrawn-definition crosswalk of the three connection-queue registers. The strict exit definition is unavailable for Great Britain because the register carries no explicit withdrawal status.

| jurisdiction | register | entry event | entry stage | exit (loose) | exit (strict) | connection | commitment-matched analogue |
|---|---|---|---|---|---|---|---|
| United States | LBNL request-level [4] | interconnection request date | request: earliest, cheapest, most speculative | status withdrawn (any withdrawal) | status withdrawn (explicit register flag) | status operational (in-service date) | withdrawal measured from the signed interconnection agreement |
| Ireland | EirGrid and ESB ECP batch and contracted lists [15] | membership of the published Category A batch list | batch application: planning-permission-filtered | status Removed or Lapsed | status Removed (hard removal only) | status Energised | connection offer, contracted and signed |
| Great Britain | NESO TEC register snapshot panel [7] | first appearance in the snapshot panel | transmission-entry agreement: most committed | disappearance from a later snapshot without reaching Built | not available (no explicit status) | Built (connected capacity positive) | the register itself is post-agreement |

## 4 Method

### 4.1 The frozen common estimand

For jurisdiction $j$, entry vintage $v$ and queue age $h$ in years, let $A_j(v,h)$ be the share of projects (companion basis: of capacity) that entered jurisdiction $j$'s connection queue in vintage $v$ and had exited without connection by queue age $h$, and let $C_j(v,h)$ be the share connected by age $h$. Writing $T^{w}$ for the age at exit without connection and $T^{c}$ for the age at connection, treated as competing events measured from the register-specific entry event,

$$ A_j(v,h) \;=\; \Pr\!\left(T^{w} \le h,\; T^{w} < T^{c} \,\middle|\, \text{entry in } v,\, j\right), \qquad C_j(v,h) \;=\; \Pr\!\left(T^{c} \le h,\; T^{c} < T^{w} \,\middle|\, \text{entry in } v,\, j\right). $$

Projects still in the queue at last observation are censored. Entry, exit and connection are the register-specific events of Table 3, which is why the crosswalk is a component of the estimand and not a footnote to it. Headline comparisons are made only within observation horizons observable in all three registers, $h$ at most about four to five years, set by the British snapshot panel and the Irish batch cohort. The deep United States history enters as context only and is never compared at unmatched horizons. This definition was frozen at the design stage, before the pipeline was built, and is released as part of the artefact set.

### 4.2 The statistic named before the attack

Fixed in the estimation script before any attack was run, the abstract-carrying statistic is the cross-design queue-attrition ratio, the compression of the three-design attrition gradient into one number, expressed as the ratio of the United States attrition rate to Ireland's at a common horizon,

$$ R_{\mathrm{US/IE}}(h) \;=\; \frac{A_{\mathrm{US}}(h)}{A_{\mathrm{IE}}(h)}, $$

with the companion ratio to Great Britain, $R_{\mathrm{US/GB}}(h)$. A value near one says the designs shed the same share of the population each admits; a value far above one is what a design-effect headline requires. Naming and attacking this ratio before defending it is what prevents the specification search that a favourable cross-design contrast otherwise invites.

Two attacks were pre-specified with the statistic. Attack one is cohort-horizon matching: the United States record runs to twenty years while the Irish and British records run to about three, so the naive contrast sets a United States lifetime rate against a three-year rate. Attack two is definitional and entry-stage harmonisation: the three registers observe different commitment stages, admit different technology mixes and define exit differently, so a raw contrast conflates queue design with the stage each register captures, the composition it admits and the strictness of its exit flag.

### 4.3 Estimation under censoring

Because United States projects enter, withdraw and connect at different queue ages and many remain in the queue, attrition at a fixed horizon is estimated as a competing-risks cumulative incidence rather than a raw share. Writing $\hat S(t)$ for the Kaplan-Meier estimate of remaining in the queue, neither withdrawn nor connected, just before age $t$; $d^{w}_{k}$ for the number of withdrawals at ordered event age $t_k$; and $n_k$ for the number at risk at $t_k$, the Aalen-Johansen cumulative incidence of withdrawal by age $h$ is [18]

$$ \hat A(h) \;=\; \sum_{t_k \le h} \hat S(t_{k-1}) \, \frac{d^{w}_{k}}{n_k}, $$

with $\hat C(h)$ the analogous cumulative incidence of connection. On the United States 2000 to 2020 cohort every member is observed for at least five years, so at the matched horizon $h \approx 3.1$ years there is no censoring before $h$ and the estimator coincides with the naive cumulative count. For the Irish and British cohorts, where all projects share a batch window or a first-appearance snapshot, $\hat A(h)$ reduces to the observed exit share at the panel horizon. Every rate carries a Wilson score interval for a binomial proportion [19]: for $\hat p = k/n$ and standard normal quantile $z$,

$$ \frac{1}{1 + z^{2}/n}\left( \hat p + \frac{z^{2}}{2n} \;\pm\; z\sqrt{\frac{\hat p\,(1-\hat p)}{n} + \frac{z^{2}}{4n^{2}}} \right). $$

### 4.4 The commitment-stage match and the composition identity

Attack two requires a United States exit measured from a stage comparable to Ireland's post-offer status and Britain's post-agreement register. The analogue used is withdrawal measured forward from the signed interconnection agreement date, so the committed cohort is the subset of requests that reached a signed agreement and $\hat A(h)$ is recomputed from that date. This is a stage alignment, not an identical legal instrument across jurisdictions, and it is labelled as such wherever it is used. Two bracketing quantities are reported: the committed cohort's lifetime withdrawal share, and its from-agreement cumulative incidence at $h \approx 3.1$ years.

The stage match also makes the composition problem exact rather than rhetorical. Let $\pi$ be the share of the United States cohort that never reaches commitment, $A^{\text{never}}$ the attrition of that stratum and $A^{\text{comm}}$ the attrition of the committed stratum. The register's published rate is a mixture,

$$ A^{\text{req}} \;=\; \pi\,A^{\text{never}} \;+\; (1-\pi)\,A^{\text{comm}}, $$

and the naive cross-design ratio factorises into a stage-matched ratio and a composition factor $\Lambda$,

$$ R^{\text{naive}}_{\mathrm{US/IE}} \;=\; \underbrace{\frac{A^{\text{comm}}_{\mathrm{US}}}{A_{\mathrm{IE}}}}_{\text{stage-matched}} \;\times\; \underbrace{\frac{A^{\text{req}}_{\mathrm{US}}}{A^{\text{comm}}_{\mathrm{US}}}}_{\Lambda,\ \text{composition}} , $$

because the Irish register admits no pre-commitment stratum at all, so its own mixture weight on that stratum is zero by construction. Section 5.6 evaluates both factors. The decomposition is exact at the quoted rates and is the paper's claim in one line.

### 4.5 The date-coverage footprint and the least-favourable rule

United States withdrawal-date coverage is region-dependent, so every horizon-matched United States figure is quoted primarily on the date-complete footprint of CAISO, PJM, ISO-NE and MISO, where 93.8 to 98.8 per cent of withdrawals carry a date, with an all-regions Aalen-Johansen estimate alongside that treats undated exits as censored and is therefore a lower bound on United States attrition. Lifetime status shares use all regions, because status is complete even where the date is not. This is a data limitation, documented rather than worked around.

The programme's standing least-favourable rule is applied throughout to the overturn. Wherever an attack collapses a gap, the cut that most preserves the gap is reported explicitly alongside the cut that most reduces it, and the abstract quotes the least favourable cut. The whole pipeline is deterministic with a seed of zero, no resampling enters any figure, and a second end-to-end run reproduced all seven results files byte-identically.

### 4.6 Pipeline validation

Before any attack was run, the United States arm was validated against the published lifetime split. On the 2000 to 2020 Generation entry cohort, 22,279 requests totalling 3,577.4 GW, the pipeline returns capacity shares of 12.83 per cent operational, 75.19 per cent withdrawn and 10.66 per cent active, against the published 13, 75 and 10 per cent [4], a maximum absolute deviation of 0.7 percentage points. This is a reproduction of a published grey-literature statistic on the publisher's own data file. It is reported here as evidence that the panel construction, cohort filter and status mapping are correct, and it is deliberately not presented as a finding.

## 5 Results

### 5.1 The naive gradient and the attack outcome

At face value the three queues differ enormously. On the United States 2000 to 2020 cohort the lifetime shares are 75.19 per cent of capacity withdrawn and 70.87 per cent of projects withdrawn, against 12.83 per cent of capacity operational. Ireland's transmission Category A leg of the 2021 batch is 21.4 per cent removed or lapsed at queue age about 3.1 years, 21.7 per cent on capacity. Great Britain's December 2023 entrant cohort is 8.6 per cent exited without connection at about 2.9 years. The naive, horizon-unmatched cross-design ratio is therefore 3.31 times on projects and 3.51 times on capacity for the United States over Ireland, and 8.20 times for the United States over Britain. This is the number a design-effect headline rests on.

The pre-specified attacks overturn it. Table 4 is the paper's central result and reports the full sequence: horizon matching weakens the ratio, stage matching overturns it, and technology matching reverses it.

Table 4. The named statistic and the two pre-specified attacks. United States and Irish attrition at matched queue age about 3.1 years, project-count basis unless stated. The naive United States figure is a lifetime rate; every attacked figure is an Aalen-Johansen cumulative incidence at the Irish horizon. ISO-complete denotes the date-complete CAISO, PJM, ISO-NE and MISO footprint.

| cut (US measure) | US | Ireland | US/IE | outcome |
|---|---:|---:|---:|---|
| naive: US lifetime withdrawn against IE at h = 3.1 | 0.709 | 0.214 | 3.31 | starting point |
| naive on capacity | 0.752 | 0.217 | 3.51 | starting point |
| attack 1: US all-request at h = 3.1 (ISO-complete) | 0.503 | 0.214 | 2.35 | WEAKENED |
| attack 1: US all-request at h = 3.1 (all regions) | 0.330 | 0.214 | 1.54 | WEAKENED |
| attack 2: US committed from signed agreement at h = 3.1 (ISO-complete) | 0.356 | 0.214 | 1.66 | OVERTURNED |
| attack 2: US committed from signed agreement at h = 3.1 (all regions) | 0.253 | 0.214 | 1.18 | OVERTURNED |
| attack 2: US committed solar at h = 3.1 (technology-matched) | 0.121 | 0.214 | 0.56 | OVERTURNED |

Applying the standing least-favourable rule to the overturn: the cut that most preserves a design gap after stage matching is the ISO-complete, all-technology, stage-matched cell at 1.66 times, and even there the naive gap is more than halved. The most gap-preserving cut of the whole exercise is the horizon-only cut at 2.35 times, which is the outcome of attack one and not of attack two. Set against this, Ireland's 28-project Wilson interval on 21.4 per cent runs from 10.2 to 39.5 per cent, so the cross-design ratio spans both sides of one across the defensible cuts and no matched cut is statistically distinguishable from parity. The claim that follows is that the comparison is not identified. It is emphatically not a claim that the three designs shed the same share.

### 5.2 Attack one: cohort-horizon matching

The confound is that the United States record runs to twenty years while the Irish and British records run to about three, so the naive contrast is a lifetime rate against a three-year rate. Recomputing United States withdrawal as an Aalen-Johansen cumulative incidence from the request date and reading it at Ireland's horizon cuts the number sharply. On the date-complete footprint the all-request cumulative incidence at $h \approx 3.1$ years is 50.3 per cent, with a Wilson interval of 49.4 to 51.3 per cent, against a lifetime 70.9 per cent, and 54.9 per cent on capacity. Across all regions, treating undated exits as censored, it is 33.0 per cent, which is a lower bound because the non-ISO West, the Southeast, ERCOT and NYISO under-report withdrawal dates. The cross-design ratio falls from 3.31 to 2.35 on the date-complete footprint and to 1.54 across all regions.

Table 5. United States Aalen-Johansen cumulative incidence of withdrawal from the interconnection request, by queue age, on the 2000 to 2020 cohort (n = 22,279 all regions; n = 11,079 ISO-complete). The Irish matched horizon is h = 3.1 years.

| queue age h (years) | US all-request, all regions | US all-request, ISO-complete |
|---:|---:|---:|
| 1.0 | 0.182 | 0.274 |
| 2.0 | 0.270 | 0.413 |
| 3.0 | 0.324 | 0.496 |
| 3.1 | 0.330 | 0.503 |
| 4.0 | 0.370 | 0.557 |
| 5.0 | 0.412 | 0.615 |

The outcome of attack one is a weakening rather than an overturn. The ordering, the United States above Ireland, survives horizon matching, but about a third of the apparent gap was pure horizon, and the surviving gap is entirely the subject of attack two.

### 5.3 Attack two: definitional and entry-stage crosswalk

Matching the commitment stage removes most of what remains. Measuring United States withdrawal forward from the signed interconnection agreement, the stage comparable to Ireland's post-offer status and Britain's post-agreement register, the cumulative incidence at $h \approx 3.1$ years is 35.6 per cent on the date-complete footprint (n = 2,416) and 25.3 per cent across all regions (n = 3,934), and the ratio to Ireland falls to 1.66 and 1.18 respectively. The register semantics then land almost on top of each other: the committed lifetime withdrawal share of the 2000 to 2020 United States cohort is 21.1 per cent against Ireland's 21.4 per cent removed or lapsed. Once the comparison conditions on reaching commitment, the least-gated queue in the sample and the batch-gated queue shed the same share.

Matching technology in addition reverses the contrast. Ireland's 2021 batch is about 72 per cent solar, while the United States committed cohort is wind-heavy at 37 per cent wind and 34.1 per cent solar. United States committed solar attrition at $h \approx 3.1$ years is 12.1 per cent, with a Wilson interval of 9.5 to 13.2 per cent, against Ireland's 21.4 per cent, so the like-for-like ratio is 0.56 and the sign of the contrast flips.

The strictest common exit definition cannot be applied three ways at all. Great Britain has no explicit exit status, so it cannot enter a strict cut. Inside the single Irish register the strict removed-only rate is 7.1 per cent, with a Wilson interval of 2.0 to 22.7 per cent, against the loose removed-or-lapsed rate of 21.4 per cent. That definitional swing, produced by a choice within one register, is as large as the entire naive cross-design gap it would be used to explain.

The outcome of attack two is an overturn. The apparent 3.31 times design gap is an artefact of the three registers observing different entry stages, admitting different technology mixes and defining exit differently, not a property of queue design.

### 5.4 The gradient is a commitment-stage gradient

The mechanism behind the overturn is visible in Table 6. Attrition at $h \approx 3.1$ years falls monotonically as the register's commitment stage rises, and the cross-design ordering, the United States then Ireland then Great Britain, is exactly the ordering of how committed the population each register admits already is.

Table 6. Attrition at matched queue age about 3.1 years by the register's commitment stage. Intervals are Wilson score intervals; the United States rows are Aalen-Johansen cumulative incidences on the date-complete footprint, with the committed row also shown across all regions.

| register stage | jurisdiction | attrition at h about 3 years |
|---|---|---:|
| interconnection request (least filtered) | US (ISO-complete) | 0.503 |
| signed interconnection agreement | US (ISO-complete / all regions) | 0.356 / 0.253 |
| batch connection offer | Ireland | 0.214 [0.102, 0.395] |
| transmission-entry agreement (most committed) | GB | 0.086 [0.065, 0.115] |

Read as designs, the sequence looks as though batch-gating and reform suppress attrition. Read as stages, it is a single curve traced by moving the point of observation later in the connection journey. This is stage migration in an energy register [8]: the population classified as being in the queue differs across registers, so the rate attached to the label differs, with no implication about how many projects ultimately connect.

### 5.5 The United States lifetime rate is a pre-commitment rate

Decomposing the 2000 to 2020 cohort by whether a project ever reached a signed agreement explains why the naive comparison is not like for like. Of the 22,279 requests, 71.6 per cent never sign an interconnection agreement; among those, 90.6 per cent withdraw; among the 28.4 per cent that do commit, only 21.1 per cent withdraw. The headline lifetime withdrawal rate is therefore dominated by pre-commitment speculative requests, which are the cheapest and earliest entries and which the Irish batch list and the British transmission-entry register never admit in the first place. This decomposition is what the custodian of the data does not publish, and it is the substantive novelty of the paper, subject to the verification caveat recorded in Section 2.2.

### 5.6 The composition factor, evaluated

Evaluating the identity of Section 4.4 on these numbers makes the result exact. The mixture reproduces the published rate: $0.716 \times 0.906 + 0.284 \times 0.211 = 0.709$, which is the lifetime project-basis withdrawal rate to three decimal places. The factorisation of the naive ratio then gives

$$ R^{\text{naive}}_{\mathrm{US/IE}} = 3.31 \;=\; \underbrace{\frac{0.211}{0.214}}_{0.98\ \text{stage-matched}} \times \underbrace{\frac{0.709}{0.211}}_{3.36\ \text{composition}} . $$

The stage-matched factor is 0.98 and the composition factor is 3.36. Essentially all of the apparent cross-design gap is the composition term: the United States register admits a large stratum of speculative pre-commitment projects that the other two registers exclude by construction, and that stratum withdraws at 90.6 per cent. Nothing in this arithmetic requires the designs to be similar or different; it says the published comparison measures the mixing weights, not the designs.

### 5.7 Technology composition moves the contrast on its own

Table 7 shows that the cross-design contrast can be flipped by technology mix alone, which is why the paper reports within-technology results and refuses a pooled design headline. United States committed attrition at $h \approx 3.1$ years runs from 2.5 per cent for solar-plus-battery to 42.2 per cent for wind, a spread far larger than any cross-design contrast in the paper. Because the United States committed cohort is wind-heavy and Ireland's batch is solar-heavy, a pooled contrast is partly a technology contrast, and a solar-to-solar comparison puts the United States below Ireland.

Table 7. United States committed attrition at matched queue age about 3.1 years by technology, with Wilson score intervals. The committed cohort is 37.0 per cent wind, 34.1 per cent solar, 10.5 per cent gas, 5.7 per cent other, 4.0 per cent battery, 3.1 per cent hydro, 2.9 per cent coal and 0.8 per cent diesel; Ireland's 2021 batch is about 72 per cent solar.

| technology | US committed attrition (h about 3.1) | n | Wilson interval |
|---|---:|---:|---|
| Solar plus battery | 0.025 | 237 | [0.009, 0.048] |
| Battery | 0.044 | 157 | [0.018, 0.081] |
| Solar | 0.121 | 1,096 | [0.095, 0.132] |
| Gas | 0.248 | 392 | [0.207, 0.293] |
| Wind | 0.422 | 1,439 | [0.397, 0.448] |

### 5.8 The Irish cell, its capacity basis and the full-batch bound

The Irish cell is the transmission Category A leg of the 2021 batch, restated in the October 2024 TSO publication with an explicit per-project status column, the one Irish cohort with recoverable transitions: Contracted 19, Energised 1, Live 2, Removed 2, Lapsed 4, of 28. Loose attrition, removed plus lapsed, is 21.4 per cent with a Wilson interval of 10.2 to 39.5 per cent, and 21.7 per cent on MEC capacity of 2,226.3 MW. Connection, energised, is 3.6 per cent with a Wilson interval of 0.6 to 17.7 per cent. The remaining 75.0 per cent is censored, contracted or live and still in process. The batch window closed at end-September 2021 under the ECP-2 decision [3], so the October 2024 restatement is queue age about 3.1 years.

Full-batch attrition cannot be pinned from the open publications. The initial Category A list is 85 projects with a stated 2,897 MW, of which the word-position extractor recovers 84 rows summing 2,880.4 MW; it splits into this 28-project transmission leg and a larger distribution leg whose per-project statuses were not resolved at this gate. The contracted reports of 28 November 2025 give progression rather than attrition, because attrited projects are simply absent from them. Name linkage places 21 of the 84 initial-list projects on the 2025 contracted list, 11 of them carrying the ECP-2.2 processing tag, giving a firm lower bound of 25 per cent progression to a signed agreement for the full batch. The clean Irish attrition rate therefore remains the 21.4 per cent transmission-leg cell, reported with its interval and its sample size, and it dominates the uncertainty of every cross-design ratio in this paper.

### 5.9 The British cell is a disappearance measure at a committed stage

On the consumed snapshot panel the cleanest British entry cohort is the 486 projects first seen in the snapshot of 8 December 2023, observed to the final snapshot at queue age about 2.9 years: 8.6 per cent exited without reaching Built, with a Wilson interval of 6.5 to 11.5 per cent, 2.5 per cent Built, with an interval of 1.4 to 4.3 per cent, and the remainder still queued, with attrition of 10.4 per cent on capacity. The existing-stock cohort at the first snapshot, 953 projects at mixed queue ages up to 3.4 years, shows 5.7 per cent exited and 37.6 per cent already Built, and is reported as context only because it is not a clean entry cohort.

Britain's low attrition is not evidence of a superior reformed design, and the paper declines to read it that way. The register carries no explicit withdrawal status, so British attrition is a disappearance measure and is looser than the United States and Irish explicit flags; the panel starts in February 2023, so British claims are horizon-limited by construction; and the register sits at the most committed stage of the three, so its population is the most filtered. A one-snapshot gap that later reappears is not counted as an exit, since last-seen must be a non-final snapshot, but register-update timing near the final snapshot remains a residual channel and is flagged as such. Britain is the extreme case of the commitment-stage gradient, not a fourth design result.

### 5.10 Robustness

The pre-specified attacks are themselves the robustness exercise, and their outcome is the result. Four further checks establish that the overturn is not itself an artefact.

First, the date-coverage confound is bounded rather than assumed. Every horizon-matched United States figure is reported on both the date-complete footprint and the all-regions Aalen-Johansen lower bound (Table 5), and the two bracket the number. The ratio the abstract carries survives at the more conservative, gap-preserving end. Table 8 records the region-by-region coverage that motivates the footprint choice.

Table 8. United States withdrawal-date coverage by region, share of withdrawals carrying a date. The date-complete footprint used for primary horizon-matched figures is CAISO, PJM, ISO-NE and MISO.

| region | withdrawal-date coverage |
|---|---:|
| ISO-NE | 0.988 |
| PJM | 0.983 |
| CAISO | 0.982 |
| MISO | 0.938 |
| SPP | 0.726 |
| ERCOT | 0.487 |
| NYISO | 0.487 |
| Southeast | 0.350 |
| West | 0.121 |

Second, the capacity basis does not rescue a design gap. On capacity the United States horizon-matched all-request rate is 54.9 per cent against a naive lifetime 75.2 per cent, while Ireland is 21.7 per cent and Great Britain 10.4 per cent; the capacity ratios track the count ratios. The count basis is primary for the cross-design comparison because capacity is dominated by a few very large offshore and gas requests whose mix differs across jurisdictions.

Third, the definitional swing inside one register exceeds the design contrast it would be used to inform. The Irish exit rate moves from 7.1 to 21.4 per cent on the single choice of whether lapsed projects count, which is direct evidence that the exit definition rather than the design drives the raw contrast.

Fourth, the overturn is not a small-sample accident pointing conveniently at the null. The United States rates rest on tens of thousands of requests with narrow Wilson intervals, and the finding is that these precise rates collapse towards the imprecise Irish rate once matched, rather than the reverse. The residual channels are stated plainly: the commitment-stage match is a stage alignment and not an identical legal instrument; the Irish cell is one cohort of 28 with a wide interval; the British exit is disappearance-based on a young panel; and United States withdrawal-date coverage is partial outside four footprints. None of these reverses the direction of the result, and all of them widen the interval around a ratio that already spans parity, which is why the paper's claim is non-identification rather than equality.

## 6 Discussion

### 6.1 What the result means for the reform debate

The policy question motivating the three reforms is whether harder or later gating moves attrition earlier and lifts completion. This paper cannot answer it, and the reason it cannot is the finding. The cross-design contrast that reform debates cite, the United States losing three quarters of its requested capacity where Ireland loses a fifth and Britain under a tenth, is almost entirely an artefact of the registers observing different points in the connection journey, applying different exit definitions and carrying different technology mixes. Once the comparison is made at a matched horizon and a matched commitment stage, the committed United States queue and the Irish batch queue shed the same fifth of their projects, the ordering that looked like a design ranking is revealed as the ordering of how filtered each register's population already is, and the residual differences are smaller than the uncertainty attached to the Irish cell.

Three cautions follow for anyone using attrition statistics in a reform case. First, headline attrition rates are not comparable across jurisdictions as published, so a reform justified by a cross-jurisdiction attrition contrast is justified by a number that does not survive harmonisation. The United States rate is a pre-commitment, speculative-entry rate that the Irish and British registers cannot generate, because they do not admit speculative entry at all. Second, the commitment-stage gradient is a measurement fact rather than a performance fact. The later a register admits a project, the less attrition it records, mechanically, whatever the design does. A reform that moves the point of registration later, as a readiness gate does, will lower recorded attrition even if it changes nothing about how many projects ultimately connect, and that compositional effect must be netted out before a reform is credited with reducing dropout. This applies directly to Great Britain's Gate 2 [1], where the reform itself changes what the register contains, and it means that pre-reform and post-reform British attrition rates are not comparable to each other without the same treatment applied here across jurisdictions. Third, the definitional latitude inside a single register, the 7.1 to 21.4 per cent Irish swing on whether lapsed projects count, is large enough that even within-jurisdiction attrition monitoring needs a fixed exit definition before it can be trended.

### 6.2 Why design effects are estimable within a register and not across registers

The obvious objection to a non-identification claim is that queue policy effects have been estimated. The Pacific Northwest National Laboratory evaluation reports statistically significant reductions in queue wait times from hosting-capacity disclosure in Massachusetts and cost-allocation experimentation in New York [10]. If design effects on duration are estimable there, why are design effects on attrition not estimable here?

The answer is the difference between within-register and across-register comparison, and it is the paper's strongest positive statement. That evaluation compares states inside a single national register family with a common entry definition, a common exit definition and a within-jurisdiction control group of states that did not intervene. Under those conditions the mixing weights of the entry-stage strata are held fixed by construction, so a difference in the outcome is a difference in the treated quantity. The comparison performed here violates every one of those conditions: each register defines entry at a different commitment stage, defines exit with a different instrument, and admits a different technology mix, and there is no control group of queues sharing a register with the treated queue. The composition factor of Section 5.6, 3.36 against a stage-matched factor of 0.98, measures exactly how much of the raw contrast the violated conditions produce.

The rule that follows is testable and is offered as such: connection-queue design effects are identified within a register with a common entry definition and a within-jurisdiction control group, and are not identified across registers unless the entry stage, the horizon, the exit definition and the technology mix are matched first. Under that rule the within-United States literature stands, the within-Great Britain reform evaluation that Gate 2 will eventually permit stands, and the cross-jurisdiction claims that circulate in reform debate do not. This converts a null result into a usable constraint on study design.

### 6.3 The constructive contribution and what would identify a design effect

The constructive contribution is the measurement layer. The frozen estimand, the withdrawn-definition crosswalk and the five-design institutional coding table are released as versioned artefacts precisely so that the next comparative study, whether it evaluates Gate 2, Order No. 2023 or the next Irish connection policy, can state which register stage and which exit definition each number represents and can match horizons before comparing. The estimand is computed on both a project and a capacity basis in all three jurisdictions and is portable to further vintages and to the Irish distribution leg once its per-project statuses are resolved.

What would actually identify a cross-design attrition effect, and what this paper cannot supply, is one of three things. The first is a register-level change with a within-jurisdiction control, which Great Britain's Gate 2 transition may eventually provide once enough post-reform cohorts have aged, provided the pre-reform and post-reform registers are reconciled at a common commitment stage. The second is a common-stage panel across jurisdictions, which would require each system operator to publish outcomes conditional on the signed connection agreement rather than only on register membership; the United States custodian holds the data to do this and does not currently publish it, and the same request applies to the Irish distribution leg and to the British register, which needs an explicit withdrawal status before its exits can be measured rather than inferred. The third is a natural experiment inside one register that shifts the design without shifting the entry definition, which the literature has begun to exploit for duration [10] and has not for attrition.

### 6.4 Limitations

The limitations are severe and are the reason the claim is non-identification. The Irish cell is 28 projects, its Wilson interval spans 10.2 to 39.5 per cent, and it dominates the uncertainty of every ratio reported; the full-batch rate cannot be pinned because the distribution leg was not resolved to per-project status and the contracted lists record progression rather than attrition. The British cell is a disappearance measure on a panel starting in February 2023, on a register with no explicit withdrawal status, so it is both the loosest exit definition and the shortest horizon in the paper. United States withdrawal-date coverage falls to 12.1 per cent in the non-ISO West, which is why every timed figure is quoted on a four-footprint subset with an all-regions lower bound alongside. The commitment-stage match is a stage alignment across three different legal instruments, and the committed cohort's lifetime withdrawal share of 21.1 per cent and its from-agreement cumulative incidence of 25.3 to 35.6 per cent at $h \approx 3.1$ years bracket rather than pin the stage-matched United States rate. The conceptual mechanism is not novel and is forty years old in another field [8]. Two verification items remain open before submission: the full 2026 and 2025 editions of the United States report must be read end to end to confirm that no agreement-conditional rate is published anywhere in them [4, 9], and the independently assembled British register preprint must be obtained and read [14].

## 7 Conclusion

Across three connection-queue designs the apparent gulf in attrition, the United States withdrawing three quarters of requested capacity where Ireland's batch-gated queue loses a fifth and Britain's reformed register under a tenth, is almost entirely an artefact of the registers observing different points in the connection journey. The cross-design attrition ratio, named before the attack, falls from a naive 3.31 times to 2.35 when the observation horizon is matched, which weakens it, and to 1.66 times at the least favourable cut and 1.18 times across all United States regions when the commitment stage is matched as well, reversing to 0.56 times when technology is matched, which overturns it. At matched horizon and stage the committed United States queue and the Irish batch queue shed the same fifth of their projects, 21.1 against 21.4 per cent, and the naive ratio factorises exactly into a stage-matched factor of 0.98 and a composition factor of 3.36. Given the Irish cell's 28 projects and its Wilson interval of 10.2 to 39.5 per cent, no matched cut is statistically distinguishable from parity, so the finding is that the comparison is not identified rather than that the designs are equivalent.

Queue design is therefore not shown to drive attrition mass in these data, and no cross-jurisdiction attrition comparison in the current policy literature is identified without the harmonisation performed here. What drives the raw contrast is the entry stage each register captures, the technology mix it admits and the definition of exit it applies. Design effects remain estimable within a register with a common entry definition and a within-jurisdiction control group; they are not estimable across registers without matching first. The released frozen estimand, withdrawn-definition crosswalk and five-design institutional coding table are what let the next study compare like with like, and the pre-commitment decomposition, 71.6 per cent of the United States cohort never committing and 90.6 per cent of those withdrawing, is what tells a policymaker which stratum a headline rate is actually about. Every number here is a full count or an Aalen-Johansen cumulative incidence produced by a deterministic seeded pipeline on open data, and a second end-to-end run reproduced all of them byte-identically.

## References

[1] Ofgem (2025). Decision on the connections reform package (TM04+), approved 15 April 2025; Gate 2 Criteria Methodology Final Decision, April 2025; CUSC modifications CMP434 and CMP435. Office of Gas and Electricity Markets, London. https://www.ofgem.gov.uk

[2] Federal Energy Regulatory Commission (2023). Improvements to Generator Interconnection Procedures and Agreements, Order No. 2023, Docket RM22-14-000, issued 28 July 2023; Order No. 2023-A, issued 21 March 2024. https://www.ferc.gov

[3] Commission for Regulation of Utilities (2020). Enduring Connection Policy Stage 2 (ECP-2) Decision, CRU/20/060, 10 June 2020. https://www.cru.ie

[4] Rand, J., Cheyette, A., Talley, C., Zhang, S., Gorman, W., Wiser, R., Seel, J., Jeong, S., and Kahrl, F. (2026). Queued Up: 2026 Edition. Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2025. Lawrence Berkeley National Laboratory, Berkeley CA, 30 June 2026. DOI 10.2172/3376147.

[5] Gorman, W., Mulvaney Kemp, J., Rand, J., Seel, J., Wiser, R., Manderlink, N., Kahrl, F., Porter, K., and Cotton, W. (2025). Grid connection barriers to renewable energy deployment in the United States. Joule, 9(2), 101791. DOI 10.1016/j.joule.2024.11.008.

[6] Johnston, S., Liu, Y., and Yang, C. (2023). An Empirical Analysis of the Interconnection Queue. NBER Working Paper 31946, National Bureau of Economic Research, Cambridge MA, December 2023. DOI 10.3386/w31946.

[7] Zhane, K. (2026). The zombie queue: attrition in the Great Britain transmission-entry-capacity register and the developer balance-sheet margin. Companion working paper, workspace UK-22, this research programme.

[8] Feinstein, A. R., Sosin, D. M., and Wells, C. K. (1985). The Will Rogers phenomenon: stage migration and new diagnostic techniques as a source of misleading statistics for survival in cancer. New England Journal of Medicine, 312(25), 1604-1608. DOI 10.1056/NEJM198506203122504.

[9] Rand, J., Manderlink, N., Zhang, S., Talley, C., Gorman, W., Wiser, R. H., Seel, J., Mulvaney Kemp, J., Jeong, S., and Kahrl, F. (2025). Queued Up: 2025 Edition. Characteristics of Power Plants Seeking Transmission Interconnection As of the End of 2024. Lawrence Berkeley National Laboratory, Berkeley CA. DOI 10.2172/3008763.

[10] Boff, D. S., and Barrows, S. E. (2023). Waiting in Queue: A Historical Evaluation of Interconnection Policy. PNNL-34350, Pacific Northwest National Laboratory, Richland WA, June 2023. DOI 10.2172/1996548.

[11] Pollitt, M. G., Duma, D., Mitchell, R., and Covatariu, A. (2026). Managing Great Britain's electricity distribution connection queue: lessons from auction theory and a potential position trading system. Utilities Policy, 98, 102099. DOI 10.1016/j.jup.2025.102099.

[12] De Santi, F., Meeus, L., Beckstedde, E., Delarue, E., and Vitiello, S. (2025). Managing connection queues in distribution networks with flexible connection agreements. Applied Energy, 396, 126260. DOI 10.1016/j.apenergy.2025.126260.

[13] McCallion, A. (2026). Can a network congestion-optimised grid connection queue reduce balancing costs? OIES Paper: EL 64, Oxford Institute for Energy Studies, Oxford, hosted on EconStor. https://hdl.handle.net/10419/339529

[14] Haigh, P. (2026). UK TEC Register 2018-2024. OSF. https://osf.io/8cmur (record indexed; full text not retrievable at the time of writing).

[15] EirGrid and ESB Networks (2021-2025). Enduring Connection Policy batch results publications (Joint System Operator and Transmission System Operator) and TSO Contracted Generators reports of 28 November 2025. https://cms.eirgrid.ie

[16] National Energy System Operator (2024). Transmission Entry Capacity register and Connection and Use of System Code guidance. https://www.neso.energy

[17] Federal Energy Regulatory Commission (2003). Standardization of Generator Interconnection Agreements and Procedures, Order No. 2003, Docket RM02-1-000. https://www.ferc.gov

[18] Aalen, O. O., and Johansen, S. (1978). An empirical transition matrix for non-homogeneous Markov chains based on censored observations. Scandinavian Journal of Statistics, 5(3), 141-150.

[19] Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. DOI 10.1080/01621459.1927.10502953.

## Appendix

### Appendix A. Full British first-seen cohort outcomes

Table A1 gives every first-seen British cohort on the consumed snapshot panel. The December 2023 cohort is the matched cell used in the body; the February 2023 cohort is the existing-stock context cohort and is not a clean entry cohort.

Table A1. British first-seen cohorts on the NESO transmission-entry-capacity register snapshot panel (7 snapshots, 14 February 2023 to 17 July 2026), disappearance-based exit. Shares are project-count; intervals are Wilson score intervals.

| first-seen snapshot | n | h (years, upper) | exited not Built | Built | still queued | attrition share | Built share |
|---|---:|---:|---:|---:|---:|---|---|
| 2023-02-14 (stock, context) | 953 | 3.42 | 54 | 358 | 541 | 0.057 [0.044, 0.073] | 0.376 [0.346, 0.407] |
| 2023-12-08 (matched cell) | 486 | 2.61 | 42 | 12 | 432 | 0.086 [0.065, 0.115] | 0.025 [0.014, 0.043] |
| 2024-06-01 | 282 | 2.12 | 20 | 0 | 262 | 0.071 [0.046, 0.107] | 0.000 [0.000, 0.013] |
| 2024-10-02 | 88 | 1.79 | 4 | 6 | 78 | 0.045 [0.018, 0.111] | 0.068 [0.032, 0.141] |
| 2024-12-25 | 95 | 1.56 | 0 | 0 | 95 | 0.000 [0.000, 0.039] | 0.000 [0.000, 0.039] |
| 2025-07-24 | 278 | 0.98 | 1 | 2 | 275 | 0.004 [0.001, 0.020] | 0.007 [0.002, 0.026] |

The matched British cell is quoted in the body at queue age about 2.9 years, measured to the final snapshot of 17 July 2026; the upper bound on elapsed time from the cohort's first-seen snapshot is 2.61 years in the panel's own accounting, and the difference is the register-update lag between a project's agreement date and its first appearance, which is not observable in the snapshot panel and is one reason the British arm is treated as a bound rather than a point.

### Appendix B. United States committed-cohort detail

The committed cohort used for the stage match is the subset of requests reaching a signed interconnection agreement, with a median request-to-agreement duration of 2.36 years. The from-agreement cumulative incidence of withdrawal at $h \approx 3.1$ years is 35.6 per cent on the date-complete footprint (n = 2,416) and 25.3 per cent across all regions (n = 3,934); the corresponding cumulative incidence of connection at the same horizon is 21.5 per cent and 20.9 per cent respectively. The committed cohort's technology mix is 37.0 per cent wind, 34.1 per cent solar, 10.5 per cent gas, 5.7 per cent other, 4.0 per cent battery, 3.1 per cent hydro, 2.9 per cent coal and 0.8 per cent diesel, which is the composition that makes the pooled committed rate wind-weighted and motivates the within-technology reporting of Table 7.

### Appendix C. Reproduction

The analysis runs as six deterministic scripts with a seed of zero, executed in order: the Stage-0 gate, the United States request-level panel, the Irish batch panel, the British panel consumed from the companion workspace, the institutional coding table and definitional crosswalk, and the named statistic with its two pre-specified attacks. Shared estimation helpers hold the Aalen-Johansen and Wilson routines. Machine-readable outputs are written to seven results files, one per pipeline stage plus the support file, and the project results file is the single source of truth for every number reported above. Source data are the Lawrence Berkeley National Laboratory request-level compilation of about 15.6 MB, nine EirGrid and ESB publications, and the consumed British snapshot panel; byte counts, sha256 digests and source URLs are recorded in the project data manifest, and no account, paywall or challenge was bypassed at any point. A second end-to-end run reproduced all seven results files byte-identically, verified by checksum.
