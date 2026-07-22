# Who Holds the Queue? Corporate-Registry Filing Status Behind 691 GW of Contracted Transmission Connection Capacity in Great Britain
Target journal: Energy Policy (ladder: Energy Economics, Utilities Policy)
Manuscript type: Full-length research article
Status: G3 draft. Every reported figure is produced by a deterministic seeded pipeline on open data and is frozen in the project results file. The attack thresholds reported in Section 5 were fixed before the attacked values were computed.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Great Britain's transmission connection queue held 691.37 GW of contracted capacity across 2,070 projects on 17 July 2026, against 300.50 GW in February 2023. We ask who holds it. Matching every developer name on the NESO Transmission Entry Capacity Register to the Companies House company register resolves 96.4 per cent of names and 97.0 per cent of capacity, against the 43.3 per cent hand-matched coverage reported by the largest US interconnection study. After a pre-specified carve-out that detects affiliation to a capitalised corporate group, so that ordinary project vehicles owned by capitalised parents are not counted, 7.44 per cent of register capacity, 51.43 GW, is held by standalone entities whose latest filing is dormant, absent, micro-entity or small-exempt; the developer-cluster bootstrap interval is 5.15 to 10.13 per cent. The naive measure that ignores group affiliation is 15.52 per cent, more than double, with bounds of 15.52 to 18.53 per cent from the 3.0 per cent of capacity that does not match. Under the least favourable carve-out the restated figure is 4.17 per cent, below the overturn threshold of 5.17 per cent fixed ex ante; adding a three-year incorporation requirement gives 5.70 per cent. The carve-out is behaviourally validated: carved-out entities exit at 1.46 per cent per interval, not distinguishable from the 1.10 per cent of substantive filers, while the residual exits at 3.55 per cent (Fisher p = 7.3e-05). Queue exit is slow, 2.33 per cent of positions a year. Filing status is a signal of developer capitalisation, not a prediction of attrition, and this cross-section cannot separate it from entrant cohort.

Keywords: transmission connection queue; interconnection; Companies House; special-purpose vehicles; record linkage; connections reform.

## 1 Introduction

Great Britain's transmission connection queue became a policy object between 2023 and 2025. On the seven dated snapshots of the NESO Transmission Entry Capacity Register used here the queue grew from 300.50 GW across 953 projects on 14 February 2023 to 691.37 GW across 2,070 projects on 17 July 2026, peaking within this series at 703.20 GW on 24 July 2025. That growth prompted the Connections Reform programme, whose Gate 2 outcome was announced on 8 December 2025 and which partitioned a pre-reform queue of over 700 GW into roughly 283 GW receiving Gate 2 offers and roughly 217 GW of otherwise ready projects held at Gate 1 [1]. The regulatory instruments that made the partition possible, the Gate 2 Criteria Methodology final decision and the CMP434 and CMP435 modifications, were approved on 15 April 2025 [2]. The reform's premise is that the queue contains entries that will not be built, and that the system operator can identify them ex ante from project readiness.

What the reform's premise does not contain is any statement about the counterparty. Every screen the operator applies, land rights, planning progress, strategic alignment with the network plan, is a test of the project. None is a test of the entity that holds the contract. That is a striking omission in a jurisdiction that publishes, free and in bulk, the accounts-filing regime of every registered company.

The empirical literature on interconnection queues is almost entirely American, and it is good. Gorman and co-authors, working with more than 38,000 project-level observations from two datasets, report that 20 per cent of projects and 14 per cent of capacity entering US queues between 2000 and 2018 reached commercial operation, that 72 per cent of plants and 78 per cent of capacity withdrew, and that connection times rose about 70 per cent in a decade [3]. The Lawrence Berkeley National Laboratory Queued Up series, a separate output with a different author lineage, supplies the annual descriptive counts that made queue attrition a policy fact [4]. Johnston, Liu and Yang hand-collected 7,492 PJM engineering study documents covering 4,174 interconnection requests and show that interconnection cost shocks drive withdrawal [5]. That last paper also contains the sentence this one is built on: the queue lists the limited liability company holding the project, not the developer that controls it, and the authors resolved special-purpose vehicles to their parents by hand from news articles, regulatory filings and developer websites, matching 43.3 per cent of projects.

Great Britain does not have that problem. The Companies House free company data product names every registered company, its incorporation date, its registered office and the statutory regime under which it last filed accounts. A queue register that names a developer entity can therefore be joined to the register of companies mechanically, at scale, and reproducibly. We do that here, and it resolves 96.4 per cent of the 1,386 distinct developer names on the current register and 97.0 per cent of contracted capacity.

Two definitional cautions belong at the front. First, this paper measures filing regime, not financial quantity. The Companies House accounts category records whether a company last filed as dormant, as a micro-entity, under a small-company exemption, or in full. It does not record assets, turnover or equity. A dormant filing is nonetheless an affirmative statutory declaration and not an absence of data: section 1169 of the Companies Act 2006 defines a dormant company as one with no significant accounting transaction in the period, by reference to the accounting records required by section 386 [6]. A micro-entity filing is a threshold statement. Those thresholds changed during the observation window: they were turnover of GBP 632,000, a balance-sheet total of GBP 316,000 and ten employees, and the Companies (Accounts and Reports) (Amendment and Transitional Provision) Regulations 2024 raised the first two to GBP 1,000,000 and GBP 500,000 for accounting periods beginning on or after 6 April 2025 [7]. The July 2026 register therefore carries micro-entity labels awarded under two regimes, which mechanically broadens the category for later filers. We report this rather than resolve it, because the free bulk product supplies the category label and our pipeline reads nothing else.

Second, the word zombie. In economics a zombie firm is mature, indebted and subsidised, with an interest coverage ratio below one for several consecutive years or access to below-market credit [8], [9], [10]. The entity this paper counts is close to the opposite: young, unindebted so far as any filing shows, unsubsidised, and holding an option on network capacity. We use the word only because the GB sector press does, we disown the economics construct explicitly, and every formal statement below uses the neutral term thin filing.

The paper's contribution is a measurement and an attack on it. The measured quantity, named before it was computed, is the share of contracted queue capacity held by developer entities whose latest Companies House filing is dormant, absent, micro-entity or small-exempt. Measured directly it is 15.52 per cent, 107.28 GW. That number is true of the register as stated but it is not the number to quote, because a dormant or micro-entity filing is the ordinary legal form of a project vehicle owned by a well capitalised parent. A pre-specified carve-out that detects group affiliation from the registry itself restates it at 7.44 per cent, 51.43 GW. The restatement is not a definitional convenience: the entities the detector removes exit the queue at a rate indistinguishable from capitalised developers, and the residual exits at more than three times that rate.

Three claims are not made. We do not claim that the projects behind thin filings will fail to connect; filing status is a signal about the counterparty and the paper contains no forecast of any individual outcome. We do not claim any causal effect of the Gate 2 reform, because the Gate column exists in exactly one snapshot. And we do not claim to separate developer capitalisation from entrant cohort: the thin capacity and the post-2023 growth in the queue are largely the same capacity, and the paper is explicit about where that binds.

## 2 Related work and position

### 2.1 Interconnection queue empirics

The measurement benchmark is Gorman et al. [3]. Their queue is one that sheds: nearly four fifths of entering capacity withdrew over the 2000-2018 cohort, and projects triggering large network upgrades withdrew disproportionately. The LBNL Queued Up series [4] supplies the annual capacity, technology-mix and completion figures against which any national queue statistic is judged. Johnston, Liu and Yang [5] add identification, using cost shocks recovered from engineering studies and a dynamic structural model of the queue to evaluate reforms of the FERC Order 2023 family. None of the three uses firm-level financial, corporate-registry or accounts data; in none is developer identity a covariate.

Great Britain has two peer-reviewed points of contact with its own queue. Ostler, Li and Dale examine queue composition by network boundary and technology, noting the growth of storage close to load centres, and propose congestion-management-based queue management [11]. Pollitt and co-authors apply auction theory and mechanism design to the GB distribution connection queue as at July 2024, assessing beauty contests, knapsack allocation and secondary trading of queue positions, with explicit treatment of asymmetric information and strategic behaviour by applicants [12]. Neither measures who is in the queue. The Pollitt paper is the closest institutional neighbour and its argument presumes exactly the empirical object supplied here: if applicants hold private information about their own capability, then an observable, cheap, register-based signal of that capability is a design input rather than a curiosity.

### 2.2 Allocation, prequalification and non-delivery

The substantive question, who wins an administrative allocation and then fails to deliver, has a European literature built on auction records rather than accounts. Grashof and co-authors measure realisation and delay in the first two years of German onshore wind auctions and attribute non-delivery partly to a bidder class, the citizen-energy privilege, that could bid without permits and had four and a half years to build [13]. Kreiss, Ehrhart and Haufe supply the design theory: prequalification requirements and non-delivery penalties raise realisation rates, at the cost of higher award prices and of screening out entrants with weaker balance sheets [14]. That trade-off is the frame for anything this paper says about policy, and it cuts both ways, which Section 6 takes seriously.

### 2.3 The GB planning-database literature

The Renewable Energy Planning Database has an established GB literature. Roddis and co-authors model planning outcomes for onshore wind and solar with a community-acceptance and energy-justice frame [15]; Harper and co-authors model the likelihood of planning acceptance for onshore wind [16]; Hussain and co-authors model solar farm approval at local-authority level [17]. All three model a binary planning outcome with logistic regression on database-derived records plus spatial and socio-political covariates. What none of them does is treat the database as a survival panel. The claim this paper makes about that literature is therefore narrow and must stay narrow: we find no survival or competing-risks treatment of planning attrition on this source, not that the source is unstudied.

### 2.4 Corporate registry data as an energy-research source

Aldersey-Williams, Broadbent and Strachan established the legitimacy of using Companies House filed accounts of UK wind-farm and CCGT vehicles as the primary evidence base on energy assets, arguing that filed accounts beat developer-reported figures [18]. That paper also sets the bar this one does not clear: it reads balance-sheet quantities out of the accounts, and we read only the regime label. Section 6 treats this as the first-order extension rather than as a defended choice.

Two programme papers bound the present one. The registered-office concentration artefact paper [19] documents why an address-based affiliation signal is unusable without a concentration filter, and supplies the filter used in Section 4.4. The renewables special-purpose-vehicle credit paper [20] shares the Companies House infrastructure but concerns contract-for-difference revenue risk in the operating fleet, not queue positions, and no statistic is shared between them.

### 2.5 The official and grey comparators

This is where the gap is narrowing, and the paper must meet it head-on rather than around. Centrica has published an estimate of roughly 62 GW of queued capacity still at scoping phase without land rights or planning consent [21]; the Energy Networks Association has reported roughly 10 GW of projects removed under distribution queue-management milestones [22]; and since 8 December 2025 NESO's own Gate 2 process has been an official, capacity-weighted partition of the same register into ready and not ready [1]. A referee who follows the sector will ask what a capacity-share statistic adds to a number the operator has already produced.

The answer is that every incumbent screen tests the project and this one tests the counterparty, and that the two are related but far from the same instrument. Section 5.7 shows Gate 1 capacity at a 21.7 per cent thin share against 11.4 per cent for the capacity with no gate label, which is this paper's own evidence that the screens are correlated and distinct. None of the incumbent figures is peer-reviewed, none is reproducible from a published pipeline, and none of them can be recomputed on a past snapshot. All three properties matter if the statistic is to be used in the design sense that reference [12] envisages.

### 2.6 The delta

To our knowledge no study in any jurisdiction links a transmission connection queue to the corporate-registry filing status of the entities holding the queue positions. The obstacle is documented precisely in the incumbent literature: reference [5] states that the queue names the vehicle rather than the controller and resolves only 43.3 per cent of projects to a developer by hand. Resolving 96.4 per cent of developer names and 97.0 per cent of capacity mechanically, from an open register, with a seeded pipeline, is the methodological delta. The substantive delta has three parts: a GB queue-exit hazard of 2.33 per cent a year measured against the US withdrawal rates of reference [3]; a capacity-share measure of counterparty substance that survives, at roughly half its raw value, a deliberately over-inclusive group carve-out; and a transferable, sensitivity-audited group-affiliation detector whose behaviour under the concentration filter is reported in full because that filter, not the data, drives the answer.

## 3 Data

### 3.1 The Transmission Entry Capacity Register

The NESO Transmission Entry Capacity Register lists contracted transmission connection agreements: project name, customer name, connection site, host transmission owner, plant type, connection stage, agreement type, and a schedule of capacity increments with dates [23]. Seven dated snapshots are used, all open downloads, all sha256-hashed at ingest and reconciled against an on-disk manifest.

| snapshot | rows | projects | capacity | gate column |
|---|---:|---:|---:|---|
| 2023-02-14 | 1,063 | 953 | 300.50 GW | no |
| 2023-12-08 | 1,560 | 1,421 | 482.79 GW | no |
| 2024-06-01 | 1,838 | 1,689 | 587.56 GW | no |
| 2024-10-02 | 1,896 | 1,755 | 601.13 GW | no |
| 2024-12-25 | 1,970 | 1,832 | 626.13 GW | no |
| 2025-07-24 | 2,280 | 2,081 | 703.20 GW | no |
| 2026-07-17 | 2,216 | 2,070 | 691.37 GW | yes |

The panel holds 11,801 project-snapshot rows and 2,198 distinct projects ever observed. Project identity is the Salesforce record id, which is 15 characters in the 2023 snapshots and 18 characters from 2024 onwards; truncating to the first fifteen reconciles the change and is the key used throughout. A project number column in the PRO-00xxxx format is available from December 2023 as an alternate key.

Capacity is the maximum of the register's cumulative-total column across a project's rows, which is the full entry capacity once every staged increment has taken effect. Two projects in the current register carry a blank cumulative-total cell; a documented fallback takes the larger of connected capacity and the sum of the increment column, adding 0.13 GW to the register total. Section 5.2 reports the alternative capacity definition as a robustness cut.

The Gate column was added to the register on 21 November 2025. The portal note attached to it states that the column will remain empty until agreements are countersigned. This matters for interpretation and is carried through Section 5.7: projects with no gate label are un-countersigned, not un-gated.

### 3.2 The Renewable Energy Planning Database

Three vintages of the DESNZ Renewable Energy Planning Database are on disk [24]: September 2021 (6,688 rows, 142.79 GW), Q3 2025 (13,524 rows, 362.46 GW) and Q1 2026 (14,316 rows, 375.03 GW), stacking to 34,528 rows. Each vintage carries a short development-status field and eleven date columns, including the six status-transition dates used here. Two schema reconciliations are documented and trivial: the granted-permission header carries a double space in the 2025 and 2026 vintages and a single space in 2021, and the 2021 identifier column is named differently.

The planning panel is used only for the survival results of Section 5.6. It is not merged with the queue. An exact-name bridge from the queue register to the planning database matches 23.8 per cent on developer name and 7.8 per cent on project name, which is far too weak to support a joined spine, so the two are treated as independent panels and no statistic in this paper crosses them. The planning database is also not joined to Companies House: its operator names match the company register for only 24.8 per cent of projects and 28.0 per cent of capacity, an order of magnitude worse than the queue register's customer names, so the filing-status measure is applied to the queue alone.

### 3.3 Companies House and the Gazette

The company register snapshot holds 5,734,779 companies with a usable normalised name [25], covering company name, number, status, category, incorporation and dissolution dates, registered office, accounts category and primary standard industrial classification. Registered-office keys number 2,652,932; the median key holds one company and the largest holds 87,557. Normalised names resolving to more than one company number 6,163, which is 0.108 per cent, so name ambiguity is not a material source of error.

The Gazette event feed on disk [26] is a partial sample of 55,716 events covering 33,347 companies. It is reported in Section 5.8 and used for nothing else, because a partial feed cannot support an insolvency-dating analysis.

All three sources are direct open downloads under the Open Government Licence v3.0 or the equivalent portal terms. No account, paywall or CAPTCHA was involved at any point.

### 3.4 Linkage and match quality

The developer is the register's customer name. Normalisation upper-cases, expands ampersands, strips punctuation, collapses whitespace and canonicalises legal-form suffixes, and the join is exact on the normalised string, with ties resolved in favour of an Active company and then the earliest incorporation. This is deliberately conservative and yields a lower bound on coverage.

| linkage quantity | value |
|---|---:|
| distinct developer names, current register | 1,386 |
| matched to Companies House | 1,336 (96.4 per cent) |
| projects matched | 2,001 of 2,070 (96.7 per cent) |
| capacity matched | 670.53 of 691.37 GW (97.0 per cent) |
| seeded 100-name audit sample | 96.0 per cent |
| matched developers with an energy, holding or construction primary SIC | 80.5 per cent |
| matched developers at an address holding more than 50 companies | 46.3 per cent |

The most common primary classification among matched developers is production of electricity (1,209 of 1,336), followed by construction of utility projects (94), other service activities (88) and activities of other holding companies (83). The classification check is a false-positive diagnostic, not a filter; nothing is dropped on it.

The unmatched residual is 69 projects and 20.84 GW. It is heterogeneous, and this is stated rather than smoothed: it contains large operators whose registered name does not normalise onto the register alongside numbered vehicles. Section 5.1 reports the residual as bounds rather than assuming it away.

### 3.5 Scope limits recorded at the identification gate

Four limits were recorded before the results were built and none has been relaxed. The queue series begins on 14 February 2023, so the pre-2023 queue is unobserved. The planning database is available in three vintages only, so planning durations come from the transition dates embedded in the latest extract rather than from a stacked vintage history. The Gazette feed is a sample, so developer death is observed only through company status. And the company-register snapshot is current only, so any substance label applied to a 2023 or 2024 register snapshot carries a look-ahead in the classifier.

## 4 Method

### 4.1 The statistic, named before it was attacked

Let $\mathcal{P}_s$ be the set of projects in snapshot $s$ and let $\mathcal{R}_p$ be the rows belonging to project $p$. Project capacity is

$$ c_p \;=\; \max_{r \in \mathcal{R}_p} q_r , $$

where $q_r$ is the cumulative-total entry capacity recorded on row $r$.

Let $\nu(\cdot)$ be the name normalisation of Section 3.4 and let $\ell(\nu(p))$ be the company matched to project $p$'s customer name, or $\varnothing$ when no company matches. Write $a(f)$ for the accounts category of company $f$. The substance taxonomy partitions that field into

$$ \mathcal{A} = \{\text{NO ACCOUNTS FILED},\ \text{DORMANT}\}, \qquad \mathcal{B} = \{\text{MICRO ENTITY},\ \text{TOTAL EXEMPTION SMALL}\}, $$

with tier C the remainder (full, small, medium, group, subsidiary-guarantee and total-exemption-full filings) and

$$ \mathcal{T} = \mathcal{A} \cup \mathcal{B} . $$

Define the thin indicator $z_p = \mathbb{1}\{\ell(\nu(p)) \neq \varnothing\}\cdot\mathbb{1}\{a(\ell(\nu(p))) \in \mathcal{T}\}$ and the unmatched indicator $u_p = \mathbb{1}\{\ell(\nu(p)) = \varnothing\}$. The named statistic is the capacity-weighted share

$$ \hat\theta \;=\; \frac{\sum_{p \in \mathcal{P}_{s^\star}} c_p\, z_p}{\sum_{p \in \mathcal{P}_{s^\star}} c_p}, \qquad s^\star = \text{17 July 2026}. $$

Tier A is an affirmative declaration of no significant accounting transaction or of nothing filed at all; tier B is a declaration that the entity sits below the small or micro thresholds of Section 1. Neither is a balance-sheet quantity, and the estimator is named accordingly in Section 6.4.

### 4.2 The unmatched residual as bounds

Because the register is a census, the unmatched residual is not sampling error but missing classification, and it is reported as a partial-identification interval rather than dropped:

$$ \hat\theta^- = \hat\theta, \qquad \hat\theta^+ = \frac{\sum_p c_p\,(z_p + u_p)}{\sum_p c_p}, $$

the two endpoints corresponding to none and all of the unmatched capacity being thin. A companion share computed on matched capacity only, $\sum_p c_p z_p / \sum_p c_p (1-u_p)$, is reported alongside.

### 4.3 Uncertainty

The register is a complete enumeration at a date, so there is no sampling error in the usual sense. The material uncertainty is concentration: one entity can hold many queue positions, and a share computed over projects would treat those positions as independent. We therefore resample developer clusters. Let $j$ index distinct matched developer names, with unmatched projects each forming their own cluster, and set $N_j = \sum_{p \in j} c_p z_p$ and $D_j = \sum_{p \in j} c_p$. Drawing $n$ clusters with replacement from the $n$ observed clusters gives

$$ \hat\theta^{(b)} \;=\; \frac{\sum_{j \in \mathcal{J}^{(b)}} N_j}{\sum_{j \in \mathcal{J}^{(b)}} D_j}, \qquad b = 1,\dots,2000, $$

and the reported interval is the 2.5th and 97.5th percentiles of that distribution [27], [28]. Binomial quantities, including project-count shares and queue-exit rates, carry Wilson score intervals

$$ \frac{\hat p + \frac{z^2}{2n} \;\pm\; z\sqrt{\dfrac{\hat p (1-\hat p)}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}} $$

with $z = 1.96$ [29].

### 4.4 The group-affiliation detector

The pre-specified confound is that a dormant or micro-entity filing is the ordinary legal form of a project special-purpose vehicle owned by a capitalised parent. The detector is registry-only, uses no proprietary ownership data, and is deliberately over-inclusive, because for an adversarial attack an over-flagging detector errs in the safe direction.

Two evidence flags are defined on the whole company register. Write $\mathrm{big}(f) = 1$ when $f$ files under a category evidencing a capitalised filer (full, group, medium or audited abridged) or is a public limited company, and $\mathrm{grp}(f) = 1$ when $f$ files as a group or as an audit-exempt subsidiary. For a registered-office key $\alpha$ let $N_\alpha$ be the number of companies at that key, $B_\alpha = \sum_{f: \alpha(f)=\alpha}\mathrm{big}(f)$ and $G_\alpha = \sum_{f: \alpha(f)=\alpha}\mathrm{grp}(f)$.

The address signal, filtered at concentration threshold $K$, is

$$ g^{\mathrm{addr}}_K(f) \;=\; \mathbb{1}\{N_{\alpha(f)} \le K\}\cdot \mathbb{1}\big\{\, B_{\alpha(f)} - \mathrm{big}(f) \ge 1 \ \ \text{or}\ \ G_{\alpha(f)} \ge 1 \,\big\}. $$

The filter is the discipline inherited from reference [19]: a shared registered office is evidence of affiliation only when the address is not a mass-registration hub, and the base case uses $K = 50$.

The name signal uses two stems, $\sigma_1(f)$ the first normalised token of at least three characters and $\sigma_2(f)$ the first two tokens of at least eight characters together, with register-wide frequency $N_\sigma$ and capitalised-filer count $B_\sigma$:

$$ g^{\mathrm{stem}}(f) \;=\; \mathbb{1}\Big\{\ \exists\, i \in \{1,2\}: \ 2 \le N_{\sigma_i(f)} \le 500 \ \ \text{and}\ \ B_{\sigma_i(f)} - \mathrm{big}(f) \ge 1 \Big\}. $$

A stem held by a single company cannot evidence a family; a stem held by more than 500 is a generic English word rather than a corporate family. The window is wide on purpose.

Three detector strengths follow:

$$ g^{\text{strict}} = g^{\mathrm{addr}}_{50}, \qquad g^{\text{primary}} = g^{\mathrm{addr}}_{50} \vee g^{\mathrm{stem}}, \qquad g^{\text{maximal}} = g^{\mathrm{addr}}_{\infty} \vee g^{\mathrm{stem}}, $$

and the restated statistic under detector $g$ is

$$ \hat\theta^{\mathrm{res}}(g) \;=\; \frac{\sum_{p} c_p\, z_p\,\big(1 - g(\ell(\nu(p)))\big)}{\sum_{p} c_p} . $$

### 4.5 The pre-specified verdict rule

The thresholds were fixed on the programme's standard rule before any attacked value was computed. For an attacked value $\theta$ and the raw headline $\hat\theta$,

$$ V(\theta) \;=\; \begin{cases} \text{SURVIVES}, & \theta \ \ge\ \tfrac{2}{3}\,\hat\theta,\\[2pt] \text{WEAKENED}, & \tfrac{1}{3}\,\hat\theta \ \le\ \theta \ <\ \tfrac{2}{3}\,\hat\theta,\\[2pt] \text{OVERTURNED}, & \theta \ <\ \tfrac{1}{3}\,\hat\theta. \end{cases} $$

With $\hat\theta = 15.518$ per cent the two boundaries are 10.345 per cent and 5.173 per cent. Both are quoted with every verdict below.

### 4.6 The age confound and direct standardisation

The second pre-specified confound is the filing lifecycle: first accounts fall due 21 months after incorporation, so a recently incorporated company mechanically has thin or absent accounts. Three tests address it. Two restrict the population to developers incorporated at least three, and at least five, years before the snapshot date. The third holds age composition fixed by direct standardisation. Partitioning developer age at observation into bands $b \in \{<2,\ 2\text{-}3,\ 3\text{-}5,\ 5\text{-}10,\ 10+\}$,

$$ \hat\theta^{\mathrm{std}} \;=\; \sum_b w_b^{2023}\, \pi_b^{2026}, \qquad w_b^{2023} = \frac{\sum_{p \in \mathcal{M}_{2023},\, b(p)=b} c_p}{\sum_{p \in \mathcal{M}_{2023}} c_p}, \qquad \pi_b^{2026} = \frac{\sum_{p \in \mathcal{M}_{2026},\, b(p)=b} c_p z_p}{\sum_{p \in \mathcal{M}_{2026},\, b(p)=b} c_p}, $$

where $\mathcal{M}_s$ is the matched capacity in snapshot $s$ and age in the reference weights is age at the February 2023 observation date, because the confound is about how old a company was when observed. Unmatched capacity is excluded from both the weights and the rates and the weights are renormalised; leaving it in as a zero-thin band would deflate the standardised share purely because the 2023 snapshot has a poorer match rate.

### 4.7 Queue exit

Exit is measured by snapshot diffing on the reconciled project key: a project present in snapshot $k$ and absent from snapshot $k+1$ is an exit in interval $k$. For interval $k$ of length $\Delta_k$ years, with $n_k$ projects at risk and $e_k$ exits,

$$ h_k = \frac{e_k}{n_k}, \qquad \tilde h_k = 1 - (1 - h_k)^{1/\Delta_k}, \qquad \hat S(t_K) = \prod_{k \le K}\left(1 - h_k\right), $$

and the pooled annual hazard is $\hat\lambda = \sum_k e_k \big/ \sum_k n_k \Delta_k$, with a Wilson interval on the underlying event count. Because interval spacing ranges from 0.23 to 0.98 years, the per-interval annualisations vary partly with spacing and the pooled figure is the one to quote.

A queue exit here is a project disappearing from the register. That pools withdrawal, termination and any administrative re-identification of a project under a new record id. Re-identification could not be checked for the 2023 snapshots, which lack a project-number column.

### 4.8 Rare events and the minimum detectable effect

Several cells in this paper are thin, and the programme rule is that a null is reported with the effect it could have detected. For a comparison of a group with $n_1$ project-intervals against a baseline group with $n_0$ intervals and baseline rate $p_0$, the minimum detectable rate ratio at $\alpha = 0.05$ and 80 per cent power is the smallest $\rho$ satisfying

$$ \frac{\big|p_0\rho - p_0\big| - z_{1-\alpha/2}\sqrt{\bar p (1 - \bar p)\left(\tfrac{1}{n_1} + \tfrac{1}{n_0}\right)}}{\sqrt{\dfrac{p_0\rho(1 - p_0\rho)}{n_1} + \dfrac{p_0(1-p_0)}{n_0}}} \;\ge\; z_{\mathrm{power}}, \qquad \bar p = \frac{p_0\rho\,n_1 + p_0\,n_0}{n_1 + n_0}, $$

solved by bisection. Two-by-two comparisons additionally carry a Fisher exact test.

### 4.9 Planning survival

For the planning panel, spells begin at the dated planning application and end in one of two competing events, attrition (refusal, withdrawal, abandonment, expiry, appeal refusal or withdrawal, decommissioning) or operational status, with administrative censoring at 31 March 2026. Cumulative incidence uses the Aalen-Johansen estimator [30]:

$$ \hat S(t) = \prod_{t_i \le t}\left(1 - \frac{d_i}{Y_i}\right), \qquad \hat F_j(t) = \sum_{t_i \le t} \hat S(t_i^-)\,\frac{d_{ji}}{Y_i}, \quad j \in \{\text{attrition},\ \text{operational}\}, $$

with $Y_i$ the risk set and $d_{ji}$ the cause-specific event count at $t_i$.

## 5 Results

### 5.1 The raw measure, and why it is not the headline

On the register of 17 July 2026, 107.28 GW of 691.37 GW is held by developer entities whose latest Companies House filing is dormant, absent, micro-entity or small-exempt.

| quantity | value |
|---|---:|
| register total | 691.37 GW, 2,070 projects |
| matched to Companies House | 670.53 GW (97.0 per cent), 2,001 projects |
| unmatched residual | 20.84 GW (3.0 per cent), 69 projects |
| tier A, dormant or no accounts filed | 60.37 GW |
| tier B, micro-entity or small-exempt | 46.92 GW |
| thin, tier A plus tier B | 107.28 GW |
| raw share of the full register | 15.52 per cent |
| share of matched capacity only | 16.00 per cent |
| bounds from the unmatched residual | 15.52 to 18.53 per cent |
| developer-cluster bootstrap, 2,000 replications | mean 15.54, 95 per cent interval 12.46 to 18.99 |
| project-count share | 306 of 2,070 = 14.78 per cent, Wilson 13.32 to 16.38 |
| tier A alone | 8.73 per cent |

Thin capacity is held by 260 distinct entities and the largest ten hold 28.34 GW, 26.4 per cent of the thin total, which is the concentration the cluster bootstrap is designed to price. The ten largest are SSE DE SOLAR HOLDCO LIMITED (5.40 GW), Apatura Battery Ltd (4.37), KARI ENERGY LIMITED (4.00), ER PROJECT DEVELOPMENT CO LIMITED (3.77), CERULEAN WINDS LIMITED (2.00), Greta IV Limited (2.00), Old Rides Energy Storage Limited (2.00), GLEN EARRACH ENERGY LIMITED (1.80), SOUTH ENG FLEXIBLE GENERATION LIMITED (1.50) and THEDDLETHORPE FLEXIBLE GENERATION LIMITED (1.50). The first of those names is also the clearest illustration of why this measure cannot stand as reported: nine dormant positions inside a large listed utility group.

That is the reason Section 5.3 restates the number, and the reason the raw figure is never quoted in this paper without the carve-out in the same sentence.

### 5.2 The raw measure is not an artefact of capacity definition or weighting

Three alternatives all move the number up, so the reported figure is the conservative one.

| variant | thin | total | share |
|---|---:|---:|---:|
| base: maximum cumulative total | 107.28 GW | 691.37 GW | 15.52 per cent |
| sum of the increment column instead | 106.95 GW | 609.63 GW | 17.54 per cent |
| live pipeline only (everything not Built) | 107.01 GW | 611.77 GW | 17.49 per cent |
| unweighted, developer entities | 260 | 1,336 | 19.46 per cent |

Built capacity is 79.60 GW with a thin share of 0.3 per cent, which is why including it lowers the share: already-connected plant is almost entirely held by capitalised operators. Composition by connection stage, lead plant type and host transmission owner is as follows.

| cut | GW | thin GW | thin share |
|---|---:|---:|---:|
| Scoping | 520.59 | 94.57 | 18.2 per cent |
| Awaiting Consents | 48.91 | 9.25 | 18.9 per cent |
| Consents Approved | 39.19 | 2.80 | 7.2 per cent |
| Built | 79.60 | 0.28 | 0.3 per cent |
| Energy Storage System | 368.36 | 88.44 | 24.0 per cent |
| Wind Onshore | 61.72 | 6.97 | 11.3 per cent |
| Wind Offshore | 115.58 | 5.00 | 4.3 per cent |
| CCGT | 69.52 | 3.38 | 4.9 per cent |
| Nuclear | 29.76 | 0.00 | 0.0 per cent |
| NGET | 513.40 | 72.88 | 14.2 per cent |
| SPT | 82.75 | 19.58 | 23.7 per cent |
| SHET | 91.04 | 14.82 | 16.3 per cent |

The concentration in storage and at the Scoping stage is the shape the GB policy debate has assumed and has not previously had measured on the counterparty margin.

### 5.3 The pre-specified attack, part one: the special-purpose-vehicle carve-out

The confound is that the measure may be recording corporate structure rather than absence of capital. The thresholds of Section 4.5 were fixed before the attacked values were computed: survives at or above 10.345 per cent, weakened between 5.173 and 10.345 per cent, overturned below 5.173 per cent.

| detector | group-affiliated | residual standalone | restated share | ratio to raw | verdict |
|---|---:|---:|---:|---:|---|
| strict, address only, $K=50$ | 18.30 GW, 53 projects | 88.98 GW | 12.87 per cent | 0.83 | SURVIVES |
| primary, address or name stem | 55.86 GW, 146 projects | 51.43 GW | 7.44 per cent | 0.48 | WEAKENED |
| maximal, concentration filter off | 78.47 GW, 215 projects | 28.81 GW | 4.17 per cent | 0.27 | OVERTURNED |

The verdict is taken on the primary detector, which is the version most favourable to the critic short of absurdity. It over-flags by construction, catching genuine corporate families (SSE DE SOLAR HOLDCO with nine positions and 5.40 GW, all dormant, inside the SSE group; LOW CARBON SOLAR PARK 28; four thin RPC ELMYA CARNATION vehicles) and also unrelated companies that merely share a place name: SOUTHAMPTON ENERGY STORAGE is flagged because 269 companies begin with SOUTHAMPTON and eighteen of those are capitalised filers.

The restated headline is therefore 7.44 per cent of the register, 51.43 GW, with a developer-cluster bootstrap mean of 7.45 per cent and a 95 per cent interval of 5.15 to 10.13 per cent. That interval does not overlap the raw measure's interval of 12.46 to 18.99 per cent, so the two figures are statistically distinguishable and the carve-out is not a rounding decision: it more than halves the number.

The maximal detector is reported as a bound and not as an estimate. It counts a company registered at an address holding 87,557 companies as group-affiliated because a large filer also uses that hub, which is exactly the artefact documented in reference [19]. Under the programme rule that the least favourable cut is quoted, the abstract carries it: 4.17 per cent, which is below the pre-specified overturn threshold of 5.173 per cent. The concentration filter is the whole game, and its sensitivity is monotone and large.

| address concentration filter | restated share |
|---|---:|
| 10 companies or fewer | 15.40 per cent |
| 20 or fewer | 15.00 per cent |
| 50 or fewer (base case) | 12.87 per cent |
| 100 or fewer | 11.07 per cent |
| 250 or fewer | 9.64 per cent |
| 1,000 or fewer | 8.31 per cent |

Reported honestly, the address-only measure spans 15.40 to 8.31 per cent as the filter loosens from 10 to 1,000 companies per address. The filter, not the data, drives that column, and no address-based statistic in this paper is reported without it.

### 5.4 The carve-out is behaviourally validated

The attack lands on the measurement, so the question of whether the carve-out is substantively right cannot be settled by definition. If a thin filing were nothing but the legal form of a capitalised parent's project vehicle, the carved-out entities would behave in the queue like capitalised developers. They do. The residual does not.

| group | at-risk project-intervals | exits | exit rate per interval | Wilson 95 per cent |
|---|---:|---:|---:|---|
| substantive filers (tier C) | 7,751 | 85 | 1.10 per cent | 0.89 to 1.35 |
| thin, group-affiliated | 411 | 6 | 1.46 per cent | 0.67 to 3.15 |
| thin, standalone | 479 | 17 | 3.55 per cent | 2.23 to 5.61 |
| unmatched | 1,090 | 21 | 1.93 per cent | 1.26 to 2.93 |

Thin standalone positions leave the queue at 3.24 times the substantive rate, with a Fisher exact odds ratio of 3.32 and p = 7.3e-05 against a minimum detectable rate ratio of 2.49 at 80 per cent power. Thin but group-affiliated positions leave at 1.33 times the substantive rate, and their interval of 0.67 to 3.15 per cent covers the substantive rate of 1.10 per cent: on these data the carved-out entities and the capitalised filers are not statistically distinguishable, which is precisely the result the carve-out needs.

The gradient is not a restatement of project youth or of early stage. Within the three-to-five-year developer age band it is stronger, at 0.68 per cent for substantive filers (9 exits on 1,329 intervals) against 5.38 per cent for thin standalone (15 on 279). Within the Scoping stage it persists, at 1.43 per cent (70 on 4,898) against 3.96 per cent (17 on 429). In the five-plus band the thin standalone cell holds one exit on 152 intervals and carries no information; no statement is made from it.

### 5.5 The pre-specified attack, part two: the age confound

The second confound is the filing lifecycle. Thin developers are indeed much younger, with a mean age of 4.00 years against 11.38 years for substantive developers at the project level.

| test | denominator | thin | share | ratio to raw | verdict |
|---|---:|---:|---:|---:|---|
| developers incorporated at least 3 years before the snapshot | 564.70 GW, 1,786 projects | 64.35 GW | 11.39 per cent | 0.73 | SURVIVES |
| developers incorporated at least 5 years before | 331.98 GW, 1,220 projects | 15.47 GW | 4.66 per cent | 0.30 | OVERTURNED |
| direct standardisation to the February 2023 age composition | 691.37 GW | not applicable | 15.34 per cent | 0.99 | SURVIVES |

The three-year test isolates the mechanism the confound actually names. A company three years old has had first accounts due at 21 months and has filed at least once; if it files dormant accounts it has affirmatively declared no significant accounting transaction in the period. Within that population 11.39 per cent of capacity is still thin, so the filing lifecycle does not generate the raw measure. Standardisation says the same thing from the other direction, moving the share only from 15.52 to 15.34 per cent.

The five-year test is reported because it fails, and it fails informatively.

| developer age band | 2026 capacity | 2026 thin share | 2023 weight |
|---|---:|---:|---:|
| under 2 years | 21.93 GW | 94.9 per cent | 8.8 per cent |
| 2 to 3 years | 83.91 GW | 26.4 per cent | 9.2 per cent |
| 3 to 5 years | 232.72 GW | 21.0 per cent | 14.2 per cent |
| 5 to 10 years | 144.86 GW | 9.5 per cent | 11.8 per cent |
| 10 years or more | 187.12 GW | 0.9 per cent | 56.1 per cent |

Requiring five years of age removes 359 GW, which is essentially all of the queue's growth, because that growth is the entrant wave. The February 2023 register's own thin share, measured identically, was 2.42 per cent, 7.28 GW of 300.50 GW. The queue did not become thin; the capacity added since 2023 arrived thin.

That is the honest limit of a cross-section. The substance signal and the entrant-cohort signal are not separable on these data, and any claim of the form "undercapitalised entities crowd the queue" is inseparable here from "the queue's new capacity is held by newly incorporated vehicles". The behavioural gradient of Section 5.4 is the only evidence distinguishing them, and it does so within the three-to-five-year band.

### 5.6 The attack outcome and the restated headline

The overall pre-specified verdict is WEAKENED. Applying both attacks jointly, restricting to developers at least three years old with no traceable capitalised affiliate, leaves 32.20 GW of 564.70 GW, 5.70 per cent, a ratio of 0.37 to the raw measure, above the one-third overturn boundary but not by much.

Three figures are defensible, in descending order:

1. 15.52 per cent, 107.28 GW, is what the register says when group affiliation is ignored. It is true as a statement about filings and it more than doubles the restated figure. It should never be quoted alone.
2. 7.44 per cent, 51.43 GW, bootstrap interval 5.15 to 10.13 per cent, survives a generous carve-out of every entity with a traceable capitalised affiliate, and the carved-out entities demonstrably behave differently in the queue from the residual.
3. 5.70 per cent, 32.20 GW, survives that carve-out and a three-year incorporation requirement simultaneously, and 4.17 per cent survives the maximal carve-out, which crosses the pre-specified overturn boundary.

The headline this paper carries is the second. The first is the raw measurement, the third is the floor.

### 5.7 Queue exit is slow, and the reform-window snapshot

Snapshot diffing recovers 129 exits removing 50.82 GW over 3.42 years and 5,530.1 project-years at risk.

| interval | at risk | exits | GW at risk | GW exited | exit rate | annualised |
|---|---:|---:|---:|---:|---:|---:|
| 2023-02-14 to 2023-12-08 | 953 | 18 | 300.50 | 3.54 | 1.89 per cent | 2.32 per cent |
| 2023-12-08 to 2024-06-01 | 1,421 | 14 | 482.79 | 6.66 | 0.99 per cent | 2.04 per cent |
| 2024-06-01 to 2024-10-02 | 1,689 | 22 | 587.56 | 12.39 | 1.30 per cent | 3.87 per cent |
| 2024-10-02 to 2024-12-25 | 1,755 | 19 | 601.13 | 11.94 | 1.08 per cent | 4.71 per cent |
| 2024-12-25 to 2025-07-24 | 1,832 | 29 | 626.13 | 5.21 | 1.58 per cent | 2.74 per cent |
| 2025-07-24 to 2026-07-17 | 2,081 | 27 | 703.20 | 11.07 | 1.30 per cent | 1.32 per cent |

The pooled annual exit hazard is 2.33 per cent, Wilson interval 1.97 to 2.76 per cent, and the discrete survival of a queue position falls only to 0.921 over the whole span. Against that, the register grew from 300.50 GW to 691.37 GW. Exit is not what has been happening to this queue; accumulation is. By lead plant type the per-interval exit rate is 1.16 per cent for Energy Storage Systems (64 exits on 5,541 intervals), 0.76 per cent for Wind Onshore (13 on 1,709), 1.94 per cent for Wind Offshore (15 on 775) and 3.26 per cent for standalone photovoltaics (7 on 215).

The final interval spans the Gate 2 announcement of 8 December 2025 and can be described, though not identified. It is the only interval in which the register contracts: 703.20 GW and 2,081 projects on 24 July 2025 against 691.37 GW and 2,070 projects on 17 July 2026, a fall of 11.82 GW. Its 27 exits give the lowest annualised hazard in the series, 1.32 per cent, though annualised rates in this table vary with snapshot spacing and this interval is the longest. Nothing here supports a causal reading: there is one post-reform snapshot, no counterfactual queue, and the capacity fall is of the same order as the interval's gross exits. What can be said is that seven months after Gate 2 the register had not shed capacity on anything like the scale of the reform's headline partition.

### 5.8 The substance gradient in exit, and where it is a null

| tier | at risk | exits | rate | Wilson 95 per cent | rate ratio | Fisher p | MDE rate ratio |
|---|---:|---:|---:|---|---:|---:|---:|
| A, no substance | 326 | 6 | 1.84 per cent | 0.85 to 3.96 | 1.68 | 0.184 | 2.83 |
| B, minimal | 564 | 17 | 3.01 per cent | 1.89 to 4.77 | 2.75 | 0.00046 | 2.37 |
| C, substantive | 7,751 | 85 | 1.10 per cent | 0.89 to 1.35 | 1.00 | not applicable | not applicable |
| unmatched | 1,090 | 21 | 1.93 per cent | 1.26 to 2.93 | 1.76 | not applicable | 1.99 |

Tier B is a clear positive result. Tier A is a null at this sample size and is reported as one: with 326 at-risk project-intervals the design can detect only a rate ratio of 2.83 or larger at 80 per cent power, and the observed 1.68 sits below that. Tier A and tier C are not statistically distinguishable here. The tier A null is uninformative about anything smaller than a near-tripling of the exit rate and is not evidence that dormant developers behave like capitalised ones.

Progression shows a much sharper gradient than exit. The share of projects standing at a consented-or-later stage in the current register is 6 of 162 for tier A (3.70 per cent), 13 of 144 for tier B (9.03 per cent) and 456 of 1,695 for tier C (26.90 per cent). Thin capacity is not merely somewhat more likely to leave; it is overwhelmingly parked at Scoping. The unmatched group is 33 of 69 (47.83 per cent), which is a warning about that residual rather than a finding: it contains large operators whose registered names do not normalise onto the company register, including EGGBOROUGH POWER LIMITED, LYNEMOUTH POWER LIMITED and CORBY POWER LIMITED, alongside numbered vehicles.

Every statement in this subsection is predictive rather than causal, and the substance tier is measured from the current company-register snapshot and applied to earlier queue snapshots, so the classifier itself carries a look-ahead of unknown sign.

The insolvency margin is real and too thin to carry weight. Six of 1,336 matched developers carry an insolvency or strike-off status, holding 1.943 GW: Queequeg Renewables Ltd (liquidation, 1.58 GW), ENSO GREEN HOLDINGS G LIMITED (proposal to strike off, 0.12 GW), JEPIPHANY LIMITED (proposal to strike off, 0.09 GW), South Street BESS Limited (proposal to strike off, 0.063 GW), UK RENFREWSHIRE 1 LTD (proposal to strike off, 0.050 GW) and ARL O09 LIMITED (administration, 0.040 GW). Two of the six file thin accounts. No matched developer is dissolved. None appears in the on-disk Gazette feed, which is a partial sample, so that zero is a property of the feed and not a finding. Six events cannot support a classifier statement of any kind and none is made.

### 5.9 Gate labels and thin capacity, with a caveat that limits the reading

| gate label | projects | GW | thin GW | thin share | mean developer age |
|---|---:|---:|---:|---:|---:|
| Gate 1 | 707 | 275.24 | 59.70 | 21.7 per cent | 8.37 years |
| Gate 2 | 59 | 9.54 | 1.34 | 14.1 per cent | 7.84 years |
| no gate label | 1,304 | 406.59 | 46.24 | 11.4 per cent | 11.41 years |

Gate 1, the holding category for projects that have not met the milestone requirements, carries almost twice the thin share of the capacity with no gate label. That is the paper's own evidence that a readiness screen and a counterparty screen are correlated and are not the same instrument.

The caveat is severe and is stated rather than buried. The portal note attached to the Gate column says it will remain empty until agreements are countersigned. The 1,304 projects with no gate label are therefore un-countersigned, not un-gated, and the comparison confounds gate assignment with contracting progress. The 59 Gate 2 projects at 9.54 GW cannot be reconciled with the roughly 283 GW that NESO announced on 8 December 2025 [1], which is consistent with the countersignature reading and inconsistent with treating this column as the reform outcome. Gate 2 in this table holds 59 projects of which eight are thin, which supports no statement at all, and none is made. The table is reported as a cross-section of contracting progress, not as a measurement of the reform.

### 5.10 Planning survival, as an independent second panel

The planning panel yields 14,029 spells with a dated application, censored at 31 March 2026, with 2,334 dated attrition events, 2,915 operational events and 8,780 censored spells. Attrition is undercounted by 224 rows that carry an attrition status with no dated attrition event; these are treated as censored.

| horizon from application | attrition | operational | still at risk |
|---|---:|---:|---:|
| 1 year | 8.7 per cent | 4.9 per cent | 10,679 |
| 2 years | 12.3 per cent | 12.0 per cent | 7,833 |
| 3 years | 13.7 per cent | 16.4 per cent | 5,580 |
| 5 years | 20.5 per cent | 25.6 per cent | 2,263 |
| 10 years | 25.5 per cent | 40.6 per cent | 759 |

At five years, by technology: solar photovoltaics (n = 7,175) 15.6 per cent attrition against 25.1 per cent operational; onshore wind (n = 2,650) 33.8 against 20.4; battery (n = 2,578) 18.2 against 11.1; offshore wind (n = 96) 4.6 against 17.4. Onshore wind is the only large technology more likely to die than to be built at five years. Among the 2,915 spells that reached operation, the application-to-operational duration has a median of 2.04 years and a 90th percentile of 6.58 years, with wide dispersion: solar 1.20 and 2.44 on n = 1,334, onshore wind 4.46 and 8.76 on n = 767, battery 3.07 and 5.65 on n = 147.

This panel is reported because it is the only independent evidence in the paper on how project-level attrition behaves in Great Britain, and because it sets the scale against which the transmission queue's 2.33 per cent annual exit hazard should be read. It is not joined to the queue, for the reasons given in Section 3.2.

## 6 Discussion

### 6.1 What the restated number means

Roughly one gigawatt in thirteen of contracted transmission capacity, 51.43 GW of 691.37 GW, is held by a standalone company that has told the registrar it is dormant, has filed nothing, or sits below the micro or small thresholds, and for which no capitalised corporate affiliate can be found in the register. On the least favourable carve-out that falls to 28.81 GW, 4.17 per cent; on the joint carve-out with a three-year age requirement it is 32.20 GW, 5.70 per cent. The reported interval on the headline is 5.15 to 10.13 per cent.

What makes that a measurement rather than a definitional artefact is Section 5.4. The entities the detector removes exit the queue at 1.46 per cent per interval, statistically indistinguishable from the 1.10 per cent of capitalised filers; the entities it retains exit at 3.55 per cent, three and a quarter times the capitalised rate, at p = 7.3e-05 against a minimum detectable rate ratio of 2.49. A carve-out that removes capacity arbitrarily would not produce that split. The behavioural leg is the reason the paper leads on 7.44 per cent rather than treating the whole exercise as sensitivity analysis.

### 6.2 What it means against the operator's own screen

The comparison a well-briefed reader will make is with Gate 2 [1] and with the grey capacity-share figures already circulating [21], [22]. The claim here is not that this measure is better. It is that it is a different instrument, and the paper's own numbers show how different. Gate 1 capacity is 21.7 per cent thin against 11.4 per cent for capacity with no gate label, so the readiness screen and the counterparty screen are correlated; but 46.24 GW of thin capacity carries no gate label at all, and 215.54 GW of Gate 1 capacity is not thin. A readiness screen asks whether the project can proceed. A registry screen asks whether the entity holding the contract has ever declared a significant accounting transaction. These are different questions and the register answers the second for free, twice weekly, for every position.

The more useful framing for policy is not rivalry but validation. If the gate assignment were a complete screen, thin standalone capacity should concentrate almost entirely inside Gate 1. It does not. And a registry screen has three properties the incumbent screens do not: it is reproducible from published data, it can be recomputed on any past snapshot, and it costs nothing to run.

### 6.3 Design implications, stated with the trade-off attached

Reference [14] shows formally that prequalification requirements and non-delivery penalties raise realisation rates at the cost of higher award prices and of screening out entrants with weaker balance sheets, and reference [13] shows what happens when a bidder class can hold an allocation without either. The GB queue currently prices a position at close to zero for a dormant company, and Section 5.7 shows the position is very rarely taken away: 2.33 per cent a year, with survival of 0.921 over 3.42 years, while the register more than doubled. Set against the US benchmark in reference [3], where 72 per cent of plants and 78 per cent of capacity withdrew across the 2000-2018 cohort, GB's queue is not one that clears. That contrast does not depend on the contested filing-status construct at all and is, on its own, the most quotable fact in this paper.

It does not follow that thin filers should be excluded. Three cautions apply. First, a filing-status screen would fall hardest on new entrants, which is exactly the cost reference [14] identifies, and 94.9 per cent of the capacity behind developers younger than two years is thin. Second, the measure has a false-positive rate this paper can bound only crudely: the strict-versus-primary detector gap of 12.87 against 7.44 per cent is the range across which a plausible affiliation rule moves the answer. Third, and decisively, the measure is not a prediction. Thin standalone positions exit at 3.55 per cent per interval, which is more than three times the capitalised rate and still means roughly 96 per cent of them persist from one snapshot to the next. Nothing here licenses a statement about any individual project.

The defensible policy reading is narrower and, we think, more useful: the registry signal is a cheap, reproducible, second screen that is correlated with but not implied by readiness, and it is available at the moment of application, before any milestone has been tested.

### 6.4 Limits

The measure is filing regime, not financial quantity. Every number in this paper derives from one categorical field, and not a pound of assets, turnover or equity appears anywhere. Reference [18] shows that filed accounts can be read quantitatively for UK energy vehicles, and the obvious extension is to parse the iXBRL accounts of the tier B population and report a net-assets distribution. Until that is done the estimator is named for what it measures, and the title of this paper says filing status rather than balance sheet for that reason.

The micro-entity category spans two threshold regimes. The pre-April-2025 thresholds were turnover of GBP 632,000 and a balance-sheet total of GBP 316,000; the 2024 regulations raised them to GBP 1,000,000 and GBP 500,000 for accounting periods beginning on or after 6 April 2025 [7]. The July 2026 register therefore contains micro-entity labels awarded under both, mechanically broadening tier B for later filers. Our pipeline reads only the category label, so we cannot report whether the tier B share is sensitive to filings straddling the transition. This biases tier B upward for late filers by an amount we do not estimate.

The cross-section cannot separate substance from entrant cohort. Section 5.5 is explicit: the five-year age restriction removes 359 GW and the result with it, and the February 2023 register's own thin share was 2.42 per cent. The queue's new capacity and its thin capacity are largely the same capacity. The three-year test and the age standardisation both survive, and the behavioural gradient within the three-to-five-year band is the only evidence that separates the two stories, but a reader who wants a clean separation will not find one here.

Four further limits are recorded. The substance classifier is built from the current company-register snapshot and applied to 2023 and 2024 queue snapshots, so the exit gradient carries a look-ahead of unknown direction. Queue exit pools withdrawal, termination and administrative re-identification, and re-identification could not be checked on the 2023 snapshots. Developer death rests on company status alone, because the Gazette feed on disk is a partial sample returning zero hits for this population. And the exact-normalised join is a lower bound: 20.84 GW is unmatched, the residual is heterogeneous, and a fuzzy address-assisted matcher of the kind used in reference [19] would recover part of it, which is why the residual is reported as bounds of 15.52 to 18.53 per cent on the raw measure rather than assumed away.

Finally, the group detector is a heuristic on public data, not an ownership graph. It has no access to persons-with-significant-control filings or to group structure, it flags companies that merely share a place name, and its answer moves from 15.40 to 8.31 per cent as the address concentration filter loosens. We report that curve rather than a single number for exactly that reason, and we regard the detector, with its sensitivity curve, as one of the paper's transferable outputs.

## 7 Conclusion

Great Britain's transmission connection queue can be joined to the corporate register, mechanically and reproducibly, at 96.4 per cent of developer names and 97.0 per cent of capacity. That is roughly twice the coverage the largest US interconnection study achieved by hand [5], and it makes a question askable in Great Britain that cannot currently be asked anywhere else: not whether a queued project is ready, but what kind of entity holds the contract.

The answer, after a pre-specified and deliberately over-inclusive carve-out of every queue holder with a traceable capitalised affiliate, is 7.44 per cent of contracted capacity, 51.43 GW, held by standalone entities whose latest filing is dormant, absent, micro-entity or small-exempt, with a bootstrap interval of 5.15 to 10.13 per cent. The naive measure that ignores group affiliation is 15.52 per cent, more than double, and it should not be quoted alone; under the least favourable carve-out the figure is 4.17 per cent, which crosses the overturn threshold fixed before the attacked values were computed. The carve-out is behaviourally validated, in that the entities it removes exit the queue at a rate indistinguishable from capitalised developers while the residual exits at more than three times that rate.

Around that measurement sit two facts about the queue itself. Positions leave at 2.33 per cent a year, and survival over 3.42 years is 0.921, while the register grew from 300.50 GW to 691.37 GW: this is a queue that accumulates rather than one that clears, in sharp contrast to the US evidence. And thin capacity is overwhelmingly parked at the earliest stage, with 3.70 per cent of tier A projects at a consented-or-later stage against 26.90 per cent of substantive-filer projects.

What this paper does not establish is that any of these projects will fail to connect. Filing status is a signal about developer capitalisation, measured on one categorical field, on a cross-section that cannot separate capitalisation from entrant cohort. The contribution is a measurement, an attack on it that halves it, and a reproducible instrument that a system operator or regulator could recompute on any snapshot at no cost.

## References

[1] NESO (2025). Connections Reform: Gate 2 results. National Energy System Operator, announced 8 December 2025. Reported outcome: approximately 283 GW of generation and storage receiving Gate 2 offers against a pre-reform queue of over 700 GW, with approximately 217 GW of otherwise ready projects held at Gate 1.

[2] Ofgem (2025). Gate 2 Criteria Methodology Final Decision, and CMP434 and CMP435 Final Decisions. Office of Gas and Electricity Markets, 15 April 2025.

[3] Gorman, W., Mulvaney Kemp, J., Rand, J., Seel, J., Wiser, R., Manderlink, N., Kahrl, F., Porter, K., and Cotton, W. (2025). Grid connection barriers to renewable energy deployment in the United States. Joule, 9(2), article 101791. DOI 10.1016/j.joule.2024.11.008 (published online 6 December 2024).

[4] Rand, J., Manderlink, N., Gorman, W., Wiser, R., Seel, J., Mulvaney Kemp, J., Jeong, S., and Kahrl, F. (2024). Queued Up: 2024 Edition. Characteristics of Power Plants Seeking Transmission Interconnection as of the End of 2023. Lawrence Berkeley National Laboratory. Earlier edition: Rand, J., et al. (2021). Queued Up: Characteristics of Power Plants Seeking Transmission Interconnection as of the End of 2020. Lawrence Berkeley National Laboratory. DOI 10.2172/1784303.

[5] Johnston, S., Liu, Y., and Yang, C. (2023). An Empirical Analysis of the Interconnection Queue. NBER Working Paper 31946, National Bureau of Economic Research, December 2023. DOI 10.3386/w31946. A substantially revised version circulates on the authors' pages; the version is to be pinned before any page-level fact is cited.

[6] Companies Act 2006, section 1169 (dormant companies), by reference to section 386 (duty to keep accounting records).

[7] The Companies (Accounts and Reports) (Amendment and Transitional Provision) Regulations 2024, raising the micro-entity thresholds from turnover of GBP 632,000 and a balance-sheet total of GBP 316,000 to GBP 1,000,000 and GBP 500,000 for accounting periods beginning on or after 6 April 2025.

[8] Caballero, R.J., Hoshi, T., and Kashyap, A.K. (2008). Zombie lending and depressed restructuring in Japan. American Economic Review, 98(5), 1943-1977.

[9] McGowan, M.A., Andrews, D., and Millot, V. (2018). The walking dead? Zombie firms and productivity performance in OECD countries. Economic Policy, 33(96), 685-736.

[10] Banerjee, R., and Hofmann, B. (2018). The rise of zombie firms: causes and consequences. BIS Quarterly Review, September 2018.

[11] Ostler, N., Li, F., and Dale, L. (2024). A new approach to manage the connection queue. IET Smart Grid, 7(6), 1064-1073. DOI 10.1049/stg2.12200.

[12] Pollitt, M.G., Duma, D., Mitchell, R., and Covatariu, A. (2026). Managing Great Britain's electricity distribution connection queue: lessons from auction theory and a potential position trading system. Utilities Policy, 98, article 102099. DOI 10.1016/j.jup.2025.102099.

[13] Grashof, K., Berkhout, V., Cernusko, R., and Pfennig, M. (2020). Long on promises, short on delivery? Insights from the first two years of onshore wind auctions in Germany. Energy Policy, 140, article 111240. DOI 10.1016/j.enpol.2020.111240.

[14] Kreiss, J., Ehrhart, K.-M., and Haufe, M.-C. (2017). Appropriate design of auctions for renewable energy support: prequalifications and penalties. Energy Policy, 101, 512-520. DOI 10.1016/j.enpol.2016.11.007.

[15] Roddis, P., Carver, S., Dallimer, M., Norman, P., and Ziv, G. (2018). The role of community acceptance in planning outcomes for onshore wind and solar farms: an energy justice analysis. Applied Energy, 226, 353-364. DOI 10.1016/j.apenergy.2018.05.087.

[16] Harper, M., Anderson, B., James, P.A.B., and Bahaj, A.S. (2019). Onshore wind and the likelihood of planning acceptance: learning from a Great Britain context. Energy Policy, 128, 954-966. DOI 10.1016/j.enpol.2019.01.002.

[17] Hussain, M.M., Concetti, C., Toke, D., Thomas, K., Duffy, P., and Vergunst, J. (2025). "Here comes the sun": determinants of solar farm planning at local authority level in England. Energy Research and Social Science, 120, article 103916. DOI 10.1016/j.erss.2024.103916.

[18] Aldersey-Williams, J., Broadbent, I.D., and Strachan, P.A. (2019). Better estimates of LCOE from audited accounts: a new methodology with examples from United Kingdom offshore wind and CCGT. Energy Policy, 128, 25-35. DOI 10.1016/j.enpol.2018.12.044.

[19] Zhane, K. (2026). The registered-office artefact: how address concentration and reverse causality invert effect estimates in firm-to-premises data linkage. Working paper (UK-1a), submission-ready.

[20] Zhane, K. (2026). When the wind pays back: revenue risk, negative-price carve-outs, and the activation option in Great Britain's CfD portfolio, 2016-2026. Working paper (UK-07).

[21] Centrica (2023). Independent report estimating approximately 62 GW of "phantom" projects in the Great Britain transmission connections queue at scoping phase without secured land rights or planning consent, reported from 24 October 2023 in the trade press (Utility Week, Solar Power Portal, Energy Live News, Recharge) and confirmed by Centrica's own press release. The exact title of the underlying primary report document could not be independently confirmed.

[22] Energy Networks Association (2024). Energy networks lay to rest 10GW of "zombie" connection projects. Newsroom release, published on or around 26 September 2024, reporting the removal of approximately 10 GW of stalled or speculative projects from distribution connection queues under queue-management milestones since the launch of ENA's Strategic Connections Group.

[23] NESO Data Portal. Transmission Entry Capacity (TEC) Register. National Energy System Operator, seven dated snapshots from 14 February 2023 to 17 July 2026. The Gate column was added on 21 November 2025 with the portal note that it will remain empty until agreements are countersigned.

[24] Department for Energy Security and Net Zero. Renewable Energy Planning Database, quarterly extracts: September 2021, Q3 2025 and Q1 2026. Open Government Licence v3.0.

[25] Companies House. Free Company Data Product, full company register snapshot, 5,734,779 companies. Open Government Licence v3.0.

[26] The Gazette. Insolvency and corporate event notices, partial on-disk event feed of 55,716 events covering 33,347 companies. Open Government Licence v3.0.

[27] Efron, B. (1979). Bootstrap methods: another look at the jackknife. Annals of Statistics, 7(1), 1-26.

[28] Cameron, A.C., Gelbach, J.B., and Miller, D.L. (2008). Bootstrap-based improvements for inference with clustered errors. Review of Economics and Statistics, 90(3), 414-427.

[29] Wilson, E.B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212.

[30] Aalen, O.O., and Johansen, S. (1978). An empirical transition matrix for non-homogeneous Markov chains based on censored observations. Scandinavian Journal of Statistics, 5(3), 141-150.

## Appendix A. Reproduction

The pipeline is five numbered Python scripts run in order under a shared virtual environment with SEED = 0, no network access and no wall-clock dependence: ingest (0.8 s), panel build (47.3 s), headline (0.4 s), attack (1.0 s) and supporting findings (1.0 s). The register snapshot date of 17 July 2026 is the fixed as-at date for every age and duration calculation, so reruns reproduce identically; re-running the headline and attack scripts reproduces both result files byte for byte. Console logs are kept beside the scripts. Every input file is sha256-hashed at ingest and all ten hashes reconcile with the on-disk manifest.

Machine-readable outputs, one per stage, hold every figure quoted in this manuscript: ingest hashes and row counts; the linkage panel and group-affiliation signal counts; the headline statistic with its bounds, bootstrap and composition; the two pre-specified attacks with their fixed thresholds and verdicts; and the supporting queue-attrition, substance-gradient, planning-survival, gate and insolvency results.

## Appendix B. Pre-specification record

The abstract-carrying statistic was named in the project specification before it was computed, in the following words: the share of Great Britain's contracted transmission connection queue capacity, as at the NESO TEC Register of 17 July 2026, held by developer entities whose most recent Companies House accounts filing shows negligible substance, defined as dormant, no accounts filed, micro-entity or total-exemption-small.

The two confounds attacked in Section 5, corporate structure and filing lifecycle, were named at the same time, as was the verdict rule of Section 4.5: survives at or above two thirds of the raw value, weakened between one third and two thirds, overturned below one third. With a raw value of 15.518 per cent those boundaries are 10.345 per cent and 5.173 per cent. The registered-office concentration filter of 50 companies per address was inherited from reference [19] and was not tuned; its full sensitivity curve is reported in Section 5.3. The recorded outcome is WEAKENED on the primary detector, and the manuscript carries the restated figure accordingly.
