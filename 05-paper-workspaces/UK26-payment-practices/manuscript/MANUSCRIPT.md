# Silence Before Failure: The Distress-Signal Content of Mandatory Payment-Practices Disclosure

Target journal: Journal of Financial Stability (ladder: British Accounting Review; International Review of Financial Analysis)
Manuscript type: Full-length research article (measurement study)
Status: G3 draft; every number from the audited G2 pipeline (SEED=0, deterministic); pre-submission red team pending

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Large UK companies and limited liability partnerships must publish, twice a year, their average time to pay suppliers and the share of invoices not paid within agreed terms. This paper provides the first linkage of that disclosure census to the reporters' own subsequent insolvency. We join 109,403 reports from 10,149 reporters (2017 to 2026) to Gazette insolvency notices, yielding 69 failed reporters against a control pool of 10,080 survivors. The statistic named before any outcome comparison, the share of failed reporters whose within-firm rise in average days to pay exceeds the median rise of matched surviving controls, is 0.545 (Wilson 95 per cent interval 0.415 to 0.670; 55 eligible events): a null. The least favourable of nine robustness cuts is 0.564 (0.433 to 0.686), still statistically indistinguishable from one half, and at 55 events the design detects a true share of 0.685 at 80 per cent power. What discriminates is not what failing firms disclose but whether they disclose at all: 37 of 68 failed reporters (0.544) filed nothing in the year before their event, against a matched-control silence rate of 0.269, a risk ratio of 2.02 (difference +0.258, 95 per cent interval +0.140 to +0.371; one-sided simulated p below 0.0001). Failing reporters never taper through nil returns (0 of 55); they stop outright. Exploratory decomposition locates the disclosed signal in levels, not changes: median final late share 40 against 20 per cent for controls (placement 0.727, Wilson 0.598 to 0.827). Under a regime that evidence suggests compressed late payment, the informative margins are silence and a chronic level trait, not deterioration.

## 1 Introduction

Late payment to suppliers is the textbook way a stressed firm extracts liquidity from its least-priced creditor class. The United Kingdom's response to a decade of prompt-payment scandals, culminating in Carillion's January 2018 collapse after it had pushed standard terms to 120 days, was disclosure: the Reporting on Payment Practices and Performance Regulations 2017 require companies and limited liability partnerships above statutory size thresholds to publish, twice a year on a public government service with a full-CSV download, their average time to pay, the share of invoices not paid within agreed terms, and their standard payment terms [1]. The regime was reviewed, extended to 2031 and toughened in 2024 and 2025, with construction retentions added to the duty [2]. The disclosures are a census of large-firm payment behaviour, self-reported, standardised, event-dated and free.

A mandated disclosure of this kind carries two potentially informative margins. The first is its content: the numbers a firm reports about how it pays. The second is the act of reporting itself: whether the firm files at all. A growing literature has established that the regime has real effects on the disclosed margin. Disclosing buyers cut accounts payable and their suppliers' financing constraints eased [3]; regulated buyers reduced late payments, with contracting penalties for those revealed as late payers [4]; and the disclosed payment times vary systematically with payment-code membership and supply-chain finance [5]. What no study examines is whether either margin says anything about the discloser's own survival. The regime was built because payables stretching preceded failure at Carillion; whether the disclosures it mandates would actually have flagged the next failure is an open measurement question, and it is the question this paper answers.

We link the full disclosure census (111,286 reports from 10,149 reporters, 2017 to 2026, cleaned to 109,403) to insolvency notices in The Gazette, the UK's official public record. In a deliberately bounded event window, 69 reporters have a subsequent administration, creditors' voluntary liquidation or winding-up order. Before any outcome comparison ran, we froze a matched-control design and named a single abstract-carrying statistic: the share of failed reporters whose within-firm rise in average days to pay, from their own early-disclosure baseline to their final pre-insolvency disclosure, strictly exceeds the median rise among matched surviving controls measured to the same calendar cutoff. Under exchangeability this share is one half. The answer is 0.545 (Wilson 95 per cent 0.415 to 0.670, exact binomial p = 0.590, 55 eligible events): failing reporters do not visibly deteriorate, within firm, relative to survivors. The null is precise about what it excludes: with 55 events the design detects a true exceedance share of 0.685 at 80 per cent power, so shares between roughly 0.5 and 0.68 remain possible, but every one of nine pre-specified robustness cuts spans one half, and the magnitudes agree with the ranks: the median within-firm change in average days to pay is +0.0 days for failed reporters and +0.0 days for their matched controls, a median paired difference of +0.5 days with a bootstrap 95 per cent interval of -2.5 to +2.5 days.

The finding that carries the paper came out of the attack we ran on that null. A failing firm might simply stop filing, leaving a stale final report that mutes any drift. The staleness correction does not rescue the drift signal on any cut the data allow, but the cessation behaviour itself is the signal. At the event date, 37 of 68 failed reporters (0.544, Wilson 0.427 to 0.657) had filed nothing for over a year, despite a half-yearly statutory duty, against a mean silence rate of 0.269 among matched surviving controls scored on the same date: a risk ratio of 2.02, a Newcombe difference of +0.258 (+0.140 to +0.371), and zero of 10,000 seeded simulation draws from the control rates reaching the observed count (one-sided p below 0.0001). Failing reporters do not fade out through nil returns, which the regime provides for; the last pre-event filing is a nil return for 0 of 55 eligible failed firms. They go silent outright. Non-compliance with a disclosure duty as an observable, real-time distress marker connects to the older finding that filing timeliness on annual accounts reflects reporting incentives [6], but the payment-practices duty is half-yearly, machine-readable and centrally published, which makes silence on this register a sharper and faster screen than accounts lateness.

The paper is a measurement study of a mandated disclosure's information content, not a prediction bake-off. At 69 events every contrast is reported with its interval, every null with its minimum detectable effect, and the exploratory findings are named as such: a post-attack decomposition shows that the discriminating content of the disclosed numbers sits in levels rather than changes (failed reporters' median final late share is 40 per cent of invoices against 20 for matched controls, placement 0.727 with a Wilson lower bound of 0.598, the only interval in the paper clear of one half), a hypothesis that goes to the full-window replication rather than into the abstract. The systemic stakes are real: trade credit propagates failure along supplier chains [7], so knowing which margin of a payment-practices register actually carries distress information determines whether the register can feed supplier-side exposure monitoring at all.

The paper proceeds as follows. Section 2 positions the contribution against the regime's real-effects literature and the trade-credit canon. Section 3 describes the census, the outcome record and the panel. Section 4 sets out the frozen design, the pre-named estimator and the pre-specified attacks. Section 5 reports the results, with the attack outcomes first. Section 6 discusses mechanisms, policy and limits. Section 7 concludes.

## 2 Related work and position

Three literatures meet here: trade credit as finance, the real effects of the UK payment-practices regime, and filing behaviour as information.

The trade-credit canon treats payment terms as financing choices and regulation of terms as financial contracting. Barrot shows that payment terms function as financing in the French trucking industry, with long terms transmitting shocks to small carriers [8]; Breza and Liberman study the regulation of trade-credit terms at a large Chilean retailer as a financial-contracting problem [9]. On the failure margin, Jacobson and von Schedvin quantify, on Swedish register data, how corporate failure propagates along trade-credit chains, with creditor bankruptcy risk rising in incurred trade-credit losses [7]. On the victim side, Kaya documents that SMEs suffering late payment face credit rationing and worse loan terms across eleven European countries [10]. Closest in spirit to our question, Hirshleifer, Li, Lourie and Ruchti show that the payment behaviour trade creditors observe carries private information priced in US stock returns [11]: how a firm pays its suppliers reveals its condition. None of this work has a mandated self-disclosure of realised payment behaviour, and none links that disclosure to the discloser's own insolvency.

The UK regime itself now carries a substantial academic record, and this paper makes no claim to first academic use of the data. Grewal, Mohan and Pérez-Cavazos exploit the 2017 introduction to show that large disclosing firms cut payables while non-disclosing SMEs' receivables fell and their constraints eased, with reputational concern the identified mechanism [3]. Chuk, Lourie and Yoo use the disclosed late-payment figures to show that mandatory disclosure reduced late payments, most strongly for chronic late payers, and that disclosed late payers suffered contracting costs including supplier loss and negative stock reactions [4]. Flynn and Li use the gov.uk reports directly to explain variation in payment times over 2018 to 2021 [5]. The government's own statutory review confirmed the compliance case and extended the regime [2]. Every one of these is a real-effects or determinants design: the outcome is never the reporter's own failure, there is no insolvency-event linkage, no analysis of non-filing, and no survival-safe labelling problem to solve.

The delta this paper defends is therefore threefold. First, it is the first outcome linkage of the disclosure census to reporter insolvency: Gazette-event outcomes, census scope, labels built from the public event record rather than register presence, and a pre-named within-firm statistic reported as a precisely bounded null. Second, it is the first evidence that non-compliance with this disclosure duty is itself distress-informative: the compliance literature measures filing gaps [2] but never links them to outcomes, and the regime's academic record never examines the non-filing margin at all. Third, it reframes what signal the register actually publishes: levels discriminate and drift does not, which matters for anyone, including the credit bureaus marketing days-beyond-terms products, who would read the register as a deterioration alarm. The drift null is made more interesting, not less, by the real-effects results: if disclosure itself compressed late payment among regulated firms [4], then the within-regime drift margin is exactly where an effective regime would leave the least residual signal. The closest anchor for the silence finding is the accounts-timeliness literature [6], which shows UK private-company filing behaviour is deadline-driven and incentive-sensitive, but which never links lateness to insolvency events; here the link is direct, matched and dated.

## 3 Data

### 3.1 The payment-practices census

The full export of the UK payment-practices reporting service was downloaded anonymously on 2026-07-20: 111,286 reports, 98,940,224 bytes, published under the Open Government Licence v3.0, with the file's sha256 recorded in the data manifest. The duty applies to financial years beginning on or after 6 April 2017 for companies and LLPs exceeding statutory size thresholds, half-yearly. Reports carry the average time to pay in days, the share of invoices not paid within agreed terms, payment-speed bands, standard-terms fields, and a flag for periods with no payments made (the nil return). Three policy regimes are flagged in the export (Regime-1: 99,727 reports; Regime-2: 7,335; Regime-3: 4,224), so the 2024 and 2025 amendments are themselves observable in the data.

Panel hygiene removes one period-end typo row (year 3025) and 1,882 duplicate firm-period rows (same firm, same reporting period; the latest filing is kept), leaving 109,403 reports from 10,149 reporters with period ends from 2017 to 2026. Of these, 101,635 carry both signal fields and 15,871 are nil returns, which are filings, not missingness: 100.0 per cent of nulls in the signal fields are flagged nil returns, so no silent missingness enters the valid-report set. The median filing lag after the period end is 29 days, so the register is close to real time. Reporters file a median of 13 reports each, and 98.8 per cent of reporting periods are consistent with the half-yearly cadence.

### 3.2 Insolvency outcomes

Outcomes come from insolvency notices in The Gazette, the official public record, never from register presence: a dissolved firm vanishes from the live register, so register-based survival labels are structurally unsafe, while Gazette events are permanent and dated. The event record used here is a deliberately bounded on-disk sample: winding-up orders and administrator appointments for 2022-01 to 2024-12, and creditors' voluntary liquidation appointments for 2023 only. Within it, 69 reporters have a subsequent insolvency event (55 administrations, 9 CVL liquidator appointments, 5 winding-up orders), with event dates from 2022-02 to 2024-11, a 0.68 per cent minority class in the bounded window. The control pool is the 10,080 reporters with no Gazette event in that record. Event dates are Gazette publication dates, which lag the underlying appointment or order by days to weeks; every gap statistic inherits that lag.

The bounded record is a lower bound on the outcome mass by construction. On the 2026-07-01 register snapshot, 237 reporters sit in an insolvency-adjacent status (155 in liquidation, 73 in administration, 6 in administration or administrative receivership, 3 in voluntary arrangement) and a further 532 are absent, that is dissolved. Read strictly as scale corroboration and never as labels, this says the full 2017 to 2026 Gazette record holds several times the 69 events used here; the replication implications are taken up in Section 6.

### 3.3 Register linkage and sector

Company numbers in the export are 100.0 per cent well-formed Companies House identifiers, and 94.8 per cent of reporters match the 2026-07-01 register snapshot, which supplies SIC 2007 sections and company status; the shortfall is dissolution, not join failure, since the snapshot carries no dissolved companies. Sector is register SIC at 2026-07 and is missing for 22 of the 69 failed reporters (20 dissolved, 2 unclassified); their events are cohort-matched only, and Section 5 reports the sector-matched-only cut separately.

### 3.4 The panel tide

The panel exhibits a strong calendar drift that any within-firm design must respect: the half-yearly panel median late share falls from about 25 to 15 points and the median average days to pay from 35 to 31 between 2018 and 2025. A raw within-firm change therefore fights a population tide, which is one reason the design measures failed firms against calendar-matched controls and why a demeaned variant is among the pre-specified attacks. Distinct filers per year run 6,306 to 7,536 across 2018 to 2025, with 213 to 834 entrants a year after the 2018 entry wave, so population churn is modest.

## 4 Method

### 4.1 The frozen design

The matched-control design was frozen in code before any outcome comparison ran, and the abstract-carrying statistic was named at the same time. For each failed reporter $i$ with Gazette event date $e_i$, let $L_i$ be the date of the firm's last observed filing of any kind before $e_i$. All comparisons are measured to the calendar cutoff $L_i$, not to $e_i$: controls are only allowed to use reports filed on or before the failed firm's last filing date, so failed and control paths end at the same point in calendar time and control freshness cannot manufacture a spurious contrast. The event-date cutoff is the naive variant, tested as an attack.

Eligibility requires at least three valid (non-nil) disclosures filed before the event; 55 of the 69 failed reporters qualify. The control set $\mathcal{C}_i$ for event $i$ contains every reporter with no Gazette event in the bounded record, at least three valid disclosures filed by $L_i$, a first valid period end within 366 days of the failed firm's (cohort alignment), and the same SIC 2007 section where the failed firm's section is known; if fewer than 5 sector-matched controls exist, matching falls back to cohort only and the event is flagged. Matched sets hold a median of 898 controls per event (range 23 to 6,636); 43 of 55 events are sector matched.

### 4.2 The pre-named statistic

For firm $f$ (failed or control) and metric $m$ (average days to pay, the primary; share of invoices not paid within agreed terms, the pre-named secondary), the within-firm change is measured from the firm's own baseline, the mean of its first two valid disclosures, to its final valid disclosure filed by the cutoff:

$$D_f^{(m)} \;=\; F_f^{(m)} - B_f^{(m)}, \qquad B_f^{(m)} \;=\; \tfrac{1}{2}\left(x_{f,(1)}^{(m)} + x_{f,(2)}^{(m)}\right),$$

where $x_{f,(1)}^{(m)}$ and $x_{f,(2)}^{(m)}$ are the firm's first two valid disclosed values and $F_f^{(m)}$ its last valid disclosed value on or before the cutoff. The headline statistic is the share of eligible failed reporters whose change strictly exceeds the median change among their matched controls:

$$\hat{S} \;=\; \frac{1}{n} \sum_{i=1}^{n} \mathbf{1}\!\left\{ D_i \,>\, \underset{j \in \mathcal{C}_i}{\operatorname{med}}\, D_j \right\},$$

with $n = 55$. Ties count against the hypothesis. Under exchangeability of failed and control changes the null value is one half; the interval is Wilson 95 per cent and the p-value is exact binomial. As a magnitude-sensitive companion, each event's placement is the mid-rank position of the failed firm's change within its control distribution,

$$p_i \;=\; \frac{\#\{ j \in \mathcal{C}_i : D_j < D_i \} \;+\; \tfrac{1}{2}\,\#\{ j \in \mathcal{C}_i : D_j = D_i \}}{\lvert \mathcal{C}_i \rvert},$$

whose mean is tested against a seeded randomisation null that draws each event's placement uniformly from the achievable placements given its control count (10,000 draws). The median paired difference $D_i - \operatorname{med}_j D_j$ carries a seeded bootstrap 95 per cent interval over events.

### 4.3 The minimum detectable effect

A null at $n = 55$ is only as informative as its power, so the minimum detectable effect is reported wherever a null is claimed. For the sign statistic at 5 per cent two-sided and 80 per cent power, the detectable departure solves the fixed point

$$\delta^{\ast} \;=\; \frac{\tfrac{1}{2}\, z_{\alpha/2} \;+\; z_{\beta}\, \sqrt{ p^{\ast} (1 - p^{\ast}) }}{\sqrt{n}}, \qquad p^{\ast} \;=\; \tfrac{1}{2} + \delta^{\ast},$$

with $z_{\alpha/2} = 1.960$ and $z_{\beta} = 0.842$. At $n = 55$ this gives $p^{\ast} = 0.685$ (equivalently 0.315). Deterioration shares between roughly 0.5 and 0.68 therefore cannot be ruled out at the current event count; what the data determine is where the point estimate sits and that every design variant spans one half.

### 4.4 Silence at the event date

The second margin is the act of filing. At reference date $t$, a firm is silent if it filed nothing, valid or nil, in the 365 days before $t$. The comparison is restricted to firms whose duty is established, meaning the first filing lies at least 550 days before $t$, so at least one half-yearly report has fallen due since first filing; one young failed firm is excluded, leaving 68. For each event, the failed firm's silence indicator at $e_i$ is compared with the silence rate of its cohort-and-sector matched controls scored on the same date. Inference uses the risk ratio of the failed silence share to the mean per-event control rate, a Newcombe hybrid-Wilson 95 per cent interval for the difference against the pooled control rate, and a seeded simulation that draws each event's control-rate Bernoulli 10,000 times to obtain the null distribution of the silent-failed count. This is a prevalence comparison at matched dates under matched sampling, not a hazard model: control silence cannot be followed to a failure outcome inside the bounded window.

### 4.5 Pre-specified attacks

Two attacks were specified against the headline before any defence was mounted, and their outcomes are reported prominently in Section 5 whichever way they cut. Attack 1, filing cessation: a failing firm may stop filing, so the final disclosure is stale and any drift statistic is a statistic about a stale vantage point. Tests: the naive event-date cutoff (controls fresher by construction), staleness terciles of the gap from last valid disclosure to event, and silence itself as a predictor. Attack 2, composition and mandate: the panel tide, sector composition (construction is over-represented among failures), the 2024 to 2025 mandate changes, population churn, and possible hidden distress among quiet controls. Tests: half-year panel-median demeaning of both metrics, construction against non-construction and sector-matched-only cuts, the regime flag on every final pre-event disclosure, entry-cohort accounting, and control sets restricted to firms that themselves filed within 365 days of the event date. All code is deterministic with SEED=0; the stochastic elements (placement null, bootstrap, silence simulation) draw from seeded generators, and the pipeline re-runs end to end in about 4.5 minutes.

## 5 Results

### 5.1 The pre-named deterioration statistic is a null, and it is a precisely bounded one

Of the 69 failed reporters, 55 are eligible (the other 14 have fewer than three valid pre-event disclosures). The named statistic: 30 of 55 failed reporters deteriorate more than their matched-control median on average days to pay, $\hat{S} = 0.545$ (Wilson 0.415 to 0.670), exact binomial p = 0.590. The mean placement is 0.517 against a seeded randomisation null whose 95th percentile is 0.564 (one-sided p = 0.338). The magnitudes are as empty as the ranks: the median within-firm change in average days to pay is +0.0 days for failed reporters, +0.0 days for their matched controls, and the median paired difference is +0.5 days with a bootstrap 95 per cent interval of -2.5 to +2.5 days. The pre-named secondary metric agrees: 27 of 55 on the late share, 0.491 (Wilson 0.364 to 0.619), median paired difference +0.0 points (bootstrap -2.5 to +5.0).

Table 1 reports the full pre-specified cut table. The nine full-sample cuts range from 0.491 to 0.564 and every interval contains one half; no cut is statistically distinguishable from chance, and no two cuts are statistically distinguishable from each other. Under the standing rule the abstract quotes the least favourable cut for the null claim, the strongest apparent signal: 0.564 (Wilson 0.433 to 0.686) on the late share against actively filing controls, still indistinguishable from one half. With the minimum detectable effect at 0.685, the honest statement is: the point estimate sits at 0.545, every variant spans one half, and true shares between roughly 0.5 and 0.68 remain unexcluded at 55 events. Within-firm payment deterioration, disclosed under the regime and measured against matched survivors, is not the distress signal the regime's designers might have hoped for.

Table 1. The pre-specified cut table for the deterioration statistic.

| Cut | k/n | Share | Wilson 95 per cent | Exact binomial p |
|---|---:|---:|---|---:|
| Primary, average days to pay | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| Primary, late share | 27/55 | 0.491 | 0.364-0.619 | 1.000 |
| Naive event-date cutoff, average days | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| Naive event-date cutoff, late share | 29/55 | 0.527 | 0.398-0.653 | 0.788 |
| Calendar-demeaned, average days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| Calendar-demeaned, late share | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| Sector-matched events only | 22/43 | 0.512 | 0.368-0.654 | 1.000 |
| Actively filing controls, average days | 30/55 | 0.545 | 0.415-0.670 | 0.590 |
| Actively filing controls, late share | 31/55 | 0.564 | 0.433-0.686 | 0.419 |

### 5.2 Attack 1, filing cessation: the null is not a staleness artefact, and silence is the real signal

The gap anatomy motivates the attack. Across all 69 failed reporters, the gap from the last filing of any kind to the event has median 15.1 months (25th percentile 4.8, 75th percentile 33.5, maximum 71.6), and 38 of 69 (0.551, Wilson 0.434 to 0.662) filed nothing in the 12 months before the event despite the half-yearly duty. Among the 55 eligible firms, the gap from the last valid disclosure has median 11.1 months (percentiles 3.6 and 28.6). The final observed disclosure therefore sits about one to two filing cycles before failure, and any last-report statistic is a statistic about that vantage point.

Three tests ask whether cessation manufactures the null; none rescues the drift signal, and the third turns the attack into the paper's central finding.

First, the naive event-date cutoff. Measuring controls to the event date instead of the failed firm's last filing date makes controls fresher by construction, so if alignment were hiding deterioration this cut would reveal it. It moves the headline to 29 of 55, 0.527 (Wilson 0.398 to 0.653), on both metrics. Alignment is not hiding a signal.

Second, staleness terciles. Splitting the 55 events by the gap from last valid disclosure to event: fresh (up to 5.5 months) 9 of 19, 0.474 (Wilson 0.273 to 0.683); mid (5.5 to 21.1 months) 11 of 18, 0.611 (0.386 to 0.797); stale (21.1 to 53.4 months) 10 of 18, 0.556 (0.337 to 0.754). There is no staleness gradient, and the three terciles are not statistically distinguishable from one half or from each other. The cells are small (the per-tercile minimum detectable effect is a share of about 0.80), so only large fresh-report effects are excluded, but the point estimate in the freshest cell, the firms whose final disclosure lands within one filing cycle of failure, is on the wrong side of one half.

Third, silence as a predictor in its own right. At the event date, 37 of 68 duty-established failed reporters (0.544, Wilson 0.427 to 0.657) were silent, having filed nothing in the prior 365 days. Their matched controls, scored on the same dates, have a mean silence rate of 0.269 (median 0.270; pooled 49,323 of 172,371, 0.286). Under the control rates the expected number of silent failed firms is 18.3; the observed count is 37; zero of 10,000 seeded simulation draws reach 37, one-sided p below 0.0001. The risk ratio is 2.02 and the Newcombe difference +0.258 (+0.140 to +0.371). Silence at the event date is roughly twice as common among failing reporters as among matched survivors. A composite margin, silent at the event or deteriorating beyond the control median, covers 50 of 68 failed reporters (0.735, Wilson 0.620 to 0.826), but that composite mixes a real signal with a chance-level component and is reported for completeness, not as a headline.

The attack outcome, stated as the pre-specification requires: the deterioration null survives every cessation correction the data allow, and the cessation behaviour itself, silence in breach of a half-yearly duty, is the strongest distress signal the register carries.

### 5.3 Attack 2, composition and mandate: the null is not composition, and the mandate changes cannot touch it

Calendar drift is real and the design already nets it out. The panel median late share falls from about 25 to 15 points and the median average days to pay from 35 to 31 between 2018 and 2025, so a raw within-firm change fights a population tide. Recomputing the headline on half-year panel-median demeaned values moves it to 30 of 55, 0.545, on both metrics: nothing.

Sector composition differs exactly as the confound feared, and it still does not produce a drift signal. Construction (SIC section F) accounts for 23.4 per cent of failed reporters with known SIC (11 of 47, Wilson 0.136 to 0.372) against 5.8 per cent of the panel, a fourfold over-representation. But construction events show no within-firm deterioration signal (4 of 10, 0.400, Wilson 0.168 to 0.687), non-construction known-SIC events give 18 of 33, 0.545 (0.380 to 0.702), and restricting to the 43 sector-matched events gives 22 of 43, 0.512 (0.368 to 0.654); the construction and non-construction cells are not statistically distinguishable from each other. The mandate changes cannot reach the events at all: all 55 final pre-event disclosures were filed under Regime-1, so no failed reporter was ever measured under the 2024 or 2025 amendments. Population churn is modest and cohort-matched away: 48 of 55 eligible failed firms have their first valid period end in 2017 or 2018, and controls are matched within 366 days of first valid period end by construction.

Quiet controls are not flattering the comparison. Restricting control sets to firms that themselves filed within 365 days of the event date, which removes possible hidden shrinkage or distress among controls, gives 0.545 on average days and 0.564 on the late share, the least favourable cut in Table 1. Nor is the silence signal marginal-filer composition: restricting both sides to firms with at least four lifetime reports gives a failed silence share of 26 of 54, 0.481 (Wilson 0.354 to 0.611), against a matched-control mean of 0.192, a risk ratio of 2.51 with seeded simulation p below 0.0001. The least favourable silence cut is the primary one (risk ratio 2.02, difference +0.258, interval +0.140 to +0.371), and under the standing rule it is the one quoted throughout.

### 5.4 The distress content of the disclosed metrics is a level trait, not a drift

Why is the drift empty when Stage-0's raw peek (median last-report average days to pay of 40.5 for failed reporters against a panel median of 33) looked like a signal? Because it was a level gap, not a drift. Replacing within-firm changes with levels on the identical matched sets, a post-attack decomposition that is exploratory relative to the frozen headline, gives Table 2.

Table 2. Levels on the identical matched sets (exploratory decomposition).

| Level measure | k/n | Share above control median | Wilson 95 per cent | Failed median | Control median |
|---|---:|---:|---|---:|---:|
| Final average days to pay | 36/55 | 0.655 | 0.523-0.766 | 41.0 | 35.0 |
| Baseline average days to pay | 35/55 | 0.636 | 0.504-0.751 | 43.0 | 36.0 |
| Final late share | 40/55 | 0.727 | 0.598-0.827 | 40.0 | 20.0 |
| Baseline late share | 36/55 | 0.655 | 0.523-0.766 | 37.5 | 26.0 |

Failed reporters pay later than their matched survivors throughout their disclosure history, not just at the end: they enter the record already stretched (baseline late share median 37.5 against 26.0 for controls) and leave it stretched (final late share median 40.0 against 20.0, twice the control level, placement 0.727 with a Wilson lower bound of 0.598, the one interval in this paper clear of one half). The final and baseline level shares are not statistically distinguishable from each other. The within-firm drift statistic is a null because the deterioration largely predates the first disclosure: the level discriminates, the change does not. Because this decomposition is post-attack, it enters the full-window replication as a named hypothesis and is kept out of the abstract's claims beyond its descriptive statement.

### 5.5 Failing reporters do not fade out through nil returns

The regime provides a low-cost way to remain compliant while winding down activity: the nil return, filed when no payments were made in the period. Failing reporters do not use it. The last pre-event filed report is a nil return for 0 of 55 eligible failed reporters (Wilson upper bound 0.065) against a matched-control rate of 0.011 at the same cutoff; the two rates are statistically indistinguishable, and both are near zero. Exit from the disclosure record ahead of failure is abrupt silence, not a taper through no-payments returns, which is consistent with silence rather than reported values carrying the signal.

### 5.6 Autopsies: ISG and Buckingham replay the panel; Carillion is absent by construction

Carillion, the collapse that motivates the regime, has 0 reports in the export, verified by string scan of the raw file: it failed in January 2018 before its first report under the regime fell due. Carillion motivates the regime; it cannot appear in the sample. ISG and Buckingham Group motivate the paper, and Table 3 reports their disclosed paths. A linkage nuance for the replication: the ISG administration is one multi-company Gazette notice from which the extraction takes a single company number, so only ISG Fit Out and Buckingham Group Contracting sit in the 69-event set; the other five ISG entities are autopsy exhibits here, not linked events.

Table 3. Disclosed paths of the named autopsies (baseline is the mean of the first two valid disclosures; final is the last).

| Entity | Reports | Span | Average days, baseline to final | Late share, baseline to final |
|---|---:|---|---|---|
| ISG Construction (00450103) | 13 | 2018-06 to 2024-06 | 41 to 17 | 43 to 21 |
| ISG Retail (02721627) | 13 | 2018-06 to 2024-06 | 36 to 33 | 42 to 51 |
| ISG Interior Services Group UK (02989004) | 13 | 2018-06 to 2024-06 | 32 to 10 | 44 to 50 |
| ISG Central Services (02997684) | 9 | 2020-06 to 2024-06 | 31 to 35 | 26 to 52 |
| ISG Fit Out (06954059, Gazette-linked) | 13 | 2018-06 to 2024-06 | 41 to 33 | 35 to 48 |
| ISG Engineering Services (10289327) | 11 | 2019-06 to 2024-06 | 31 to 36 | 24 to 49 |
| Buckingham Group Contracting (02181671, Gazette-linked) | 11 | 2018-06 to 2023-06 | 44 to 39 | 20 to 14 |

The ISG group's late share rises into the September 2024 administration in five of six entities, to 48 to 52 per cent of invoices paid outside agreed terms, while its average days to pay falls in three of them (Interior Services to 10 days, Construction to 17): the two disclosed metrics move in opposite directions inside one failing group, which is one concrete reason a single-metric drift statistic carries so little. All six ISG entities filed their final report for the period to June 2024 and failed within months, so the group is a fresh-filing failure. Buckingham is the other mode: improving on both metrics into its final report (late share 20 to 14) and then falling silent 14 months before its September 2023 administration. The two named autopsies span exactly the two channels the panel analysis found: levels and mixed drift while filing, then silence.

## 6 Discussion

### 6.1 Why disclosed drift carries so little

Four mechanisms, all visible in the data, explain the null. First, left truncation of the distress path: failed reporters enter the record already stretched (baseline late share 37.5 against 26.0), so the deterioration a drift statistic hunts for largely predates the first disclosure. A firm's payment behaviour appears to be a chronic trait by the time it is large enough to owe the duty. Second, the vantage point: the final observed disclosure sits a median of 11.1 months before the event among eligible firms, one to two filing cycles out, and the staleness terciles show no signal even in the freshest cell. Third, metric divergence: within the failing ISG group the late share rose while average days to pay fell in half the entities, so opposite-signed movements cancel in any single-metric drift measure. Fourth, the regime itself: if mandatory disclosure compressed late payment, most strongly among the worst payers [4], then the disclosed margin is the margin firms manage, and an effective regime is precisely one that leaves little residual drift signal in what firms choose to keep reporting. The null is therefore not evidence that the regime measures nothing; it is evidence about which margin of the regime measures distress.

### 6.2 Silence as an enforceable signal

The margin that does measure distress is compliance. Silence in breach of a half-yearly duty doubles in frequency among failing reporters (risk ratio 2.02; 2.51 among established filers), is observable in real time from the same public service at a median filing lag of 29 days, and requires no modelling to compute: the register of who has stopped filing is a by-product of the register itself. Two policy readings follow. For the regime's stewards, enforcement of the filing duty and distress surveillance are the same activity; the government's statutory review discusses compliance as an end in itself [2], but non-filing is also information, and the 38 of 69 failed reporters silent for over a year before their events were, in each case, visibly non-compliant well before the Gazette notice. For creditors and credit bureaus, a screening rule this cheap belongs beside, not behind, the disclosed numbers: the disclosed levels separate failed from surviving reporters (final late share 40 against 20), but the act of going silent separates them at least as sharply and updates faster. The caveat is equally plain: duty thresholds are unobservable here, so a silent reporter may have legitimately left scope through shrinkage or restructuring, and silence is an observable screening signal, not proven non-compliance. The at-least-four-reports cut (risk ratio 2.51) shows the gap is not carried by marginal one-time filers, but separating shrinkage from evasion needs the accounts-based threshold arm described below.

### 6.3 The systemic reading

Trade credit propagates failure: creditor bankruptcy risk rises in losses incurred on failed debtors [7], and late payment tightens the financing of the SMEs at the receiving end [10, 3]. A payment-practices register was always a candidate input for supplier-side exposure monitoring, the trade-credit-at-risk framing. The measurement result here disciplines that ambition: an exposure series built on disclosed drift would track nothing, one built on disclosed levels would track a real but chronic trait, and the dynamic early-warning content sits in the filing margin. Any systemic use of this register should treat cessation of reporting by a large buyer as the event to monitor.

### 6.4 Limitations

The event record is a deliberately bounded lower bound: 69 events, with every interval in this paper sized to 55 to 69 and the minimum detectable effects stated as the honest content of the nulls. Control contamination works against us: survivors are defined by absence from the bounded Gazette record, so the control pool contains firms that failed before 2022, after 2024-12, or by CVL outside 2023; this attenuates every failed-versus-control contrast, meaning the silence and level signals are if anything understated, while the deterioration null could in principle also be attenuation, which is exactly what the MDE bounds and the replication are for. The silence comparison is prevalence at event dates under matched sampling, not a hazard model, because control silence cannot be followed to an outcome inside the bounded window. Event dates are Gazette publication dates and lag the underlying appointments. Sector is missing for 22 of 69 failed reporters, whose events are cohort-matched only, with the sector-matched-only cut reported in Table 1. The design supports no causal claim about payment behaviour, no incremental-signal-over-financials claim, and no gaming or bunching claims; the bunching substrate exists in the data (heavy round-number mass in standard terms against near-continuous realised behaviour) but that analysis has not been run.

### 6.5 The replication agenda

Three named extensions, in order. First, the full 2017 to 2026 Gazette pull: the register-status corroboration (237 reporters in insolvency-adjacent status plus 532 dissolved) says the full event record is several times the bounded one, which would move the drift question from a bounded null towards a decisive answer and unlock the survival machinery the prevalence design cannot support. Second, two hypotheses named here go into that replication pre-registered: the level effect (final late share placement 0.727) and the silence hazard. Third, the accounts arm: iXBRL financial covariates for failed reporters permit the incremental-signal question (does the register add anything beyond financials?) and the threshold test that separates legitimate scope exit from evasive silence.

## 7 Conclusion

The UK's payment-practices regime was born from a failure, Carillion, whose stretched payables were visible too late. Linking the regime's full disclosure census to the official insolvency record shows that the disclosure would not have flagged its own reporters' failures the way its designers might have hoped: the pre-named within-firm deterioration statistic is 0.545 (Wilson 0.415 to 0.670) against a null of one half, survives nine robustness cuts spanning 0.491 to 0.564, and its least favourable cut is still indistinguishable from chance, with a minimum detectable effect of 0.685 at 55 events. What the register does publish, loudly, is silence: failing reporters are twice as likely to have stopped filing by their event date (0.544 against 0.269, risk ratio 2.02, p below 0.0001), they never taper through nil returns (0 of 55), and exploratory decomposition shows the disclosed numbers discriminate in levels (final late share 40 against 20, placement 0.727), not changes. A mandated disclosure's information content is not confined to what it mandates firms to say; here, the most distress-informative thing a large firm does with its payment-practices duty is fail to perform it.

## Data and code availability

The payment-practices export was downloaded anonymously on 2026-07-20 (111,286 reports, 98,940,224 bytes, sha256 recorded in the data manifest) under the Open Government Licence v3.0. Insolvency notices are from The Gazette's public feeds (bounded windows: winding-up orders and administrations 2022-01 to 2024-12, CVLs 2023), and the register snapshot is dated 2026-07-01. No registration wall was crossed for any source. The pipeline is deterministic (SEED=0 throughout) and re-runs end to end in about 4.5 minutes.

## References

[1] The Reporting on Payment Practices and Performance Regulations 2017, SI 2017/395, and the parallel Limited Liability Partnerships (Reporting on Payment Practices and Performance) Regulations 2017, SI 2017/425.

[2] Department for Business and Trade (2023-24), Reporting on Payment Practices and Performance Regulations: statutory review and impact assessment; and the Reporting on Payment Practices and Performance (Amendment) Regulations 2024, in force 5 April 2024.

[3] Grewal, J., Mohan, A. and Pérez-Cavazos, G. (2024), Payment Practices Transparency and Customer-Supplier Dynamics, Journal of Accounting Research 62(2), 635-674. doi 10.1111/1475-679X.12521.

[4] Chuk, E., Lourie, B. and Yoo, I.S. (2026), The Check Is in the Mail: Can Disclosure Reduce Late Payments to Suppliers?, Management Science 72(6), 5027-5047. doi 10.1287/mnsc.2024.06586.

[5] Flynn, A. and Li, Q. (2023), Determinants of supplier payment times before and during the pandemic: Empirical evidence from UK firms, Journal of Purchasing and Supply Management 29(4), 100850. doi 10.1016/j.pursup.2023.100850.

[6] Clatworthy, M.A. and Peel, M.J. (2016), The timeliness of UK private company financial reporting: Regulatory and economic influences, British Accounting Review 48(3), 297-315.

[7] Jacobson, T. and von Schedvin, E. (2015), Trade Credit and the Propagation of Corporate Failure: An Empirical Analysis, Econometrica 83(4), 1315-1371. doi 10.3982/ECTA12148.

[8] Barrot, J.-N. (2016), Trade Credit and Industry Dynamics: Evidence from Trucking Firms, Journal of Finance 71(5), 1975-2016. doi 10.1111/jofi.12371.

[9] Breza, E. and Liberman, A. (2017), Financial Contracting and Organizational Form: Evidence from the Regulation of Trade Credit, Journal of Finance 72(1), 291-324. doi 10.1111/jofi.12439.

[10] Kaya, O. (2024), The impact of late payments on SMEs' access to finance: Evidence from credit rationing and loan terms, Economic Modelling 141, 106896.

[11] Hirshleifer, D., Li, Y., Lourie, B. and Ruchti, T. (2019), Do Trade Creditors Possess Private Information? Stock Returns Evidence, NBER Working Paper 25553.
