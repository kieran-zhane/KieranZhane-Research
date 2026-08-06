# A Contrast a Reader Can Form but Cannot Read: Dispersion Rather Than Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First Restriction Procedure

Target journal: Statistical Journal of the IAOS (fallback: Data and Policy)
Manuscript type: Research article
Status: Draft revised after the governing certification recorded in attacks/CERTIFICATION-REPAIR-ROUND.md and the revision ruling recorded in attacks/REVISION-RULING.md. Every figure reported here is traceable to a certified claim or to results/measurement_final.json.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

A reader of FCA and Bank of England MLAR sheet 1.7 obtains a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case, 2009 to 2025. Its arithmetic is sound and the eight adjudicating cells each carry thousands of possessions, yet it cannot be read as it appears. With the contaminated window excised, the log stable contrast has standard error 0.786018 against a 0.20 threshold; counts alone give 0.0470. The binding constraint is dispersion, 280.05 against an allowance of 18.13, and not only a pandemic artefact, 152.79 in the earlier window, reported as weakened for trend sensitivity. A documentation-first restriction procedure returns UNDERPOWERED at step 1 on the width floor: a statement about the interval these eight cells support, not about the return. Across 690 executable lines it carries no series-specific branch, returning COLLAPSES on a panel false by construction and SURVIVES at 21 of 21 seeds on a true one. On an assembled panel of 246 possession and foreclosure series its screening primitive records 245 of 245 computed series failing the width floor, 222 of them unable to pass at any dispersion, there on thin counts rather than on dispersion. No conclusion about conduct regulation follows.

## Keywords

official statistics; administrative data quality; comparability over time; overdispersion; model-based power

## 1 Introduction

Sheet 1.7 of the Mortgage Lenders and Administrators Return, published by the Financial Conduct Authority and the Bank of England, reports accounts in arrears and properties taken into possession each quarter, for regulated and for non-regulated residential lending separately ^\[1\]^. The comparison between the two books is not a published statistic and the producers state no value for it; it is a quantity the table supports and a reader forms. A reader who sets one book's change in possessions per arrears case against the other's over 2009 to 2025 obtains a compression contrast of 5.6965. Nothing in that arithmetic is wrong, the eight cells that adjudicate it each carry thousands of possessions, and the question is reasonable: whether lending inside a conduct perimeter converts distress into dispossession differently from lending outside it is a live research object ^\[2\]^, on the series United Kingdom work uses ^\[3\]^. The return is doing what it was built to do; the failure is not in the table but in the inference it makes available.

This paper therefore reaches no conclusion about whether conduct regulation compressed the funnel. It reports neither a small effect nor an absent one, but that the series cannot resolve the question at any width at which an answer would be worth stating, a property of the series and not of the analyst's sample. Absence of evidence is not evidence of absence ^\[4\]^, and what a design can resolve must be established from the variance the data carry, not backwards from a completed test ^\[5\]^. The return is a regulatory census of the firms in scope and not a sample drawn from them, so there is no design variance to appeal to; every standard error reported here is model-based, from a quasi-likelihood count model fixed at section 2.2, whose overdispersion is estimated from the series itself. What follows takes that dispersion as an input as a power calculation for count regression is built to do ^\[6\]^, and is not retrospective observed power.

The first part of the diagnosis is documentary, and the change it turns on can be named. Up to Q4 2015 most second charge loans were reported in a separate, non-regulated category; from Q1 2016 second charge lending is reported inside the regulated section ^\[1\]^. The boundary that defines the two books therefore moved, by transferring a population of loans from one to the other, so both change composition at that date without any change in the underlying lending. A contrast computed straight across the window straddles that move, and within each label-stable segment it is far smaller, at 1.687458 before the documented change and 1.684499 after it.

The second part is that excision does not rescue it. The standard error of the log stable contrast is 0.786018 against a threshold of 0.20, while the counts alone would give 0.0470. The binding constraint is dispersion, at 280.05 against an allowance of 18.13, on the quasi-likelihood variance function ^\[7\]^. Nor is it only a pandemic artefact, at 152.79 in the earlier window, although that excess is materially sensitive to trend specification and we report it as weakened. Nor can the excised window be bridged: the bridge contrast is 2.004041 with a governing 95 per cent interval, [0.6891, 5.8286], that includes 1.00.

The contribution is that diagnosis and the procedure that delivers it, not a verdict on mortgage conduct regulation and not a verdict on the return. It is documentation-first: it asks in a fixed order whether the producer's metadata dates a definitional move inside the comparison window, and then whether what survives restriction can be read at all, against floors fixed before any interval is inspected. On this series it returns UNDERPOWERED at step 1, on the width floor, under both dispersion specifications; section 2.10 states which quantity that binds and which it leaves untouched. It is transportable rather than a description of one analysis: one module with no series-specific branch, returning COLLAPSES on a panel whose contrast is false by construction and SURVIVES at 21 of 21 seeds on one whose true stable contrast is 5.000000. Its screening primitive needs only published counts: on an assembled panel of 246 possession and foreclosure series, 245 of 245 computed series fail the width floor and 222 of them are unable to pass at any dispersion, there on thin counts rather than on dispersion. What that panel establishes is that the screen can be formed wherever a producer has already released a count series, and not that this table's condition is a common one.

Official statistics has a mature programme for this class of problem, and it is one of estimation and adjustment: comparability ratios measure a coding change so that a series can be read across it ^\[8\]^, models embedding a jump in a continuous trend are their modern form ^\[9\]^, and survey transitions are handled by parallel runs whose design question is the power to detect the discontinuity ^\[10\]^ or, without one, by intervention analysis in a state-space model ^\[11,12\]^. It has an edge rarely made the headline: a level shift coinciding with a slower trend cannot be separated from it, and adjustment can leave a series that no longer supports trend analysis ^\[13\]^. Whether an administrative source can bear a given comparison is likewise an established research question ^\[14,15\]^.

None of those remedies reaches this case, and it is worth saying why in advance rather than at the end. A level-shift regressor at the change date ^\[9\]^ models the move as landing in a single period; the publisher's own note covers most rather than all second charge loans before the move, and the relabelled population reaches the possessions flow only at the end of an enforcement pipeline, so the period in which the stock is relabelled is not the period in which the flow responds. That is the documentary reason a bridge is excised here rather than a shift fitted. Intervention analysis in a state-space model ^\[11,12\]^ would estimate the discontinuity jointly with the trend on this same series, so the intervention parameter inherits the dispersion that already defeats the simpler estimand. A comparability ratio from a bridge study ^\[8,10\]^ requires the two classifications to be observed together, and this return was not dual-classified at the move. The established reading, that a comparability ratio whose interval covers 1 shows no significant difference, is the trap here rather than the remedy: the excised bridge covers 1.00, but its interval runs from below 0.70 to above 5.80, so it is uninformative and not null. What the programme lacks is the case in which the discontinuity cannot be estimated well enough to license any adjustment, and a rule that says so first, in the form of a density test for when a discontinuity may not be given a causal reading ^\[16\]^, applied to a definitional one, and what police recorded crime ^\[17\]^ and statutory homelessness ^\[18\]^ each lacked.

Three limits are stated here rather than at the end. The demonstration set is one real series returning one terminal state. A second full application was attempted and is deleted on the documentation branch of the specification, on evidence rather than on a collection gap. And withdrawing the contrast as a measurement artefact is not licensed either: of the three registered reclassification conditions the first two hold and the third fails. The recommendation is therefore addressed to the producer. The Code of Practice for Statistics already requires that users be told the nature and extent of a change and be given a consistent series where possible ^\[19\]^, which euro area monetary statistics discharge in published reclassification adjustments ^\[20\]^. This return is a regulatory collection rather than an accredited official statistic, so the Code is cited as the standard of practice the case is measured against, not as a compliance finding.

## 2 Data and methods

### 2.1 The published return, and what is read from it

The primary series is the Mortgage Lenders and Administrators Return published jointly by the Financial Conduct Authority and the Bank of England, in its detailed long run tables workbook, sheet 1.7, whose section A carries regulated lending and section B non-regulated lending. Two items are read. Item 29 is new possessions in the quarter, a flow. Item 5 is the number of accounts in arrears of at least 1.5 per cent of the balance, a stock. The workbook is quarterly from 2007Q1 to 2026Q1 and this paper uses 2009 to 2025. The file on disk has sha256 `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`.

What moved in 2016, and where the date comes from. The two sentences section 1 quotes are rows 20 and 21 of the workbook's own Notes sheet ^\[1\]^. The move is of the boundary between the books rather than of a definition inside one, and the publisher's wording covers most second charge loans rather than all of them before it, so the transfer is documented as partial. Two further quarters are registered against the same move from outside the workbook: 2016Q2, containing the Mortgage Credit Directive implementation date of 21 March 2016 (Directive 2014/17/EU, implemented by SI 2015/910), and 2016Q3 as the late adoption tail carried in the restriction test register. No date used anywhere in this paper is inferred from a release period or read off the data.

The panel is not re-derived here: it is assembled at `code/meas/panels.py ew_panel()`. The annual numerator is the four quarterly values of item 29 summed over the calendar year; the annual denominator is the mean of the four quarter end values of item 5. The publisher's note rows are read mechanically rather than by hand, and every dated change the procedure may use is held with its provenance in `code/meas/panels.py EW_CHRONOLOGY`.

### 2.2 The estimand, at two levels

For book $b$ in {R, N}, with count numerator $P$ and count denominator $A$ at annual grain,

$$ I_{b,y} \;=\; \frac{P_{b,y}}{A_{b,y}}, \qquad C_b(y_0,y_1) \;=\; \frac{I_{b,y_0}}{I_{b,y_1}}, \qquad \rho(y_0,y_1) \;=\; \frac{C_R(y_0,y_1)}{C_N(y_0,y_1)} . $$

$I$ is possessions per arrears case. $C_b$ is the compression of book $b$ across the two years, the factor by which its possessions per arrears case changed: above 1 where that intensity fell and below 1 where it rose, so $\rho$ is not in general a ratio of two falls. $\rho$ is the ratio of the two compressions, and it is what a reader obtains on comparing the two sections of sheet 1.7 across the full window.

There is no sampling design here, no design variance and no finite population correction available, for the reason section 1 gives. Every interval is model-based, on a quasi-likelihood count model: each adjudicating numerator cell is the realisation of a count process whose variance is $\phi$ times its mean, with $\phi$ estimated from the observed series rather than assumed ^\[7\]^. The superpopulation the interval refers to is the set of realisations of that process at a fixed reporting perimeter, not a set of firms that might have been sampled instead.

This paper claims no value for $\rho$: its estimand is the restriction procedure itself, a verdict function at `code/meas/meascore.py run_procedure()` returning exactly one of SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED and UNDECIDABLE together with the statistics the verdict is read from. Where an interval is nonetheless printed below it is reported as a width and not as a location.

### 2.3 The restriction procedure

The procedure is documentation first: windows are fixed by the publisher's own dated changes and by nothing else, at `code/meas/meascore.py segment()`. On this return that gives a base year of 2009, a pre segment ending 2015, a post segment beginning 2018 and a terminal year of 2025, with documented window moving changes at 2016Q1 to 2016Q3, a publication lag buffer of 6 quarters and endpoint years 2016, 2017, 2020 and 2021 excluded. The span between 2015 and 2018 is excised as the bridge rather than modelled as a level shift, for the documentary reason section 1 gives, so the eight adjudicating cells are the two books at 2009, 2015, 2018 and 2025. Excising it makes no estimate of the move at all, which is the conservative choice.

Which years are excluded as endpoints, and why 2025 is not. The exclusions are fixed in the chronology before any interval is inspected: 2016, because 2016Q1 to 2016Q3 relabel accounts between the two books; 2017, as the last year inside the buffer; and 2020 and 2021, as suppression years in which the stay on possession proceedings and the payment deferrals held the counts down administratively rather than relabelling them. Every remaining dated change is reported and moves nothing. The 2025Q2 note on sheet 1.7 is neither kind: it reclassifies cases between the arrears stock and the possession flow within a book, not between the two books, so it does not move the boundary the estimand is defined on. 2025 is therefore retained, its two cells adjudicate, and the change inside it is carried as a limitation at section 3.3.

The multiplicative decomposition of $\rho_{\text{full}}$ into the pre, bridge and post contrasts is checked in `variant()` to a log residual below $10^{-9}$, a larger residual meaning the panel was not held fixed and voiding the run. It is a run validity gate and never a finding. The clean evidence is then carried across the claimed span without either crediting or debiting the excised bridge,

$$ \ln \rho_{\text{stable}} \;=\; k\left(\ln \rho_{\text{pre}} + \ln \rho_{\text{post}}\right), \qquad k \;=\; \frac{S}{L_{\text{pre}} + L_{\text{post}}}, $$

with $S$ the full span in years; $k$ is 1.230769 on this segmentation. The interval is analytic,

$$ \mathrm{SE}\!\left(\ln \rho_{\text{stable}}\right) \;=\; k\sqrt{\phi \sum_{i=1}^{8} \frac{1}{P_i}} , $$

with a negative binomial Monte Carlo alternative computed when any adjudicating count is small ^\[21\]^, which governs whenever it is the wider of the two.

Three power floors are evaluated before any interpretation, in `variant()`: an event floor of 25 on every adjudicating numerator cell, a denominator floor of 500 on every adjudicating denominator cell, and a width floor requiring the standard error of the log stable contrast to be at or below 0.20 and, when that passes, the governing interval's upper to lower bound ratio to be at or below 2.20. Each is fixed before any interval is inspected, as a sample size calculation for a count model fixes its design quantities in advance ^\[6,22\]^. That ratio limb is a floor on interval width, not the ladder's SURVIVES threshold of 2.20 further down, which is read on a lower bound: the two constants coincide numerically and adjudicate different quantities. Failure of any floor on the primary variant returns UNDERPOWERED at step 1 and stops the run, save that an informative non primary variant returning COLLAPSES still forces COLLAPSES. The ladder, `decide()`, then reads the 95 per cent lower bound against thresholds of 2.20 and 1.50, subject to downgrade only conditions.

### 2.4 The three floors are not independent

This subsection is arithmetic and not a finding. Because $\sum_i 1/P_i$ is at least $1/P_{\min}$, a width floor pass implies $k^2\phi/P_{\min} \le 0.04$, that is

$$ P_{\min} \;\ge\; 25\,\phi\,k^2 . $$

On every panel $k$ is at least 1, since the claimed span is at least as long as the two segments it contains. Whenever the product $\phi k^2$ is at least 1, therefore, a width floor pass already implies an event floor pass, and the cell in which the event floor fails while the width floor passes is structurally empty rather than empirically empty. No count is reported for that cell anywhere in this paper.

### 2.5 The dispersion estimator

Dispersion is estimated from the series and never assumed. $\phi$ is a quasi Poisson overdispersion, the Pearson chi square over residual degrees of freedom ^\[23\]^ from a log link Poisson generalised linear model fitted at `code/meas/meascore.py pois_phi()` to each book's quarterly count numerator over the two retained segments, taking the larger of the two book values. Extra-Poisson variation of this kind is familiar in aggregated administrative counts ^\[24\]^ and is detectable rather than assumed away ^\[25\]^. Two specifications are primary, both quarterly and both carrying seasonal indicators rather than a seasonal adjustment filter ^\[26\]^, at `phi_primary()`: one adds an indicator for the post bridge block, the other is the literal linear trend, and section 3.4 reports both. A derived grid over grain, seasonal treatment, trend form and cross book aggregation gives the eighteen cells scored at `code/meas/atk_b.py m14()`.

The allowance against which any estimate is read is the largest dispersion the observed counts can carry while still meeting the width floor,

$$ \phi_{\max} \;=\; \frac{(0.20/k)^2}{\sum_i 1/P_i}, \qquad H \;=\; \frac{\phi_{\max}}{\phi} , $$

reported by `variant()` as `phi_max_realised`. The allowance is a joint property of the adjudicating counts and of the carrying factor $k$: the same eight counts would allow a larger dispersion at a smaller $k$.

The three assumptions the variance model makes. This paragraph states assumptions and is not a finding; the analytic standard error above rests on exactly three. First, the eight adjudicating annual counts are treated as independent: the variance sums $1/P_i$ over the eight cells with no covariance term, so serial dependence within a book and any shock common to both books are assumed away. This is the assumption that decides the width, because $\phi$ is estimated from the misfit of a trend model to serially correlated quarterly residuals and is then applied as though it were idiosyncratic cell noise, part of which a difference between two books would cancel. Second, the dispersion estimated at quarterly grain is transferred unchanged to annual totals. Third, the arrears denominators are known constants contributing no variance, entering the denominator floor and the point estimate but never the standard error. The first is the one the register's own alternative relaxes: a moving block bootstrap on the annual log intensity difference between the two books, at `code/meas/atk_a.py block_bootstrap_se()`, three year blocks, 2,000 replications and seed 0, is the only registered variance estimate that does not assume independent quasi Poisson cells, and section 3.4 reports its standard error beside the analytic one with its two caveats.

### 2.6 The variant grid, derived rather than hand listed

The four registered variants V1 to V4, which move the pre segment endpoint, the post segment base and the stock convention, are the procedure's own grid and are not the candidate space. That space is derived from the implementation's own parameters at `code/meas/atk_b.py derived_window_space()` rather than listed by hand, crossing the admissible windows and stock conventions with the dispersion grid, and it contains 2,754 cells.

### 2.7 The break scan, and why no data driven break is used

An undocumented break scan is permitted to downgrade a verdict and never to relocate a window or upgrade one, at `code/meas/meascore.py break_search()`, on the standard treatment of level shifts at unknown dates ^\[27\]^. Its detection floor was calibrated against its own null by a planted shift ladder, and the registered mandatory statement is due: the undocumented break scan's detection floor lies above the break it selected, since the smallest planted shift the ladder tests, 0.5 log points, exceeds the observed maximum absolute difference of 0.41044, so the break the scan selected may not be used anywhere. Every window used in this paper is consequently fixed by the publisher's documentation alone.

### 2.8 The screening primitive

The screening statistic takes one argument, a published quarterly count series, at `code/meas/meascore.py h_screen()`; its signature accepts no segmentation, documentation or second book argument, a property checked mechanically at `code/meas/atk_c.py m27()`. It fits a log link Poisson model with a linear trend and three quarterly indicators, takes the dispersion as Pearson chi square over residual degrees of freedom, converts the width floor into a dispersion allowance on the first and last complete calendar year totals, and returns the ratio of allowance to dispersion. A value at or above 1 means the series has the arithmetic capacity to carry an interval narrow enough to decide; below 1 it does not, whatever the point estimate may be.

The allowance is not formed from the screened series alone. Two constants in that allowance are taken from the primary estimand and are held fixed for every series screened: the carrying factor 1.230769, which is the primary variant's own span over the sum of its two label-stable segment lengths, 16 over 13, and a factor of 4 that inflates the two endpoint year totals to the eight cells the primary estimand adjudicates on. Explicitly, at `meascore.py:797` and `:798`, with $P_{\text{first}}$ and $P_{\text{last}}$ the first and last complete calendar year totals of the screened series,

$$ \Sigma_{\text{screen}} \;=\; 4\left(\frac{1}{P_{\text{first}}} + \frac{1}{P_{\text{last}}}\right), \qquad \phi_{\max}^{\text{screen}} \;=\; \frac{\left(0.20 / 1.230769\right)^2}{\Sigma_{\text{screen}}} . $$

The factor of 4 is a cardinality match and not a quarters per year conversion: the two endpoint totals are already four quarter totals, and replicating each gives an eight term inverse count sum of the same cardinality as the estimand it screens for, an implementation omitting it obtaining an allowance and a headroom four times too large. Neither constant is derived from the series screened, so the screen is neutral in its control flow while calibrated to one series' design; section 4.2 states what that permits and what it does not.

Three quantities are in play, they are never interchangeable, and which figure sits on which is fixed here once. `H_screen_at_phi_screen` is the allowance divided by the series' own fitted screening dispersion, at `meascore.py:799`; `H_screen_at_phi_min_grid` is the same allowance divided by the smallest dispersion anywhere on the specification grid; the third is the allowance itself, `phi_max_screen`, equivalently the headroom at Poisson dispersion. The count of computed series failing the width floor is on `H_screen_at_phi_min_grid` and holds on `H_screen_at_phi_screen` as well; the split between series unable to pass even at Poisson dispersion and series retaining the arithmetic capacity to pass is on the allowance; and the count of rows for which the width floor is the sole failing floor, at section 3.7, is on `H_screen_at_phi_screen`.

The screening panel is every published possession or foreclosure count series on disk carrying at least twelve positive quarters, assembled at `code/meas/build.py screening_series()` from the two return books, the Ministry of Justice possession court files, the Consejo General del Poder Judicial and Instituto Nacional de Estadistica series on mortgage enforcement in Spain, and the Central Bank of Ireland arrears and repossessions file. That is what the statistic needs to be attempted at all; a row clearing it is still returned uncomputed if it carries fewer than two complete calendar years or a non-positive endpoint year total, and one assembled row is uncomputed on the first ground. The panel is an assembly of 246 published possession and foreclosure count series from five publishers and is not a sample of published statistics: 214 rows are Ministry of Justice rows, 210 are at individual court grain, and 13 are at national grain.

### 2.9 Determinism, admissibility and provenance

Seed 0 throughout, one shared virtual environment and no package installation. The procedure is inadmissible on any series until control A returns COLLAPSES, control B SURVIVES and controls C1 and C2 UNDERPOWERED, each through the same code path with nothing changed. The module audit is `code/meas/atk_c.py m26()`. The procedure is one module with no series-specific branch: a scan for seven publisher and sheet identifiers returns zero matches across 690 executable lines, the sha256 is identical before and after every run, all five terminal states are reachable, and eight of eight controls pass.

That scan searches seven lower case strings, mlar, fca, cbi, ireland, irish, second charge and 1.7, so it establishes that no branch is keyed to a named series and not that no constant in the module is taken from one. The constants that are so taken are the two named in section 2.8, and they are not visible to this scan. The authoritative object is `results/measurement_final.json`.

### 2.10 The scope of the verdict

This is a scope statement and not a finding, placed in Methods so that no later sentence has to carry it. The verdict binds one estimand and one only: the log of the stable contrast $\rho_{\text{stable}}$ formed on this panel's eight adjudicating cells, the two books at 2009, 2015, 2018 and 2025, read against a width floor of 0.20 on its standard error, that floor fixed before any interval was inspected so that the resulting interval could separate the ladder's thresholds of 1.50 and 2.20. UNDERPOWERED is a statement about the interval those eight cells support for that quantity, and about nothing else.

It is not a verdict on the Mortgage Lenders and Administrators Return, on sheet 1.7, or on item 5 or item 29, none of which is adjudicated here; nor on any other window, aggregation grain, sheet or series; nor a finding about the producer's compliance with any standard. The phrase cannot be read, used of the contrast throughout this paper, means that this estimand cannot be read at this width, and extends no further. Equally, no quantity left unadjudicated is certified by the omission: nothing here is a clean bill of health for any other statistic in this return, and a reader who wants a verdict on one must run the procedure on it.

## 3 Results

### 3.1 The contrast as published

A published FCA and Bank of England table, MLAR sheet 1.7, supports a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025. The producers publish the two items and state no value for the comparison; 5.6965 is the quantity a reader of the table would form from them. Recomputation under the registered convention reproduces that quantity exactly, at 5.696531 to full precision, so nothing in what follows turns on a disagreement about arithmetic.

### 3.2 The cells behind the contrast

The eight adjudicating cells each carry thousands of possessions. Table 1 gives them. The smallest possession count in the comparison is 2,973 and the smallest arrears denominator is 39,076.75. Whatever prevents the contrast from being read, it is not a shortage of events.

Table 1. The eight adjudicating cells of the headline comparison, as the registered convention forms them. The arrears column is a mean of the four quarter-end stocks of the year.

| book | year | possessions, P | arrears cases, A |
|---|---:|---:|---:|
| regulated | 2009 | 36,978 | 217,796.5 |
| regulated | 2015 | 7,077 | 125,754.0 |
| regulated | 2018 | 4,620 | 137,601.0 |
| regulated | 2025 | 4,940 | 135,745.75 |
| non-regulated | 2009 | 15,985 | 170,320.0 |
| non-regulated | 2015 | 4,050 | 77,150.75 |
| non-regulated | 2018 | 2,973 | 47,367.5 |
| non-regulated | 2025 | 4,478 | 39,076.75 |

### 3.3 The segments either side of the documented change

Each label-stable segment asserts far less than the straddling contrast, at 1.687458 before the documented change and 1.684499 after it. The publisher's own note rows carry at least nine dated reporting instructions, of which two land on sheet 1.7 or inside an endpoint year of the headline comparison, and a second documented reporting change sits inside the terminal endpoint year of that comparison, at 2025Q2. The straddling contrast therefore spans a documented move in the labelling that defines the two books, while neither segment on its own asserts anything like it.

The excised bridge is undecided. The bridge contrast is 2.004041, with a governing 95 per cent interval of [0.6891, 5.8286] that includes 1.00 and a lower bound below 0.90, at a dispersion selected by a rule fixed before any interval was inspected: three residual degrees of freedom per book over the eight bridge quarters, so the whole-span dispersion governs rather than the bridge one. The bridge is thus consistent both with a real move and with none.

Withdrawing the contrast as a measurement artefact is not licensed either. Of the three registered reclassification conditions the first two hold and the third fails, at a bridge lower bound of 0.732701 under the registered dispersion and 0.689051 under the governing one, with the segment floor cleared at 1.684499, so the failure is the one the claim is about rather than an incidental one. The second of those two bounds is the lower limit of the interval quoted in the previous paragraph, computed on the same registered window of 68 quarters; the third condition requires a bridge lower bound above 1.00 and neither dispersion supplies one.

### 3.4 The verdict, and the floor it is returned on

A documentation-first restriction procedure returns UNDERPOWERED at step 1, on the width floor, under both dispersion specifications. The width floor fails: the standard error of the log stable contrast is 0.786018 against a threshold of 0.20. The result does not depend on which of the two admissible dispersion specifications is taken, at 280.05281 under the segment specification and 292.76921 under the literal one. UNDERPOWERED is not a rejection of the published contrast. It is the procedure declining to adjudicate a quantity whose interval is too wide for any band of the ladder to be reached, and the return is made at step 1, where the register places the power floor, so no later step of the procedure is reached on this series. The scope of that verdict is fixed at section 2.10.

The consequence is that the interval cannot do the work the table is read as doing. The governing interval on the stable contrast has an upper-to-lower bound ratio above 2.20 under every dispersion choice the register enumerates, at 21.78435, 517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of 1.50 and 2.20. An interval that cannot distinguish a modest contrast from a substantive one cannot license the published reading, whatever the point estimate.

Three of those four ratios come from a dispersion choice and one does not. The four rest on standard errors of 0.786018 under the registered dispersion, 1.594056 under the annual one, 0.28332 under a moving-block bootstrap and 0.339678 at the smallest dispersion the derived grid allows, and all four exceed the width floor of 0.20. The bootstrap is the informative case. It is a moving-block bootstrap on the annual log-intensity difference between the two books, at three-year blocks and 2,000 replications, and it is the only variance estimate reported here that does not assume independent quasi-Poisson cells; 3.03622 is the bound ratio its standard error implies rather than a dispersion choice, because the bootstrap supplies a standard error directly and never estimates a dispersion parameter at all. The register fixed in advance that the width-floor attack would be overturned if that bootstrap standard error came in at or below 0.20. It did not fire, at 0.28332. Two caveats travel with the figure: it rests on fifteen annual points, one per adjudicating year, and two of its thirteen admissible block positions straddle the excised bridge and so treat that gap as a single-year step. Subject to those, the verdict holds under the variance estimate that assumes least about how these counts vary, and not only under the one the register registered.

### 3.5 The failure is dispersion and not counts

The failure is not a small-numbers problem: the counts alone would give a standard error of 0.0470, since the summed inverse counts over the eight adjudicating cells are 0.001456372, against a realised 0.7860. The binding constraint is dispersion rather than thin counts, at 280.05 against an allowance of 18.13.

A reader in this field will reach first for one mechanism, and it should be named rather than left to be inferred from a number. The possession moratorium of 2020 and 2021, and the resumption that followed it, are the obvious candidate for extreme variability in a series spanning 2018 to 2025. The registered answer to that objection is a fit that never sees those quarters. The dispersion is not only a pandemic artefact: fitted over the pre-window alone, which runs from 2009 to 2015 and ends years before the moratorium, it stands at 152.79, against the same allowance of 18.13. The excess is materially sensitive to trend specification, and this is reported as weakened, so the moratorium is not excluded as a contributor; what the pre-window figure establishes, in weakened form, is that the dispersion does not require it.

Nor is the failure an artefact of the particular cut taken, though the robustness on that point is narrower than a pair of agreeing figures suggests. The two admissible dispersion specifications are both log-linear trends differing by a single indicator for the post-bridge block, so 280.05281 and 292.76921 are close relatives rather than independent checks. The derived grid is far wider. Across its eighteen cells the dispersion runs from 52.30107 to 1262.22175 with a median of 299.91979, and the smallest cell is the one that replaces the linear trend with period fixed effects at quarterly grain with seasonals retained. That spread is a property of the mean model rather than of the counts: a quasi-Poisson dispersion estimated against a trend the series does not follow absorbs the misfit of that trend, and the regulated book falls from 36,978 possessions in 2009 to 4,620 in 2018. The honest robustness claim is therefore made at the minimum rather than at the pair. At the best-fitting cell of the grid the dispersion is 52.30107, still far above the allowance of 18.13, and the realised headroom there is 0.346685 against the 1.0 a pass requires. That same cell, taken at the registered window, is also where the standard error of the log stable contrast reaches its smallest value anywhere in the variant space, at 0.3397, itself above the width floor of 0.20. No cell of that space rescues the comparison, and this last claim is reported as weakened because 0.3397, while above the floor, sits far below the realised value; the space contains 2,754 cells, and the four variants that could be listed by hand are not that space.

### 3.6 What the procedure can return

An UNDERPOWERED return is only informative if the procedure can return the other states. It can, on the module audited at section 2.9.

On a panel whose contrast is false by construction, the procedure returns COLLAPSES. On a panel whose true stable contrast is 5.000000, at least twice the SURVIVES threshold, and whose cells are fat enough that the width floor passes at every seed, the procedure returns SURVIVES at 21 of 21 seeds, with lower bounds from 3.997172 to 4.860641. On a second constructed panel built nearer the threshold, at a noiseless stable contrast of 2.775 that sits 26.1 per cent above the SURVIVES threshold of 2.20, it returns SURVIVES at 15 of 21 seeds; that figure is a near-threshold power rate for the procedure and is not read here for any verdict. Neither panel is evidence about severe dispersion, since the controls run near Poisson, so what the seeds establish is that the states are reachable in the code rather than that they are reachable on data like this table's.

The procedure also attributes its failures to the right floor. The power floor overrides a favourable truth at two different floors: the width-floor control fails exactly the width floor at 21 of 21 seeds with the event floor never firing, at 0 of 21 against a tolerance of 2, and the event-floor control fails the event floor at 21 of 21 against a required 19. Registration alone is no protection here, since a positive control can be registered with the confound running in the wrong direction and still pass, at a measured crossing of 1.000000, that being the injected intensity ratio at which the constructed contrast changes sign, so the control's apparent confirmation is a property of the direction chosen for the confound rather than of the procedure.

### 3.7 The screening primitive and the panel

The screening statistic takes one argument, a published quarterly count series, its signature accepting no segmentation, documentation or second-book argument, and compares that series against a width-floor allowance fixed at the primary estimand's own geometry; it agrees with the realised width-floor outcome on both books of the demonstration panel, returning H_screen_at_phi_screen of 0.041911 and 0.104149, and differs by 6.49 per cent across the registered comparability pair. That pair is constructed rather than published: two series carrying the same relative profile and the same true dispersion, one natively quarterly and one aggregated from monthly, so the 6.49 per cent is the relative gap between their two headroom values and measures how far the screen moves when nothing moves but the reporting grain. The gap is identical on the real run and on both controls.

The screen's recorded error direction is the one a user would choose. Its only two disagreements with a realised width-floor outcome, both on the constructed decline control, come at H_screen_at_phi_screen of 0.435209 and 0.550265, and both predict failure where the full procedure realises a pass. On the evidence recorded here the screen over-flags rather than under-flags, which is the conservative direction for a screen: it costs a user a second look rather than letting an unreadable series through.

Applied to that panel the screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion and 23 retaining the arithmetic capacity to pass. One assembled series was not computed, the Ministry of Justice series for mortgage repossessions at the Mayors and City of London Court, which carries fewer than two complete calendar years.

The panel fails for a different reason from the one diagnosed on sheet 1.7. The 222 are the rows whose counts alone are insufficient at Poisson dispersion, their median smaller endpoint year total is 27 events, 100 of the 245 computed rows fail the procedure's event floor of 25, and the panel median dispersion at the most favourable defensible specification is 1.59591. That count of 100 is a marginal and not a count for the cell in which the event floor fails while the width floor passes, which section 2.4 records as structurally empty. The panel is an assembly rather than a sample, and its composition is set out at section 2.8; nothing in this paragraph is a statement about published statistics at large.

Within the thirteen national-grain series of the panel the primary regulated book's dispersion headroom at the most favourable defensible specification, H_screen_at_phi_min_grid, is 0.293119, sixth from the lowest of the thirteen and inside the panel's Tukey fence of [-0.499184, 0.943765], so it is not an outlier of that subset; the lower limb of that fence lies below zero and a headroom cannot, so the comparison has content only on the upper side. Its rank moves by more than two positions when the Central Bank of Ireland series are removed, so this is reported as weakened.

The width floor and not the denominator floor is the binding constraint: the cell in which the denominator floor fails while the width floor passes is empty on evidence, the width floor is the sole failing floor for 146 of the 246 rows read, those rows being the 245 computed screening series plus one demonstration row, and the denominator floor was evaluable on only 3 rows, which is the whole evidential base for the second limb.

### 3.8 Two negative results, and what they do not license

Two registered checks returned against the reading they were built to support, and both are reported here rather than in a supplement.

First, the integrity branch cannot detect the shift it reads against at the registered pre-segment dates. The minimum detectable shift at 80 per cent power is 1.379453 at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, so its failure to fire is uninformative about the pre segment and may not be read as evidence that the segment is clean. Relatedly, and for the reason stated at section 2.7, the undocumented break scan's detection floor lies above the break it selected, and that break is not used anywhere in this paper.

Second, the second series does not admit the estimand on its own published rows. The Central Bank of Ireland file fails the reconciliation identity at 0.161905 of reporting dates the publisher's documentation does not cover on the first residual and 0.055556 on the second, both above the registered 5 per cent trigger, and the failing residuals are systematically signed, at a positive share of 0.224299 with a mean absolute residual of 9.290323 against a tolerance of 5.0. On this series the segmentation dimension that can be documented, the arrears duration buckets, is not the dimension the estimand splits on, and the dimension the estimand splits on, banks against non-banks, is the one the publisher never dates: zero sentences across the retrieved corpus carry all three tokens, so the registered admissibility condition is not satisfied.

## 4 Discussion

### 4.1 A ratio can be unreadable for reasons that are invisible in the ratio

A reader who doubts a published ratio formed from thousands of events will look first at the counts behind it, and here they are reassuring. That is the wrong check. Dispersion is the one quantity a large administrative table does not print: it cannot be recovered from the levels published, it does not fall as the cells fill, and it is not what a reader auditing a headline ratio has been taught to look for. On this series it is the whole of the distance between an interval that would settle the question and one that cannot, as section 3.5 records. Nor is that an artefact of the count variance function: the width floor still fails under a moving-block bootstrap that never uses one, at 0.28332 against 0.20, with the caveats stated at section 3.4.

Two further properties are invisible in the ratio and visible in the publisher's own documentation. Each label-stable segment asserts far less than the straddling contrast, so the headline compares across a definitional boundary rather than within one; and the instructions that date the move are prose attached to sheets rather than metadata attached to cells. Neither is concealed, and neither leaves any trace in the ratio: both require the reader to leave the table, read the notes and reconstruct a chronology before the number can be interpreted. The two defects are complementary rather than alternative: the documentary one fixes which span may be compared at all, and the statistical one decides whether the span that survives restriction can be read.

Section 1 sets out why none of the three established remedies reaches this case, and it is the excised bridge on which that bites. Each ^\[8,9,11,12\]^ needs a period reported on both bases, and no quarter of this return is so reported, so the only window in which the move could be estimated is the bridge, whose interval is [0.6891, 5.8286]; a comparability ratio whose interval includes 1.00 establishes no difference between the bases and cannot be used to adjust one to the other. The one remedy needing no overlap, a level-shift regressor fitted at the change, is not tested here and is recorded as a limitation at section 5. The evidence therefore cannot resolve the decision the contrast is quoted for, because the governing interval cannot separate the thresholds the ladder is built on under any dispersion choice the register enumerates. That is why the procedure returns UNDERPOWERED at step 1 rather than a small contrast or a null.

### 4.2 What the screen can be run on, and what the panel does not show

What the panel establishes is a property of the screen and not of published statistics: the screen was computable from published counts alone on 245 of the 246 assembled rows, the single exception carrying fewer than two complete calendar years, so it can be run wherever a producer has already released a count series. Quality frameworks for administrative statistics already treat the reporting procedures of contributing institutions as a source of error in their own right ^\[28\]^, formalised recently into a total data quality paradigm for statistics built on administrative sources ^\[29\]^. What a screening statistic adds is not an explanation of the variability those frameworks anticipate but a measure of its consequence for readability, at no further collection cost.

What the panel does not establish is how often this table's condition arises. The failures it records are mostly not the failure diagnosed here. The condition diagnosed on sheet 1.7, counts ample enough to permit a decisive interval with dispersion the constraint that fails, is the minority condition in this panel: it holds on the 23 rows retaining the arithmetic capacity to pass, and two of those 23 are the two books of the demonstration panel itself. The 222 fail because their counts alone are insufficient at Poisson dispersion, as section 3.7 records with the panel's composition and its event-floor marginal. The panel is a topic-specific assembly and not a sample of published statistics, so it carries no frequency and licenses no statement about tables in general.

Its recorded error direction is the one a user would choose: both of the screen's disagreements with a realised outcome predict failure against a realised pass, at the values given in section 3.7, and over-flagging costs a user a second look where under-flagging would let an unreadable series through unexamined.

### 4.3 What a producer of official statistics could publish

Five changes would repair this at the source, and none of the five requires new collection.

First, publish a dispersion statistic for each series, under a specification that is named and fixed rather than chosen after the fact. The qualification carries the recommendation, and this paper's own numbers are why: the dispersion of the primary series runs from 52.30107 to 1262.22175 across the eighteen cells of the derived grid, so a figure published without the specification that produced it would not be usable. The specification behind the screening statistic, at section 2.8, is one concrete candidate; any rule fixed in advance and published with the figure would serve, and a best-fitting one would not.

Second, date every definitional change to a quarter in machine-readable form, attached to the sheet and the cells it touches, rather than leaving it in a prose note row. Third, where a series straddles a documented change, publish the figures for each segment either side and mark the quarters over which the change phases in, so that a user is not forced to straddle to cover a span. Fourth, where a producer publishes a comparison or a derived ratio, publish beside it the interval its own variability implies; where levels and counts only are published, as here, the first of the five is what lets a user form that interval.

Fifth, and this is the one with a deadline, report a run of quarters on both the old and the new basis at the change, so that a comparability ratio can be estimated while the information needed to estimate it still exists. This is what the comparability literature assumes ^\[8\]^ ^\[10\]^, and it is the only one of the five that cannot be applied retrospectively: once the old basis stops being collected no later analysis recovers it, which is the position this paper is in at section 3.3.

None of the five is a new principle. Existing guidance on communicating quality, uncertainty and change asks producers to say what a change does to comparability ^\[30\]^, and the European quality and metadata framework asks the same of administrative and multi-source processes ^\[31\]^. The Code of Practice sets the same expectation for the statistics that fall under it ^\[19\]^; this paper does not assert that it binds this particular output, which is collected as a regulatory return, and cites it as the standard a United Kingdom producer is measured against rather than as an obligation established here. What is missing from all of them is the quantity that decides whether a change can be adjusted for at all. The screening statistic supplies the first of the five at no collection cost, and its recorded error direction is conservative.

## 5 Limitations

The second full application was attempted and is deleted on the documentation branch of the specification, on evidence rather than on a collection gap: 20 documents and 186 PDF pages were assembled, and 19 of 19 main quotations and 8 of 8 corroborating quotations were re-verified against the files on disk. The two findings that delete it are at section 3.8, and neither is a statement about the second publisher's subject matter. The consequence is that the demonstration set is one real series returning one terminal state. That is a limitation and not a result: the procedure's behaviour on real data is evidenced once, and everything else reported here about that behaviour comes from constructed panels and from the screening primitive.

Two registered claims are dropped rather than reported. The first is arithmetic, an implication of two registered constants; it belongs in Methods, where section 2.4 states it and labels it structurally empty, and no count is reported for the cell it concerns. The second is the undocumented break scan, dropped under its own registered drop condition, for the reason printed at section 2.7: its detection floor lies above the break it selected, so that break is not used anywhere in this paper.

Two claims are reported as weakened, and both are stated in their weakened form wherever they appear. The dispersion is not only a pandemic artefact, at 152.79, but the excess is materially sensitive to trend specification. Separately, no cell of the variant space rescues the comparison, but the smallest standard error over the 2,754 cells of that space is 0.3397, above the width floor yet far below the realised value, and the claim is weakened on that ground. A third result is likewise weakened: the regulated book is not an outlier of the national-grain subset, at a headroom of 0.293119 and a rank of 6 of 13, but that rank moves by more than two positions when one publisher's series are removed.

The screening panel bounds what the screen may be said to show. It is an assembly of published possession and foreclosure series rather than a sample of published statistics, its composition is reported at section 2.8, and what it yields are counts about the screen: they establish that the screen can be run on published counts alone, and not how often the condition diagnosed on this table arises elsewhere, which on this panel is the minority case. The allowance each series is compared against also carries two constants taken from the primary estimand and held fixed for every series screened, so the screen is calibrated to one design and transported unchanged.

One alternative to excision is untested. A level-shift regressor fitted at the documented change is the only established remedy that does not require a period observed on both bases, and this paper neither fits one nor reports what it would give; the reasons the other remedies do not apply are at section 4.1, and this one is left open.

The floors are functions of the decision rather than universal constants. The width floor of 0.20 exists to separate 1.50 from 2.20, and a user whose decision needs less resolution faces a weaker floor; framed as an equivalence test, the resolution required is a property of the question rather than of the data ^\[32\]^. That does not rescue this comparison, because the bound ratio exceeds 2.20 under every dispersion choice enumerated. The procedure also cannot separate a change in a reporting perimeter from any change in conduct that coincides with it, and no window restriction can, so restriction removes real signal along with contamination. Nor is the integrity branch's silence evidence of anything: as section 3.8 records, it cannot detect the shift it reads against at the registered pre-segment dates. Finally, and centrally, no claim is made here about mortgage conduct regulation in any jurisdiction. The subject is whether a published number can be read, and the finding is that this one cannot be read as it appears.

## 6 Conclusion

The paper neither replaces the contrast with a smaller one nor withdraws it. The excised bridge is undecided, at a bridge contrast of 2.004041 with a governing 95 per cent interval of [0.6891, 5.8286] that includes 1.00 and a lower bound below 0.90; and withdrawing the contrast as a measurement artefact is not licensed either, because of the three registered reclassification conditions the first two hold and the third fails. Section 3.3 gives both with the bounds they turn on.

What the paper delivers is that diagnosis and a transportable artefact. The procedure is one module with no series-specific branch: a scan for seven publisher and sheet identifiers returns zero matches across 690 executable lines, the sha256 is identical before and after every run, all five terminal states are reachable, and eight of eight controls pass. It returns COLLAPSES on a panel whose contrast is false by construction, SURVIVES at 21 of 21 seeds on a panel whose true stable contrast is 5.000000, and, on the two controls built to test its attribution, names as failing the floor that fails.

The general lesson is small and uncomfortable. A headline ratio computed from thousands of events, on a table maintained to a high standard by two public bodies, can still be unreadable, and the quantity that decides whether it is readable is not published beside it. The remedy sits with the producer. The screening count reported here shows that the screen can be formed on published counts alone; it does not establish how often this table's condition arises elsewhere, and on the panel assembled here that condition is the minority one.

## Data and code availability

The analysis uses published administrative sources only: the FCA and Bank of England Mortgage Lenders and Administrators Return, the published count series that make up the screening panel described at section 2.8, and the Central Bank of Ireland documentation corpus and data tables described at sections 3.8 and 5. No confidential or licensed microdata are used. The analysis code, the pre-registered attack register and its amendments, the certification records, the Methods-to-code map and the machine-readable results object from which every figure quoted here is drawn will be deposited in a public repository under a permanent identifier at acceptance, the procedure as a single module with its recorded sha256, so that a reader can confirm that the version producing the reported results is the version released.

## References

[1] Financial Conduct Authority and Bank of England (2021) Mortgage Lenders and Administrators Return: Technical Notes. London: Financial Conduct Authority. Available at: https://www.fca.org.uk/publication/data/mlar-statistics-technical-notes.pdf (accessed 1 August 2026).

[2] Buchak, G., Matvos, G., Piskorski, T. and Seru, A. (2018) Fintech, regulatory arbitrage, and the rise of shadow banks. Journal of Financial Economics, 130(3), pp. 453-483. doi: 10.1016/j.jfineco.2018.03.011.

[3] Aron, J. and Muellbauer, J. (2016) Modelling and forecasting mortgage delinquency and foreclosure in the UK. Journal of Urban Economics, 94, pp. 32-53.

[4] Altman, D. G. and Bland, J. M. (1995) Statistics notes: absence of evidence is not evidence of absence. BMJ, 311(7003), p. 485.

[5] Hoenig, J. M. and Heisey, D. M. (2001) The abuse of power: the pervasive fallacy of power calculations for data analysis. The American Statistician, 55(1), pp. 19-24. doi: 10.1198/000313001300339897.

[6] Signorini, D. F. (1991) Sample size for Poisson regression. Biometrika, 78(2), pp. 446-450.

[7] Wedderburn, R. W. M. (1974) Quasi-likelihood functions, generalized linear models, and the Gauss-Newton method. Biometrika, 61(3), pp. 439-447. doi: 10.1093/biomet/61.3.439.

[8] Anderson, R. N., Minino, A. M., Hoyert, D. L. and Rosenberg, H. M. (2001) Comparability of cause of death between ICD-9 and ICD-10: preliminary estimates. National Vital Statistics Reports, 49(2). Hyattsville, MD: National Center for Health Statistics.

[9] Chen, H.-S., Zeichner, S., Anderson, R. N., Espey, D. K., Kim, H.-J. and Feuer, E. J. (2020) The joinpoint-jump and joinpoint-comparability ratio model for trend analysis with applications to coding changes in health statistics. Journal of Official Statistics, 36(1), pp. 49-62. doi: 10.2478/jos-2020-0003.

[10] van den Brakel, J. A., Smith, P. A. and Compton, S. (2008) Quality procedures for survey transitions: experiments, time series and discontinuities. Survey Research Methods, 2(3), pp. 123-141.

[11] van den Brakel, J. and Roels, J. (2010) Intervention analysis with state-space models to estimate discontinuities due to a survey redesign. The Annals of Applied Statistics, 4(2), pp. 1105-1138. doi: 10.1214/09-AOAS305.

[12] Smith, P. A., van den Brakel, J. and Horsfield, G. (2024) Estimation of discontinuities from the introduction of tablet based data collection on the International Passenger Survey. Journal of Official Statistics, 40(4), pp. 748-782. doi: 10.1177/0282423X241275836.

[13] von Bromssen, C., Folster, J., Futter, M. and McEwan, K. (2018) Statistical models for evaluating suspected artefacts in long-term environmental monitoring data. Environmental Monitoring and Assessment, 190, article 558. doi: 10.1007/s10661-018-6900-3.

[14] Zhang, L.-C. (2012) Topics of statistical theory for register-based statistics and data integration. Statistica Neerlandica, 66(1), pp. 41-63. doi: 10.1111/j.1467-9574.2011.00508.x.

[15] Reid, G., Zabala, F. and Holmberg, A. (2017) Extending TSE to administrative data: a quality framework and case studies from Stats NZ. Journal of Official Statistics, 33(2), pp. 477-511.

[16] McCrary, J. (2008) Manipulation of the running variable in the regression discontinuity design: a density test. Journal of Econometrics, 142(2), pp. 698-714. doi: 10.1016/j.jeconom.2007.05.005.

[17] Office for Statistics Regulation (n.d.) The quality of police recorded crime statistics for England and Wales. Systemic review. London: Office for Statistics Regulation.

[18] Ministry of Housing, Communities and Local Government (2018) Changes to statutory homelessness statistics: user note. London: Ministry of Housing, Communities and Local Government.

[19] UK Statistics Authority (2018) Code of Practice for Statistics: ensuring official statistics serve the public, Edition 2.0. London: UK Statistics Authority. Available at: https://code.statisticsauthority.gov.uk/wp-content/uploads/2018/02/Code-of-Practice-for-Statistics.pdf (accessed 1 August 2026).

[20] European Central Bank (2024) Manual on MFI balance sheet statistics. Frankfurt am Main: European Central Bank.

[21] Ver Hoef, J. M. and Boveng, P. L. (2007) Quasi-Poisson vs. negative binomial regression: how should we model overdispersed count data? Ecology, 88(11), pp. 2766-2772. doi: 10.1890/07-0043.1.

[22] Shieh, G. (2001) Sample size calculations for logistic and Poisson regression models. Biometrika, 88(4), pp. 1193-1199.

[23] McCullagh, P. and Nelder, J. A. (1989) Generalized Linear Models, 2nd edn. London: Chapman and Hall.

[24] Breslow, N. E. (1984) Extra-Poisson variation in log-linear models. Journal of the Royal Statistical Society, Series C (Applied Statistics), 33(1), pp. 38-44. doi: 10.2307/2347661.

[25] Cameron, A. C. and Trivedi, P. K. (1990) Regression-based tests for overdispersion in the Poisson model. Journal of Econometrics, 46(3), pp. 347-364.

[26] Findley, D. F., Monsell, B. C., Bell, W. R., Otto, M. C. and Chen, B.-C. (1998) New capabilities and methods of the X-12-ARIMA seasonal-adjustment program. Journal of Business and Economic Statistics, 16(2), pp. 127-152. doi: 10.1080/07350015.1998.10524743.

[27] Bai, J. and Perron, P. (1998) Estimating and testing linear models with multiple structural changes. Econometrica, 66(1), pp. 47-78.

[28] Groen, J. A. (2012) Sources of error in survey and administrative data: the importance of reporting procedures. Journal of Official Statistics, 28(2), pp. 173-198.

[29] Berzofsky, M. E., Liao, D., Barnett-Ryan, C. and Smith, E. L. (2025) A total data quality paradigm for official statistics based on administrative data. Statistical Journal of the IAOS, 41(2), pp. 205-215. doi: 10.1177/18747655251337671.

[30] Government Analysis Function (2018) Communicating quality, uncertainty and change. London: Government Statistical Service.

[31] Eurostat (2020) European Statistical System handbook for quality and metadata reports, 2020 edition. Luxembourg: Publications Office of the European Union. Publication code KS-GQ-19-006.

[32] Lakens, D. (2017) Equivalence tests: a practical primer for t tests, correlations, and meta-analyses. Social Psychological and Personality Science, 8(4), pp. 355-362. doi: 10.1177/1948550617697177.
