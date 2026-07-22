# Complained Out of Existence: Ombudsman Data, Redress Shocks and Lender Exit in UK Consumer Credit

Target journal: Journal of Banking and Finance
Manuscript type: Research article
Status: G3 draft built from the audited G2 results; three-referee red team pending

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Between 2018 and 2025 the United Kingdom's high-cost consumer credit sector was dismantled by an unusual mechanism: waves of affordability complaints, ombudsman awards and redress liabilities, rather than credit losses or funding shocks. This paper provides the first firm-level econometric use of the two public registers that measured that pressure, the Financial Conduct Authority's firm-specific complaints returns (2,647 firm-period rows, 315 firms, 2016 H1 to 2025 H2) and the Financial Ombudsman Service's business-specific series, and asks how much advance information they carried about verified lender exit. On a pooled discrete-time hazard with 12 verified exits, one within-period standard deviation of log exposure-adjusted complaints intensity multiplies the odds of exit by 6.50 (95 per cent confidence interval 2.69 to 15.69; permutation p below 0.0005), and an exiting lender outranks a same-period survivor with probability 0.846. Under the least favourable pre-specified robustness cut, measuring complaints four returns earlier, roughly two to three years before public failure, the odds ratio falls to 3.12 and the ranking probability to 0.757, still above the design's minimum detectable hazard ratio of 2.25 and outside the permutation null. Dying lenders also fought their complaints: they upheld 25.5 per cent of the complaints they closed against 41.6 per cent for the surviving market, while the ombudsman upheld a median 56.9 per cent of cases against them versus 36.1 per cent elsewhere. A naive hazard on disappearance from the published sheet inverts the gradient (odds ratio 0.605), a publication-threshold artefact with direct lessons for users of these registers. All estimates are framed as measurement of a public signal's information content, not as causal effects of complaints.

## 1 Introduction

The United Kingdom ran a decade-long natural experiment that the empirical banking literature has not yet processed. Between 2018 and 2025 an entire consumer-credit segment was extinguished: Wonga entered administration in 2018; CashEuroNet (QuickQuid), Instant Cash Loans (the Money Shop and Payday UK) and CURO Transatlantic (WageDayAdvance) failed in 2019; Elevate Credit International (Sunny) and MYJAR in 2020; Provident Personal Credit closed its home-collected credit division in 2021; Active Securities (247Moneybox) ceased in 2022; Amigo, Morses Club and Oakam wound down in 2023; and Bamboo followed in 2025. Contemporary accounts of these failures point not to credit losses or funding shocks but to a distinctive conduct mechanism: affordability complaints, escalated to the Financial Ombudsman Service (FOS), generating redress liabilities that the firms' balance sheets could not absorb. Williams [1] narrates exactly this mechanism for the payday sector, arguing that ombudsman affordability complaints and unpayable redress, not payday-specific price rules, killed the firms. That account has, until now, remained a narrative: no firm-level econometric evidence exists on whether the publicly published complaints record actually carried advance information about which lenders would die.

The question is not antiquarian. The same machine is now running at far larger scale. The Financial Conduct Authority's (FCA) motor-finance consumer redress scheme, finalised in policy statement PS26/3 in March 2026 [2], industrialises complaint-driven redress across a market orders of magnitude larger than payday lending, and the Consumer Duty in force since July 2023 has shifted the complaint-generation regime for every retail financial firm. Whether public complaints data can identify, years in advance, the firms most exposed to a redress-driven failure is a live supervisory question, and the high-cost credit die-off is the only completed episode on which it can be answered.

Two public registers measured the pressure as it built. The FCA publishes half-yearly firm-specific complaints returns, with a dedicated Consumer Credit sheet from 2016 H1 carrying firm name, complaints received and closed, and the share the firm itself upheld. The FOS publishes half-yearly business-specific complaints data from 2009 H1, carrying new case volumes by product group and the share the ombudsman upheld against the business. To our knowledge no published or working paper uses either series econometrically at all. The nearest literature is American and uses the Consumer Financial Protection Bureau (CFPB) complaints database: Begley and Purnanandam [3] use complaints as an area-level service-quality measure; Jou, Kleymenova, Passalacqua, Sandor and Vijayaraghavan [4] show complaint disclosure triggers uninsured deposit outflows; Dou, Hung, She and Wang [5] show rival banks adjust mortgage approvals in complained-about markets. None of these reaches the firm-survival margin. On the UK side, Gathergood, Guttman-Kenney and Hunt [6] establish the borrower-side harms of payday lending on near-universe loan data, and Tracey and Sowerbutts [7] study UK misconduct provisions as capital shocks, but for systemic banks that survive; the exit margin of the nonbank consumer-credit sector is untouched.

This paper measures the information content of the UK complaints record for verified lender exit. The unit is a firm reporting period on the FCA Consumer Credit sheet, 2,647 rows on 315 firms over 20 half-yearly periods from 2016 H1 to 2025 H2, with every complaint volume converted to a six-month-equivalent intensity using the row's own reporting-window length. Exit is defined verifiably: a fixed roster of 13 named lender failures dated at year granularity from public record (administration and liquidation filings, Gazette notices, schemes of arrangement, announced wind-downs and authorisation lapses), of which 12 appear on the Consumer Credit sheet and are usable as events. The abstract-carrying statistic was named before the robustness attacks were run: the odds ratio for verified exit per one within-period standard deviation of log exposure-adjusted complaints intensity, from a pooled discrete-time logistic hazard with the event attached to the firm's last return ending strictly before the exit year, firm-clustered standard errors, and a within-period label-permutation null as the primary inference.

Four results follow. First, the headline: the odds ratio is 6.50 (firm-clustered Wald 95 per cent interval 2.69 to 15.69, $p = 3.1 \times 10^{-5}$; no draw of a 2,000-draw permutation null reaches the observed coefficient), the within-period probability that an exiting lender outranks a same-period survivor on complaints intensity is 0.846, and nine of the twelve exiting lenders sat in the top complaints-intensity quintile of their event period against a 20 per cent base rate. Second, the signal survives its pre-specified reverse-causality attack at declining strength: stepping the covariate back four returns, roughly two to three years before the public failure, the odds ratio halves to 3.12 and the ranking probability falls to 0.757, both still above the design's minimum detectable hazard ratio of 2.25 and outside the permutation null. The signal peaks one return before the final pre-exit-year return, so it is not manufactured by a terminal observation. Third, the exiting lenders display a diagnostic uphold divergence: in their last three pre-exit returns they upheld 25.5 per cent of complaints they closed against 41.6 per cent for the surviving market, while the ombudsman upheld a median 56.9 per cent of cases against them versus 36.1 per cent elsewhere. The firm rejecting complaints that the ombudsman then upholds is a quality-adjusted signature no volume metric carries. Fourth, a methodological result that disciplines all future use of these registers: the naive hazard that treats disappearance from the published sheet as exit produces an inverted gradient, odds ratio 0.605 per standard deviation ($p = 1.1 \times 10^{-9}$), because disappearance is dominated by publication-threshold churn among small books. Verified exit labels are not a refinement here; they are the difference between a result and its inversion.

Throughout, the claim is measurement, not causation. Complaints are endogenous to firm scale, product mix and the firm's own conduct; a firm already dying generates complaints. The design confronts this directly rather than assuming it away: the timing ladder, the exclusion of all post-onset observations, the separation of the claims-management PPI channel, and the scale-versus-surge decomposition are reported as pre-specified attacks with their outcomes, and the language of the paper is calibrated to the attack that weakened the estimate most. What survives is a statement about predictive information in a public disclosure, which is precisely the object a supervisor or disclosure designer needs measured.

The remainder of the paper proceeds as follows. Section 2 positions the contribution. Section 3 describes the two registers, the exit roster and the measured limits of the data. Section 4 sets out the estimator, the inference and the pre-specified attacks. Section 5 reports results. Section 6 discusses interpretation, disclosure design and policy relevance. Section 7 concludes.

## 2 Related work and position

Three strands of literature approach this paper's question without reaching it.

The first strand uses the CFPB consumer complaints database, the closest analogue to the UK registers. Begley and Purnanandam [3] treat complaints as an area-level measure of financial service quality and show quality is worse in poor and minority areas; the unit is geography and the outcome is quality, not firm survival. Jou et al. [4] provide the nearest firm-level financial consequence: CFPB complaint disclosure triggers uninsured deposit outflows and deposit-rate responses at US banks, a market-discipline result. Dou et al. [5] show complaint disclosure causes rival banks to adjust mortgage approvals in complained-about markets, the reputational spillover channel of publication. All three concern US banks; the outcomes are quality, deposits and peer lending; none involves an exit or failure margin, and none has a quality-adjusted uphold signal, because the CFPB publishes no adjudication rate comparable to the FOS uphold rate. In the older marketing-finance literature, Luo [8] shows airline complaint volumes predict negative idiosyncratic stock returns, establishing that complaints carry forward-looking firm-value information, but in a listed-firm returns setting far from lender exit.

The second strand is the UK high-cost credit literature. Gathergood, Guttman-Kenney and Hunt [6] use a regression discontinuity on near-universe payday loan data to show payday loans raise borrower defaults and distress; the same market, but the borrower margin, with firm exit and complaints data untouched. Rowlingson, Appleyard and Gardner [9] give the social-policy account of payday regulation and the sector's contraction, a regulatory narrative without firm-level empirics. Williams [1] is the closest thesis overlap in existence: a policy-legal chapter arguing that FOS affordability complaints and unpayable redress, not payday-specific rules, caused the payday failures. The chapter has no firm-level data, no panel, no hazard model and no quantification. The delta of the present paper is that it measures what Williams asserts, and finds the assertion survives measurement only in a qualified form: the complaints record identifies the redress-driven failures years ahead, but not the quiet small deaths, and the lead halves as the horizon lengthens.

The third strand treats misconduct costs as shocks to bank balance sheets. Tracey and Sowerbutts [7] study UK PPI-era redress provisions as capital shocks to large banks and find banks rebalance toward lending; the redress-cost-as-solvency-shock idea in the UK, but for systemic banks that survive, using provisions rather than complaints data, with no exit margin and no nonbank consumer credit.

Against these neighbours the contribution has four planks. First, this is the first firm-level econometric use of the FCA firm-specific complaints returns and the FOS business-specific series at all, in any design, with exit as the outcome; the US literature measures quality, deposit discipline and peer spillovers, never survival. Second, it is the first quantification of the redress-driven die-off mechanism that the UK policy literature could only narrate: a verified-exit hazard with a timing ladder, the firm-versus-ombudsman uphold divergence as a quality-adjusted signal, and explicit measurement of the wind-down complaint surges that the design excludes. Third, it contributes a methodological result with standalone value: the demonstration that the naive panel-disappearance proxy inverts the sign of the complaints-exit gradient, which disciplines any future user of publication-thresholded conduct registers. Fourth, it carries live policy relevance: the motor-finance redress scheme [2] and the Consumer Duty run the same complaint-redress machine at much larger scale, and no academic work yet measures it. Because the mechanism claim itself is in the air, asserted by Williams [1] and by parliamentary and ombudsman commentary, the contribution is deliberately pitched as measurement and predictive content, not as discovery of the mechanism.

## 3 Data

### 3.1 FCA firm-specific complaints returns

The FCA publishes half-yearly workbooks of firm-specific complaints data. Twenty-seven workbooks spanning 2012 H2 to 2025 H2 were downloaded directly from the FCA website (open access, no registration; byte counts and SHA-256 hashes in the data manifest). A dedicated Consumer Credit reporting sheet appears in 20 of them, 2016 H1 to 2025 H2, carrying firm name, group, complaints received, complaints closed and the percentage the firm upheld. This sheet is the analysis panel: 2,668 raw firm-period rows, of which 21 same-firm-same-period rows are aggregated, giving 2,647 rows on 315 distinct firms over 20 periods.

The reporting unit is a firm reporting period, not a clean calendar half-year. Firms file on their own accounting windows and some report annually: 94 rows are twelve-month returns and 26 cover other non-six-month lengths. Every row carries its own reporting-window length, with 2,506 windows parsing directly from the published window fields, 141 recovered from the frequency label, and none falling back to a default. All volumes are converted to a six-month-equivalent intensity before use. This adjustment is not cosmetic: the largest single observation in the record, the 180,239-complaint return of Instant Cash Loans, sits on a twelve-month window and is not comparable to half-yearly reporters without it.

The firm-reported uphold rate requires harmonisation across vintages, because the column layout changes: 2,104 rows publish the rate as a fraction, and 525 rows in the count-form vintages (2021 H2, 2022 H1, 2022 H2 and 2023 H2) are derived as upheld counts over closed complaints. In total 2,627 of 2,647 rows carry a harmonised rate and zero harmonised values fall outside the unit interval. The FCA also publishes a contextualised complaints metric per 1,000 accounts for main-return product groups; it joins to 585 rows (22.1 per cent of the panel, 67 firms) and its coverage turns out to be a finding in its own right (Section 5.3).

Publication is threshold-selected: firms appear on the published sheet only above the FCA's 500-complaint main-return threshold. The risk set is therefore the named, larger-complaint universe, and every claim in this paper is scoped to lenders large enough to be named there.

### 3.2 FOS business-specific complaints data

The FOS publishes half-yearly business-specific complaints data naming every business with at least 30 new and 30 resolved cases in the half-year. Thirty-two workbooks spanning 2009 H1 to 2025 H1 were downloaded (2024 H2 is missing at source, returning HTTP 404 to open clients; no bypass was attempted, and the FCA series covers that half-year). Stage-0 profiling counted 7,320 business-half-year rows across 697 named businesses; after name normalisation and aggregation the pipeline retains 6,696 business-period rows on 696 businesses, of which 2,651 carry the ombudsman's Banking and Credit uphold rate. Each row gives total new cases, a product-group split including Banking and Credit, and the percentage of resolved cases the ombudsman upheld against the business, the quality-adjusted redress signal that distinguishes the UK registers from the CFPB database.

Neither register publishes a firm reference number, so the FOS-to-FCA link is a name join. Measured across all overlapping periods the exact-normalised match rate runs from 55 to 84 per cent with a median of 61 per cent. The join attaches ombudsman Banking and Credit new cases to 1,432 rows of the FCA panel and the ombudsman uphold rate to 1,246 rows. Importantly, the findings that use FOS data for the exiting lenders (Sections 5.2 and 5.5) use roster aliases directly rather than the generic name join, so join loss affects the market comparators, not the exiter measurements.

### 3.3 The verified exit roster

An exit event is one of 13 named lender failures fixed in the Stage-0 roster before any estimation, each a matter of public record dated at year granularity: administration or liquidation filings at Companies House and Gazette notices (Wonga 2018; CashEuroNet 2019; CURO Transatlantic 2019; Instant Cash Loans 2019, a company voluntary arrangement and wind-down; Elevate Credit International 2020; MYJAR 2020; Morses Club 2023), scheme of arrangement and closure of the home-collected credit division (Provident Personal Credit 2021; Greenwood Personal Credit 2021), announced managed wind-down (Amigo 2023), and cessation or authorisation lapse (Active Securities 2022; Oakam 2023; Bamboo 2025). Greenwood never appears on the FCA Consumer Credit sheet, so 12 of the 13 are usable events. Table 1 lists the usable roster with each firm's event return, defined as its last return ending strictly before the exit year.

Table 1. The verified exit roster and event returns. Intensity is the six-month-equivalent complaints volume on the event return; the percentile is within the event return's period. The Oakam event return is a twelve-month window converted to six-month-equivalent intensity. Greenwood Personal Credit (exit 2021) is excluded because it never appears on the FCA Consumer Credit sheet.

| Lender | Exit year | Event return | Intensity (6m equivalent) | Within-period percentile | Firm-reported uphold rate (per cent) |
|---|---:|---|---:|---:|---:|
| Wonga (WDFC UK / Wonga.com) | 2018 | 2017 H2 | 19,176 | 0.962 | 39.4 |
| CashEuroNet UK (QuickQuid / Pounds to Pocket) | 2019 | 2018 H2 | 16,661 | 0.950 | 18.1 |
| Instant Cash Loans (Money Shop / Payday UK) | 2019 | 2018 H2 | 45,396 | 1.000 | 9.4 |
| CURO Transatlantic (WageDayAdvance) | 2019 | 2018 H2 | 16,345 | 0.942 | 18.4 |
| Elevate Credit International (Sunny) | 2020 | 2019 H2 | 10,753 | 0.935 | 9.3 |
| MYJAR | 2020 | 2019 H2 | 6,825 | 0.896 | 19.4 |
| Provident Personal Credit (home credit) | 2021 | 2020 H2 | 41,060 | 0.993 | 43.9 |
| Active Securities (247Moneybox) | 2022 | 2020 H1 | 8,154 | 0.905 | 51.2 |
| Amigo Loans (guarantor) | 2023 | 2022 H2 | 2,360 | 0.768 | 9.1 |
| Morses Club (home collected credit) | 2023 | 2022 H2 | 11,729 | 0.971 | 63.9 |
| Oakam | 2023 | 2021 H1 | 540.5 | 0.352 | 54.1 |
| Bamboo (near-prime) | 2025 | 2024 H2 | 1,106 | 0.490 | 11.7 |

Half-year-precise exit dating would require the FCA Financial Services Register layer, which remains a user-side unblock; this paper therefore uses year granularity only and always measures complaints on returns whose reporting window ends strictly before the exit year. That is the conservative direction for the reverse-causality attack: no complaint measured for the event can postdate the onset of the exit year.

Disappearance from the published panel is deliberately not the exit definition. Stage-0 profiling measured 102 of 315 firms (32.4 per cent) disappearing from and later reappearing in the published sheet, so the disappearance proxy is contaminated by publication-threshold churn. It enters the paper only as a separately labelled proxy arm whose behaviour is itself a finding (Section 5.4).

### 3.4 Scope and measured limits

Four limits are measured rather than assumed and are carried through the analysis. First, the covariate is complaints to the firm as reported by the firm on its own regulatory return; the count-form uphold vintages are harmonised with closed complaints as denominators, and residual window staggering (start months differ across firms) is not adjusted beyond window length. Second, the risk set is threshold-selected, so quiet small failures below the publication threshold are invisible by construction, and the two smallest roster exits (Oakam and Bamboo) show what that means for the flag's reach. Third, never-exiting control firms may contain unverified true exits among the 165 proxy disappearances; any such contamination attenuates every reported gradient toward zero, so the estimates are conservative in that direction. Fourth, the FOS 2024 H2 workbook is missing at source; the FCA series covers the half-year, so no window is lost from the panel.

The full pipeline is deterministic with a fixed seed; the only stochastic element is the seeded permutation generator, and all four machine-readable output files reproduce byte-identically across consecutive runs.

## 4 Method

### 4.1 Covariate construction

Let $C_{it}$ be complaints received by firm $i$ on return $t$ and $m_{it}$ the return's reporting-window length in months. The six-month-equivalent intensity is

$$c_{it} = \frac{6\,C_{it}}{m_{it}},$$

and the covariate is the within-period standardised log intensity

$$z_{it} = \frac{\log(1 + c_{it}) - \bar{x}_t}{s_t}, \qquad x_{it} = \log(1 + c_{it}),$$

where $\bar{x}_t$ and $s_t$ are the mean and standard deviation of $x_{it}$ across all firms reporting in period $t$. Within-period standardisation removes the market-wide complaint cycle (including the PPI era and the motor-finance wave) by construction, so $z_{it}$ measures a firm's position in its own period's cross-section.

### 4.2 Event definition and estimator

Let $\tau_i$ denote the last return of roster firm $i$ ending strictly before its public exit year. The event indicator is $E_{it} = 1$ if $t = \tau_i$ and 0 otherwise; all returns of roster firms after $\tau_i$ (13 post-onset rows) are excluded from the risk set, because they are observations of firms already publicly dying. The risk set is 2,634 firm-period rows on 314 firms with 12 events, a positive class rate of 0.46 per cent (Wilson 95 per cent interval 0.26 to 0.79 per cent).

The estimator is a pooled discrete-time logistic hazard,

$$\Pr(E_{it} = 1 \mid z_{it}) = \Lambda(\alpha + \beta z_{it}), \qquad \Lambda(u) = \frac{1}{1 + e^{-u}},$$

and the abstract-carrying statistic is the odds ratio per one within-period standard deviation, $\mathrm{OR} = e^{\hat\beta}$, with standard errors clustered by firm.

### 4.3 Inference and class-conditional evaluation

With 12 events, Wald inference leans on asymptotics, so the primary inference is a within-period label-permutation null: event labels are permuted across firms within each period, 2,000 seeded draws, and the two-sided permutation p-value is reported alongside the Wald p. No separation occurred in any fit: the largest event covariate value is $z = 1.83$, 26 panel rows exceed it, and the panel maximum is $z = 2.68$; no Firth correction was needed.

Because exits are the minority class, evaluation is class-conditional. The companion statistics named alongside the odds ratio, before any attack was run, are the within-period exiter-versus-survivor rank probability

$$\widehat{\mathrm{AUC}} = \frac{1}{|\mathcal{P}|} \sum_{(i,j) \in \mathcal{P}} \left( \mathbf{1}\{ z_i > z_j \} + \tfrac{1}{2}\, \mathbf{1}\{ z_i = z_j \} \right),$$

where $\mathcal{P}$ is the set of same-period pairs of one exiting and one surviving firm, with its own permutation null; and the concentration of exits in the top within-period intensity quintile and decile, each with a Wilson interval against its base rate.

Every null or marginal result is reported with its minimum detectable effect. By Schoenfeld's formula for a standardised covariate at two-sided $\alpha = 0.05$ and 80 per cent power with $D$ events,

$$\mathrm{HR}_{\min} = \exp\!\left( \frac{z_{1-\alpha/2} + z_{\mathrm{power}}}{\sqrt{D}} \right),$$

which gives 2.25 at the 12 verified events. Effects weaker than that are invisible to this design and are never claimed absent.

### 4.4 Pre-specified attacks

The headline statistic was named and computed before two attacks, fixed in the analysis plan, were run against it.

Attack 1, reverse causality and wind-down mechanics. A firm already dying generates complaints: redress campaigns and claims-management activity chase distressed lenders, so the terminal return could carry the signal spuriously. The attack steps the covariate back $h$ returns before the event return, $z_{i,\tau_i - h}$ for $h = 0, \dots, 4$, in a case-control comparison against all rows of never-exiting firms, and requires the signal to survive at horizons that predate any public distress. Post-onset rows are separately measured (not merely dropped silently), and the claims-management PPI channel is tested directly using the FOS product split. The companion uphold-rate signal is run up the same ladder.

Attack 2, denominator and size. Raw complaint counts track book size. The attack re-examines the headline against the FCA's own contextualised per-1,000-accounts metric where it exists; decomposes the covariate into a persistent scale component (the mean of the firm's prior within-period z-scores) and a surge component (the current deviation from it), requiring at least two prior returns,

$$\mathrm{scale}_{it} = \frac{1}{|\{s < t\}|} \sum_{s < t} z_{is}, \qquad \mathrm{surge}_{it} = z_{it} - \mathrm{scale}_{it};$$

and re-runs the ranking comparison restricted to same-period firms in the top half of the intensity distribution, where a pure size story would leave the exiters indistinguishable.

The outcome of each attack, on criteria coded before the run, is reported prominently in Section 5, and the paper's language is calibrated to the least favourable surviving cut.

## 5 Results

### 5.1 The headline: complaints intensity leads verified exit

On the risk set of 2,634 firm-period rows and 12 events, the odds ratio for verified exit per one within-period standard deviation of log exposure-adjusted complaints intensity is 6.50 (firm-clustered Wald 95 per cent interval 2.69 to 15.69, $p = 3.1 \times 10^{-5}$). The permutation null places the observed coefficient far outside its support: no draw of 2,000 reaches it (permutation p below 0.0005), the null 95th percentile of the absolute coefficient is 0.58 and the null maximum 1.12, against an observed 1.87.

The class-conditional companions agree. The within-period probability that an exiting lender outranks a same-period survivor on intensity is 0.846 over 1,698 exiter-survivor pairs (permutation p below 0.0005; null median 0.502, 95th percentile 0.640, maximum 0.769). Nine of twelve exiting lenders sat in the top complaints-intensity quintile of their event period, 75.0 per cent against a 20 per cent base rate (Wilson interval 46.8 to 91.1 per cent), and eight of twelve in the top decile, 66.7 per cent against a 10 per cent base (Wilson 39.1 to 86.2 per cent). The minimum detectable hazard ratio at 12 events is 2.25, and the headline and every robustness cut below stay above it.

The three exits the flag misses at the event period delimit its scope. Amigo sat at percentile 0.768, measured in 2022 H2 after its lending pause had already shrunk complaint flow; Oakam at 0.352 and Bamboo at 0.490 are small lenders that faded without a complaints wave. Complaints intensity finds the redress-driven failures; it has no purchase on quiet deaths below the complaints-wave regime, and every claim in this paper is scoped accordingly.

### 5.2 Attack 1: reverse causality and wind-down mechanics. Outcome: survives, at declining strength

Table 2 reports the timing ladder. At each horizon $h$ the covariate is measured $h$ returns before the event return, against all rows of never-exiting firms.

Table 2. The timing ladder. OR is the odds ratio per within-period standard deviation of log intensity; AUC is the within-period exiter-versus-survivor rank probability; mean percentile is the exiters' mean within-period intensity percentile at that horizon. The h = 0 case-control convention differs from the headline risk set only in dropping exiters' earlier rows as controls, which moves the estimate from 6.50 to 6.61; the difference is one of convention, not evidence.

| h | Events | OR per sd | Wald p | AUC | AUC permutation p | Mean percentile |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 12 | 6.61 | 2.5e-05 | 0.846 | <0.001 | 0.847 |
| 1 | 12 | 7.91 | 1.1e-06 | 0.862 | <0.001 | 0.861 |
| 2 | 12 | 5.43 | 1.8e-07 | 0.850 | <0.001 | 0.841 |
| 3 | 11 | 4.94 | 2.9e-06 | 0.833 | <0.001 | 0.821 |
| 4 | 11 | 3.12 | 4.5e-04 | 0.757 | 0.003 | 0.742 |

Three features matter. First, the signal peaks one return before the final pre-exit-year return: the odds ratio is 7.91 at $h = 1$ against 6.61 at $h = 0$, because the final return often already reflects the shrinking book of a lender that has stopped writing business. The lead is not manufactured by the last observation. Second, the decline with horizon is smooth, not a cliff: the exiters' mean within-period percentile falls from 0.847 at the event return to 0.821 three returns earlier, 0.742 four returns earlier and 0.658 five returns earlier (on the 7 firms observed that far back). This is a persistent elevation, not a terminal spike. Third, at the strictest cut, $h = 4$, roughly two to three years before the public failure, the odds ratio is 3.12 (Wald $p = 4.5 \times 10^{-4}$) and the AUC 0.757 (permutation p 0.003, against a null whose 95th percentile is near 0.64). Both remain above the 12-event minimum detectable hazard ratio of 2.25.

The wind-down mechanics that motivate the attack are real, measured, and excluded rather than denied. The post-onset FCA rows that the timing rule drops run up to 1.99 times the event-row intensity; the extreme case is Instant Cash Loans, whose 180,239-complaint annual return is post-onset in this design. On the ombudsman side, the roster lenders generate 29,517 FOS Banking and Credit new cases in or after their exit years, against 94,277 before them; Wonga alone logged 6,876 ombudsman Banking and Credit cases in 2018, its administration year, matching its entire 2012 to 2017 total, and its 2019 H1 FOS row is published with no counts at all. Redress claims do chase dead lenders. The headline never touches those observations.

The claims-management contamination story is also tested and fails. The exiters' pre-exit FOS complaints are 99.98 per cent Banking and Credit and 0.01 per cent PPI (14 of 94,292 cases), in half-years when PPI was 52.7 per cent of all FOS new cases; the FCA Consumer Credit return likewise excludes PPI by construction, which sits on the main-return insurance sheet. The pre-exit surges are affordability and lending complaints, the redress mechanism itself, not PPI-wave volume.

The companion uphold-rate signal passes the same ladder. Exiting firms' firm-reported uphold rate sits 12.8 to 14.0 percentage points below the period median at every horizon, with an odds ratio per 10 percentage points of uphold between 0.69 and 0.72 (Wald p from 0.024 to $9.7 \times 10^{-5}$ across horizons).

Attack 1 outcome, on the criteria coded before the run: survives, at declining strength. The odds ratio halves between $h = 0$ and $h = 4$ (6.61 to 3.12) while remaining above the minimum detectable effect and outside the permutation null at every horizon. Under the paper's standing rule, the abstract quotes the $h = 4$ figures.

### 5.3 Attack 2: denominator and size. Outcome: survives, with the per-account normalisation recorded as unavailable

The natural denominator attack asks whether the headline is complaints per customer or just book size. The decisive computed fact is that the FCA's own contextualised metric cannot be applied: the per-1,000-accounts figure exists for 0 of the 12 event rows and 0 of all 83 exiter pre-exit rows, against 22.9 per cent of control rows. The FCA publishes no per-account normalisation for the consumer-credit return at all; the nearest metric (banking and credit cards per 1,000 accounts) covers main-return firms only, and not one die-off lender ever appears there. A per-account re-estimate of the headline is therefore impossible on public data. That is itself a finding about the regulator's disclosure design: the one normalisation that would let an outside observer price complaint pressure per account is absent for exactly the market segment that died of complaint pressure.

Where the metric does exist, it behaves poorly as a proxy target. The within-period Spearman correlation between raw intensity and the per-1,000 rate has a median of 0.056 across 19 periods (range -0.104 to 0.490), so among covered firms raw volume is nearly uninformative about per-account pressure. And the per-1,000 rate does not predict the disappearance proxy in the covered subsample (odds ratio per standard deviation 0.861, $p = 0.63$, 24 events); at 24 events the design detects nothing below hazard ratio 1.77, so this is an MDE-bounded null, not evidence of absence below that bound.

Size was then attacked directly, two ways. First, the scale-versus-surge decomposition on 2,003 rows and 12 events: jointly, persistent scale gives an odds ratio of 6.79 ($p = 2.2 \times 10^{-4}$) and the contemporaneous surge 6.32 ($p = 3.6 \times 10^{-3}$); alone, 4.66 and 3.54 respectively. Both components carry independent signal, and the case means (scale +0.85, surge +0.28) describe the exiting lender as a firm with persistently outsized complaint flow and an abnormal surge on top. The two joint estimates are of similar magnitude and this design does not distinguish between them; what it does establish is that if the headline were book size in disguise, the surge component would die, and it does not. Second, the big-book restriction: comparing exiters only against same-period firms in the top half of the intensity distribution, 10 of 12 events remain, the AUC is 0.869 over 655 pairs (permutation p below 0.001) and the odds ratio 9.87 ($p = 3.7 \times 10^{-7}$). Among big complaint books, the dying firms still stand out. The headline is not "big firms have many complaints".

Attack 2 outcome: survives, with the per-account normalisation recorded as unavailable rather than passed. The surviving claim is about complaints intensity relative to the published consumer-credit market, not about complaints per account, and the paper states it in exactly that form.

### 5.4 The naive panel-wide hazard is upside-down

The most consequential methodological result concerns what happens without verified labels. Fitting the same hazard on all disappearances from the published sheet (165 events on 2,647 rows, positive rate 6.23 per cent, Wilson 5.37 to 7.22 per cent; 11 of the 12 FCA-observable roster lenders are inside the event set) gives an odds ratio per standard deviation of 0.605 ($p = 1.1 \times 10^{-9}$): lower complaints predict disappearance. The raw proxy is dominated by publication-threshold churn, small books falling out of the published sheet, exactly as the Stage-0 profiling warned when it measured 32.4 per cent of firms disappearing and reappearing through the threshold. A top-quintile intensity flag on those labels has precision 2.95 per cent (Wilson 1.82 to 4.73) against the 6.23 per cent base rate: an anti-signal.

Restricting to the 50 disappearances with at least 1,000 complaints in the final observed return, which cannot be threshold churn, the gradient flips to an odds ratio of 2.32 ($p = 1.7 \times 10^{-7}$), consistent with the verified arm after label-noise attenuation; the remaining unverified labels attenuate this estimate toward zero, so it is a lower bound on the true-exit gradient in that stratum. The lesson is stark: a panel-wide hazard on unverified labels would have reported the opposite sign of the truth. Verified exit labels are not a refinement here but the difference between a result and its inversion, and the all-events row must never be quoted as an exit hazard.

### 5.5 The uphold divergence: dying lenders fought their complaints and the ombudsman overruled them

In their last three pre-exit returns, the 12 exiting lenders upheld 25.5 per cent of the complaints they closed (Wilson 25.4 to 25.7 per cent, n = 423,377 closed complaints), against 41.6 per cent for all other firms in the same periods (Wilson 41.5 to 41.6 per cent, n = 5,676,336); the row-level medians are 27.2 against 41.2 per cent (Mann-Whitney $p = 2.4 \times 10^{-5}$). At the ombudsman the same firms run the other way: their Banking and Credit uphold rate has a median of 56.9 per cent across 110 pre-exit business-periods, against 36.1 per cent for all other businesses in the same periods (n = 2,147 business-periods, Mann-Whitney $p = 3.6 \times 10^{-20}$).

The FOS publishes no resolved-case denominators, so no exact interval exists on the ombudsman side; the 30-case publication floor bounds each business-period's binomial standard error at about 9.1 percentage points, and the 20.8-point median gap stands far outside it. The divergence is the signature of the redress-driven death: the firm rejects complaints that the ombudsman then upholds. It is a quality-adjusted signal that no volume metric carries, and it is only observable because the UK, unlike the US, publishes an adjudicated uphold rate at business level.

One measurement caveat is pre-empted here. The published FOS uphold statistic is a coarse measure of complaint merit, and any systematic inflation or deflation in it would move the levels in this comparison. The finding, however, is a within-period contrast between the exiting lenders and the rest of the market on the same statistic in the same half-years, so any market-wide measurement bias differences out; only a bias specific to dying firms' cases could manufacture the gap, and the direction of the firm-side divergence (dying firms upholding less, not more) argues against a pure measurement story.

### 5.6 Nulls and marginal results, with their detectability bounds

Three results are claimed as null or marginal, each with its bound. First, the per-1,000-accounts rate does not predict proxy disappearance in the covered subsample (odds ratio 0.861, $p = 0.63$); at 24 events nothing below hazard ratio 1.77 is detectable, so no claim is made below that. Second, the firm-reported uphold-rate signal survives alone (odds ratio per +10 percentage points 0.714, $p = 0.030$) but is marginal once intensity is controlled (0.682, $p = 0.078$, 12 events): at 12 events the uphold and volume signals overlap substantially and cannot be statistically separated; separating them needs the panel-wide arm with cleaned labels, which waits on the FCA Register layer. Third, the verified arm itself detects nothing below hazard ratio 2.25 at 12 events, so complaint-exit gradients weaker than that are invisible to this design and are not claimed absent.

## 6 Discussion

### 6.1 What the measurement establishes, and what it does not

The audited outcome of the pre-specified attack programme is survives on both attacks, with the honest gloss that the timing ladder halves the point estimate: 6.50 at the standard cut, 3.12 at the strictest, always above the minimum detectable effect and outside the permutation null. Stated in the calibrated form the attack outcome licenses: an exiting consumer-credit lender could be distinguished from a same-period survivor with probability 0.757 (odds ratio 3.12 per standard deviation) using complaints filed two to three years before the public failure, and 0.846 (6.50) using the last return before the failure year.

This is a statement about information content, not causation, and the distinction is substantive, not defensive. Complaints volume is endogenous to firm conduct: the lenders that died generated complaints because their lending models generated legitimate affordability grievances, and the same underlying conduct plausibly drove both the complaints and the redress liabilities that killed the firms. The measurement result is that the public record of that conduct pressure was informative years ahead of the exit, which is precisely the property a supervisor, a counterparty or a disclosure designer needs to know. Whether an exogenous complaint shock would kill an otherwise healthy lender is a different question this design cannot answer, and the paper makes no such claim.

The scope of the signal is equally part of the result. The flag finds the redress-driven failures: nine of twelve exits sat in the top within-period quintile. It does not find quiet deaths: Oakam and Bamboo, at percentiles 0.352 and 0.490, faded without a complaints wave, and Amigo's event-period reading (0.768) is depressed by measurement after its lending pause, even though its earlier trajectory ran at percentiles above 0.9. Complaints data is an early-warning input for the complaint-wave failure mode specifically, not a general lender-failure predictor.

### 6.2 Disclosure design: two lessons for the regulator's own registers

Two findings are about the registers themselves rather than the lenders. First, the missing denominator: the FCA publishes a per-1,000-accounts contextualisation for main-return product groups, but it exists for not one row of not one lender in the die-off roster, and for none of their 83 pre-exit observations. The public record therefore supports statements about complaint pressure relative to the market cross-section but cannot support statements about complaints per account for the segment that actually died of complaint pressure. If the consumer-credit return carried an accounts-in-force denominator, the headline of this paper could be restated in the units supervision actually cares about.

Second, the threshold-churn inversion. The publication threshold turns disappearance from the published sheet into a composite of true exit and small-book churn, in proportions that flip the sign of the complaints gradient. Any researcher or supervisor who runs a survival model on these registers with disappearance as the outcome will conclude that complaints protect lenders. The verified-label arm shows the truth is the opposite. This is a general warning for the growing practice of building risk indicators on publication-thresholded regulatory disclosures.

### 6.3 Policy relevance: the same machine at scale

The mechanism measured here is not historical. The motor-finance consumer redress scheme [2] industrialises complaint-driven redress across a market far larger than high-cost credit; the FCA record already shows single-firm consumer-credit complaint counts reaching 600,919 in 2025 H2 as the motor-finance wave arrives in the data. The Consumer Duty has shifted the complaint-generation regime for all retail firms since July 2023. The finding that a within-period complaints-intensity percentile carried a two-to-three-year lead on redress-driven exit, and that the firm-versus-ombudsman uphold divergence marked the dying firms, gives supervisors and counterparties a measurable, public, real-time signal set for the current episode. The structural-break and motor-finance monitoring arms are deliberately out of scope here and are the subject of the next stage of this programme.

### 6.4 Limitations and the next measurement layers

The design's limits are stated throughout and collected here. Twelve verified events bound the resolution: the minimum detectable hazard ratio is 2.25, subgroup analysis is impossible, and the Wald intervals are wide (2.69 to 15.69 on the headline), which is why permutation inference is primary. Exit dating is year-granular; half-year precision waits on the FCA Register layer, which will also clean the 165 proxy labels and enable the panel-wide hazard at 50-plus events with minimum detectable ratios near 1.49. The redress-versus-impairment autopsy of the failed lenders' balance sheets (the decomposition that would close the mechanism loop from complaints to provisions to equity depletion) waits on Companies House filed accounts. The FOS-to-FCA name join loses 16 to 45 per cent of businesses in the market comparators, though the exiter measurements use roster aliases and are unaffected. And the covariate is self-reported by the firms: a lender under-reporting complaints on its own return would attenuate the measured signal, which again places the reported gradients on the conservative side.

## 7 Conclusion

The UK's high-cost credit die-off is the cleanest completed episode of a failure mechanism that is about to matter at much larger scale: complaint-driven redress destroying lender equity. This paper turned the two public registers that measured the pressure, the FCA firm-specific complaints returns and the FOS business-specific series, into the first firm-level econometric evidence on that mechanism's observability. The complaints record was informative: an exiting lender could be separated from a same-period survivor with probability 0.846 on the eve of failure and 0.757 two to three years earlier, with the odds ratio per standard deviation of complaints intensity falling from 6.50 to 3.12 across the same ladder, always above the design's detectability floor and outside a 2,000-draw permutation null. The dying lenders were marked not only by volume but by a diagnostic divergence: they upheld 25.5 per cent of the complaints they closed while the ombudsman upheld 56.9 per cent of the cases against them, against market rates of 41.6 and 36.1 per cent respectively. And the registers bite back if used naively: on raw disappearance labels the complaints-exit gradient inverts, so the verified-label design is load-bearing, not decorative.

The claim is measurement, and it is stated at the strength the reverse-causality attack licenses: the public complaints record carried a multi-year lead on the redress-driven exits, found nine of the twelve failures in the top quintile of their period, and missed the quiet deaths. For the supervisor watching the motor-finance redress scheme run the same machine at billion-pound scale, that is the operationally relevant fact: the signal is public, quality-adjusted, and years early, for exactly the failure mode now in progress.

## References

[1] Williams, S. (2020). The rise and rise of affordability complaints. In Gardner, J., Gray, M. and Moser, K. (eds), Debt and Austerity. Cheltenham: Edward Elgar, chapter 10.

[2] Financial Conduct Authority (2026). PS26/3: Motor Finance Consumer Redress Scheme. Policy Statement, March 2026.

[3] Begley, T.A. and Purnanandam, A. (2021). Color and credit: Race, regulation, and the quality of financial services. Journal of Financial Economics 141(1), 48-65.

[4] Jou, J., Kleymenova, A., Passalacqua, A., Sandor, L. and Vijayaraghavan, R. (2024). Disciplining banks through disclosure: Evidence from CFPB consumer complaints. SSRN working paper 5041008.

[5] Dou, Y., Hung, M., She, G. and Wang, L.L. (2024). Learning from peers: Evidence from disclosure of consumer complaints. Journal of Accounting and Economics 77(2-3).

[6] Gathergood, J., Guttman-Kenney, B. and Hunt, S. (2019). How do payday loans affect borrowers? Evidence from the U.K. market. Review of Financial Studies 32(2), 496-523.

[7] Tracey, B. and Sowerbutts, R. (2025). How do banks respond to misconduct costs? Journal of Banking and Finance 178.

[8] Luo, X. (2007). Consumer negative voice and firm-idiosyncratic stock returns. Journal of Marketing 71(3), 75-88.

[9] Rowlingson, K., Appleyard, L. and Gardner, J. (2016). Payday lending in the UK: the regul(aris)ation of a necessary evil? Journal of Social Policy 45(3).
