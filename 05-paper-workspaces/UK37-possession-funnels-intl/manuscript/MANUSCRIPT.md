# A Published Contrast That Cannot Be Read: Dispersion Rather Than Thin Counts in an Official Arrears and Possessions Table, and a Documentation-First Restriction Procedure

Target journal: Statistical Journal of the IAOS (fallback: Data and Policy)
Manuscript type: Research article

Kieran Zhane

Independent Author

kieranzhane@gmail.com

## Abstract

A published FCA and Bank of England table, MLAR sheet 1.7, asserts a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025. The arithmetic is sound and the eight adjudicating cells each carry thousands of possessions, yet the contrast cannot be read as it appears. With the contaminated window excised, the standard error of the log stable contrast is 0.786018 against a threshold of 0.20; the counts alone would give 0.0470. The binding constraint is dispersion, at 280.05 against an allowance of 18.13, and it is not only a pandemic artefact, at 152.79 in the earlier window, though that excess is materially sensitive to trend specification and reported as weakened. A documentation-first restriction procedure returns UNDERPOWERED at step 1 on the width floor, a statement about the interval the series supports, not about sample size. Across 690 executable lines it carries no series-specific branch, returning COLLAPSES on a panel false by construction and SURVIVES at 21 of 21 seeds on one built true. Its screening primitive records 245 of 245 computed published series failing the width floor, 222 of them unable to pass at any dispersion. No conclusion about conduct regulation follows.

## Keywords

official statistics; administrative data quality; comparability over time; overdispersion; design-based power

## 1 Introduction

Sheet 1.7 of the Mortgage Lenders and Administrators Return, published by the Financial Conduct Authority and the Bank of England, reports accounts in arrears and properties taken into possession each quarter, for regulated and for non-regulated residential lending separately ^\[1\]^. A reader who sets one book's change in possessions per arrears case against the other's over 2009 to 2025 obtains a compression contrast of 5.6965. Nothing in that arithmetic is wrong, the eight cells that adjudicate the comparison each carry thousands of possessions, and the question is reasonable: whether lending inside a conduct perimeter converts distress into dispossession differently from lending outside it is a live research object ^\[2\]^, on the series United Kingdom work on mortgage distress uses ^\[3\]^. The return is doing what it was built to do; the failure is not in the table but in the inference it invites.

This paper therefore reaches no conclusion about whether conduct regulation compressed the funnel. It reports neither a small effect nor an absent one, but that the series cannot resolve the question at any width at which an answer would be worth stating, a property of the series and not of the analyst's sample. Absence of evidence is not evidence of absence ^\[4\]^, and what a design can resolve must be established from the variance the data carry rather than backwards from a completed test ^\[5\]^. What follows is a design-based statement about the interval the series supports, taking the observed dispersion as an input as a power calculation for count regression is built to do ^\[6\]^, not retrospective observed power.

The first part of the diagnosis is documentary. The publisher's own note rows carry at least nine dated reporting instructions, two of which land on sheet 1.7 or inside an endpoint year of the comparison, and a second documented change sits inside its terminal endpoint year, at 2025Q2. A contrast computed straight across that window straddles a definitional move, and each label-stable segment asserts far less, at 1.687458 before the documented change and 1.684499 after it. The second part is that excision does not rescue it. The standard error of the log stable contrast is 0.786018 against a threshold of 0.20, while the counts alone would give 0.0470. The binding constraint is dispersion, at 280.05 against an allowance of 18.13, estimated on the quasi-likelihood variance function ^\[7\]^. Nor is the dispersion only a pandemic artefact, at 152.79 in the earlier window, although that excess is materially sensitive to trend specification and we report it as weakened. Nor can the excised window be bridged: the bridge contrast is 2.004041 with a governing 95 per cent interval, [0.6891, 5.8286], that includes 1.00.

The contribution is that diagnosis and the procedure that delivers it, not a verdict on mortgage conduct regulation. It is documentation-first: it asks in a fixed order whether the producer's metadata dates a definitional move inside the comparison window, and then whether what survives restriction can be read at all, against floors fixed before any interval is inspected. On this series it returns UNDERPOWERED at step 1, on the width floor, under both dispersion specifications. It is transportable rather than a description of one analysis: one module with no series-specific branch, at zero matches across 690 executable lines, and eight of eight controls passing. It returns COLLAPSES on a panel whose contrast is false by construction and SURVIVES at 21 of 21 seeds on one whose true stable contrast is 5.000000. Its screening primitive needs only published counts: reported as a count, 245 of 245 computed published series fail the width floor, 222 of them unable to pass at any dispersion.

Official statistics has a mature programme for this class of problem, and it is one of estimation and adjustment: comparability ratios measure a coding change so that a series can be read across it ^\[8\]^, and models embedding a jump in a continuous trend are their modern form ^\[9\]^. Survey transitions are handled by parallel runs whose design question is the power to detect the discontinuity ^\[10\]^, or, without one, by intervention analysis in a state-space model ^\[11,12\]^. The programme has an edge rarely made the headline: a level shift coinciding with a slower trend cannot be separated from it, and adjustment can leave a series that no longer supports trend analysis ^\[13\]^. Whether an administrative source can bear a given comparison is likewise an established research question rather than a complaint ^\[14,15\]^. What is missing is the case in which the discontinuity cannot be estimated well enough to license any adjustment, and a rule that says so first, in the form of a density test for when a discontinuity may not be given a causal reading ^\[16\]^, applied to a definitional one, and what police recorded crime ^\[17\]^ and statutory homelessness ^\[18\]^ each lacked.

Three limits are stated here rather than at the end. The demonstration set is one real series returning one terminal state. A second full application was attempted and is deleted on the documentation branch of the specification, on evidence rather than on a collection gap. And withdrawing the contrast as a measurement artefact is not licensed either: of the three registered reclassification conditions the first two hold and the third fails. The recommendation is therefore addressed to the producer. The Code of Practice for Statistics already requires that users be told the nature and extent of a change and be given a consistent series where possible ^\[19\]^, which euro area monetary statistics discharge in published reclassification adjustments ^\[20\]^.

## 2 Data and methods

### 2.1 The published return, and what is read from it

The primary series is the Mortgage Lenders and Administrators Return published jointly by the Financial Conduct Authority and the Bank of England, in its detailed long run tables workbook, sheet 1.7 ^\[1\]^. That sheet separates the two supervisory books into sections: section A carries regulated lending and section B carries non-regulated lending. Two items are read. Item 29 is new possessions in the quarter, a flow. Item 5 is the number of accounts in arrears of at least 1.5 per cent of the balance, a stock. The workbook is quarterly from 2007Q1 to 2026Q1 and this paper uses 2009 to 2025. The file on disk has sha256 `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`.

The panel is not re-derived here. It is assembled by the loader the earlier adjudicated work used, `code/v2r2/r2common.py mlar_panel()`, and wrapped for the procedure by `code/meas/panels.py ew_panel()`. The annual numerator is the four quarterly values of item 29 summed over the calendar year; the annual denominator is the mean of the four quarter end values of item 5. The publisher's own note rows are read mechanically rather than by hand, by `code/meas/build.py notes_rows()` and `workbook_text_cells()`, and enumerated into dated reporting instructions by `code/meas/atk_a.py enumerate_notes()` and `m6()`; the note falling inside the terminal endpoint year is isolated by `m7()`. Every dated change the procedure may use is held in one object, `code/meas/panels.py EW_CHRONOLOGY`, carrying the window moving changes, the integrity candidates, the excluded endpoint years, the publication lag buffer and the break set.

### 2.2 The estimand, at two levels

For book $b$ in {R, N}, with count numerator $P$ and count denominator $A$ at annual grain,

$$ I_{b,y} \;=\; \frac{P_{b,y}}{A_{b,y}}, \qquad C_b(y_0,y_1) \;=\; \frac{I_{b,y_0}}{I_{b,y_1}}, \qquad \rho(y_0,y_1) \;=\; \frac{C_R(y_0,y_1)}{C_N(y_0,y_1)} . $$

$I$ is possessions per arrears case. $C_b$ is the compression of book $b$ across the two years, the factor by which its possessions per arrears case has fallen. $\rho$ is the ratio of the two compressions, and it is what a reader obtains on comparing the two sections of sheet 1.7 across the full window. These are computed by `code/meas/meascore.py rho_of()` within `variant()`.

This paper claims no value for $\rho$. Its estimand is the restriction procedure itself, a verdict function returning exactly one of SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED and UNDECIDABLE, together with the segment statistics, the excised bridge, the tiling residual, the dispersion estimate, the floors and the reason for the verdict. The procedure is `code/meas/meascore.py run_procedure()`.

### 2.3 The restriction procedure

The procedure is documentation-first. Windows are fixed by the publisher's own dated changes and by nothing else, at `code/meas/meascore.py segment()`. On this return that gives a base year of 2009, a pre segment ending 2015, a post segment beginning 2018 and a terminal year of 2025, with the first documented window moving change at 2016Q1, the last at 2016Q3, a publication lag buffer of 6 quarters and endpoint years 2016, 2017, 2020 and 2021 excluded. The span between 2015 and 2018 is excised as the bridge, so the eight adjudicating cells are the two books at 2009, 2015, 2018 and 2025.

The tiling identity, that $\rho_{\text{full}}$ equals the product of the pre, bridge and post contrasts, is checked to a log residual below $10^{-9}$ in `code/meas/meascore.py variant()`; a larger residual voids the run. The clean evidence is then carried across the claimed span without either crediting or debiting the excised bridge,

$$ \ln \rho_{\text{stable}} \;=\; k\left(\ln \rho_{\text{pre}} + \ln \rho_{\text{post}}\right), \qquad k \;=\; \frac{S}{L_{\text{pre}} + L_{\text{post}}}, $$

with $S$ the full span in years; $k$ is 1.230769 on this segmentation. The interval is analytic,

$$ \mathrm{SE}\!\left(\ln \rho_{\text{stable}}\right) \;=\; k\sqrt{\phi \sum_{i=1}^{8} \frac{1}{P_i}} , $$

with a negative binomial Monte Carlo alternative computed when any adjudicating count is small ^\[21\]^, which governs whenever it is the wider of the two.

Three power floors are evaluated before any interpretation, in `variant()`: an event floor of 25 on every adjudicating numerator cell, a denominator floor of 500 on every adjudicating denominator cell, and a width floor requiring the standard error of the log stable contrast to be at or below 0.20 and, when that passes, the governing interval's upper-to-lower bound ratio to be at or below 2.20. These are design quantities of the kind a sample size calculation for a count model fixes in advance ^\[6,22\]^, and each is fixed before any interval is inspected. Failure of any floor on the primary variant returns UNDERPOWERED at step 1 and stops the run, with one exception in one direction only: an informative non primary variant returning COLLAPSES still forces COLLAPSES. The decision ladder, `code/meas/meascore.py decide()`, then reads the 95 per cent lower bound against thresholds of 2.20 and 1.50, subject to downgrade only conditions including a segment floor of 1.20 and any informative non primary variant returning a lower band.

### 2.4 The three floors are not independent

This subsection is arithmetic and not a finding. Because $\sum_i 1/P_i$ is at least $1/P_{\min}$, a width floor pass implies $k^2\phi/P_{\min} \le 0.04$, that is

$$ P_{\min} \;\ge\; 25\,\phi\,k^2 . $$

On every panel $k$ is at least 1, since the claimed span is at least as long as the two segments it contains. Whenever the product $\phi k^2$ is at least 1, therefore, a width floor pass already implies an event floor pass, and the cell in which the event floor fails while the width floor passes is structurally empty rather than empirically empty. No count is reported for that cell anywhere in this paper and no result is read off it. Both floors are evaluated in the same function, `code/meas/meascore.py variant()`.

### 2.5 The dispersion estimator

Dispersion is estimated from the series and never assumed. $\phi$ is a quasi Poisson overdispersion, the Pearson chi square over residual degrees of freedom ^\[23\]^ from a log link Poisson generalised linear model fitted to each book's quarterly count numerator over the two retained segments, taking the larger of the two book values: `code/meas/meascore.py pois_phi()`, `design()` and `phi_cell()`. Extra-Poisson variation of this kind is a familiar property of aggregated administrative counts ^\[24\]^, it is detectable by construction rather than assumed away ^\[25\]^, and the quasi-likelihood treatment is preferred here to a fully parametric one because it reads the observed variance function rather than imposing a mean-variance law ^\[7,21\]^. Two specifications are primary, both quarterly and both carrying seasonal indicators rather than a seasonal adjustment filter ^\[26\]^, at `phi_primary()`: one adds an indicator for the post bridge block and gives 280.05281, the other is the literal linear trend and gives 292.76921.

A derived grid over grain, seasonal treatment, trend form and cross book aggregation is enumerated from the module's own `PHI_GRID_PARAMS` by `phi_grid()`, giving the eighteen cells scored at `code/meas/atk_b.py m14()`; sensitivity of the estimate to trend specification within segments is scored at `m15()`. The allowance against which any estimate is read is the largest dispersion the observed counts can carry while still meeting the width floor,

$$ \phi_{\max} \;=\; \frac{(0.20/k)^2}{\sum_i 1/P_i}, \qquad H \;=\; \frac{\phi_{\max}}{\phi} , $$

reported by `variant()` as `phi_max_realised` and `H_realised`. On these eight counts the allowance is 18.132.

### 2.6 The variant grid, derived rather than hand listed

`run_procedure()` computes four registered variants, V1 to V4, which move the pre segment endpoint, the post segment base and the stock convention. Those four are the procedure's own grid and are not the candidate space. The candidate space is derived from the implementation's parameters by `code/meas/atk_b.py derived_window_space()`, which reads the admissible pre ends, post bases, terminal years and stock conventions off `segment()` and `book_year()` and crosses them with the dispersion grid, giving 2,754 cells at `m16()`.

### 2.7 The break scan, and why no data driven break is used

An undocumented break scan is permitted to downgrade a verdict and is never permitted to relocate a window or to upgrade one, at `code/meas/meascore.py break_search()` with `level_shift()`, on the standard treatment of level shifts at unknown dates ^\[27\]^. Its detection floor was calibrated against its own null by a planted shift ladder at `code/meas/rereg.py m25()`, `m25_ladder()` and `_null()`, and the registered mandatory statement is due and printed here: the undocumented break scan's detection floor lies above the break it selected, since the smallest planted shift the ladder tests, 0.5 log points, exceeds the observed maximum absolute difference of 0.41044, so the break the scan selected may not be used anywhere in this paper, and it is not used. Every window used here is consequently fixed by the publisher's documentation alone.

### 2.8 The screening primitive

The screening statistic, named `H_screen_at_phi_screen`, is computed from one published quarterly count series and from nothing else, at `code/meas/meascore.py h_screen()`, whose signature accepts a single argument and admits no segmentation, documentation or second-book argument, a property checked mechanically by reading that signature at `code/meas/atk_c.py m27()`. The function fits a log link Poisson model with a linear trend and three quarterly indicators, takes the dispersion as Pearson chi square over residual degrees of freedom through `pois_phi()`, forms the inverse count sum on the first and last complete calendar years, converts the width floor into a dispersion allowance at a fixed carrying factor of 1.230769, and returns the ratio of allowance to estimated dispersion. A value at or above 1 means the series has the arithmetic capacity to carry an interval narrow enough to decide; below 1 it does not, whatever the point estimate may be.

A second column, `H_screen_at_phi_min_grid`, is the same headroom evaluated at the minimum of the dispersion grid rather than at the screening dispersion, at `code/meas/build.py screen_row()`. The two are separate statistics and are never interchangeable; the screening counts reported below are on `H_screen_at_phi_min_grid`. The screening panel is every published possession or foreclosure count series on disk carrying at least twelve positive quarters, assembled by `code/meas/build.py screening_series()` from the two return books, the Ministry of Justice mortgage and landlord possession court files, the Consejo General del Poder Judicial series on the effect of the crisis, the Instituto Nacional de Estadistica tables on mortgage enforcement, and the Central Bank of Ireland residential mortgage arrears and repossessions file. It is counted at `code/meas/atk_c.py m34()` and ranked within its national grain subset at `m35()`.

### 2.9 Determinism, admissibility and provenance

Seed 0 throughout, one shared virtual environment, no package installation, and every figure computed rather than illustrated. The procedure is inadmissible on any series until control A returns COLLAPSES, control B returns SURVIVES and controls C1 and C2 return UNDERPOWERED, each through the same code path with nothing changed; the synthetic panels are built at `code/meas/build.py` and `code/meas/rereg.py` and executed by `run_measurement.py main()` and `run_rereg.py main()`. The module audit, covering the sha256 of the procedure before and after every run, its executable line count, the reachability of all five terminal states and the token scan for series specific branching, is `code/meas/atk_c.py m26()` with `executable_lines()` and `sha256_of()`. The authoritative object is `results/measurement_final.json`, whose sources field names the three runs it composes and the rows each governs.

## 3 Results

### 3.1 The contrast as published

A published FCA and Bank of England table, MLAR sheet 1.7, asserts a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025. Recomputation under the registered convention reproduces the published quantity exactly, at 5.696531 to full precision, so nothing in what follows turns on a disagreement about arithmetic. The contrast is the quantity a reader of the table would form. The question this section answers is not whether the number is correctly computed from the published rows, but whether it can be read as it appears.

### 3.2 The cells behind the contrast

The eight adjudicating cells each carry thousands of possessions. Table 1 gives them. The smallest possession count in the comparison is 2,973 and the smallest arrears denominator is 39,076.75. Whatever prevents the contrast from being read, it is not a shortage of events.

Table 1. The eight adjudicating cells of the headline comparison, as the registered convention forms them.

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

Withdrawing the contrast as a measurement artefact is not licensed either. Of the three registered reclassification conditions the first two hold and the third fails, at a bridge lower bound of 0.732701 under the registered dispersion and 0.670966 under the governing one, with the segment floor cleared at 1.684499, so the failure is the one the claim is about rather than an incidental one.

### 3.4 The verdict, and the floor it is returned on

A documentation-first restriction procedure returns UNDERPOWERED at step 1, on the width floor, under both dispersion specifications. The width floor fails: the standard error of the log stable contrast is 0.786018 against a threshold of 0.20. The result does not depend on which of the two admissible dispersion specifications is taken, at 280.05281 under the segment specification and 292.76921 under the literal one. UNDERPOWERED is not a rejection of the published contrast. It is the procedure declining to adjudicate a quantity whose interval is too wide for any band of the ladder to be reached, and the return is made at step 1, where the register places the power floor, so no later step of the procedure is reached on this series.

The consequence is that the interval cannot do the work the table is read as doing. The governing interval on the stable contrast has an upper-to-lower bound ratio above 2.20 under every dispersion choice the register enumerates, at 21.78435, 517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of 1.50 and 2.20. An interval that cannot distinguish a modest contrast from a substantive one cannot license the published reading, whatever the point estimate.

### 3.5 The failure is dispersion and not counts

The failure is not a small-numbers problem: the counts alone would give a standard error of 0.0470, since the summed inverse counts over the eight adjudicating cells are 0.001456372. Against that figure of 0.0470, the realised standard error is 0.7860. The binding constraint is dispersion rather than thin counts, at 280.05 against an allowance of 18.13.

The dispersion is not only a pandemic artefact. Fitted over the pre-window alone it stands at 152.79, against the same allowance of 18.13, but the excess is materially sensitive to trend specification and this is reported as weakened. Nor is the failure an artefact of the particular cut taken. No cell of the variant space rescues the comparison, but the smallest standard error over that space is 0.3397, itself above the width floor, and this too is reported as weakened; the space contains 2,754 cells, and the four variants that could be listed by hand are not that space.

### 3.6 What the procedure can return

An UNDERPOWERED return is only informative if the procedure can return the other states. It can. The procedure is one module with no series-specific branch: zero matches across 690 executable lines, a sha256 identical before and after every run, all five terminal states reachable, and eight of eight controls passing.

On a panel whose contrast is false by construction, the procedure returns COLLAPSES. On a panel whose true stable contrast is 5.000000, at least twice the SURVIVES threshold, and whose cells are fat enough that the width floor passes at every seed, the procedure returns SURVIVES at 21 of 21 seeds, with lower bounds from 3.997172 to 4.860641. It also attributes its failures to the right floor. The power floor overrides a favourable truth at two different floors: the width-floor control fails exactly the width floor at 21 of 21 seeds with the event floor never firing, at 0 of 21 against a tolerance of 2, and the event-floor control fails the event floor at 21 of 21 against a required 19. Registration alone is no protection here, since a positive control can be registered with the confound running in the wrong direction and still pass, at a measured crossing of 1.000000.

### 3.7 The screening primitive and the panel

The screening statistic, computed from a published quarterly count series alone by a function whose signature accepts no segmentation, documentation or second-book argument, agrees with the realised width-floor outcome on both series of the demonstration set, returning H_screen_at_phi_screen of 0.041911 and 0.104149, and differs by 6.49 per cent across the registered comparability pair. Because the statistic reads nothing but the counts, it can be formed wherever a published quarterly count series exists, and it does not require the segmentation and documentation evidence that the full procedure consumes.

Applied to the assembled panel, the screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion and 23 retaining the arithmetic capacity to pass. One assembled series was not computed, the Ministry of Justice series for mortgage repossessions at the Mayors and City of London Court, which carries fewer than two complete calendar years. Within the thirteen national-grain series of the panel the primary regulated book's dispersion headroom at the most favourable defensible specification, H_screen_at_phi_min_grid, is 0.293119, ranking 6 of 13 and sitting inside the panel's Tukey fence of [-0.499184, 0.943765], so it is not an outlier of that subset; but its rank moves by more than two positions when the Central Bank of Ireland series are removed, so this is reported as weakened.

The width floor and not the denominator floor is the binding constraint: the cell in which the denominator floor fails while the width floor passes is empty on evidence, and the width floor is the sole failing floor for 146 of the 246 rows read, those rows being the 245 computed screening series plus one demonstration row. The denominator floor was evaluable on only 3 rows.

### 3.8 Two negative results, and what they do not license

Two registered checks returned against the reading they were built to support, and both are reported here rather than in a supplement.

First, the integrity branch cannot detect the shift it reads against at the registered pre-segment dates. The minimum detectable shift at 80 per cent power is 1.379453 at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, so its failure to fire is uninformative about the pre segment and may not be read as evidence that the segment is clean. Relatedly, and for the reason stated at section 2.7, the undocumented break scan's detection floor lies above the break it selected, and that break is not used anywhere in this paper.

Second, the second series does not admit the estimand on its own published rows. The Central Bank of Ireland file fails the reconciliation identity at 0.161905 of reporting dates the publisher's documentation does not cover on the first residual and 0.055556 on the second, both above the registered 5 per cent trigger, and the failing residuals are systematically signed, at a positive share of 0.224299 with a mean absolute residual of 9.290323 against a tolerance of 5.0. On this series the segmentation dimension that can be documented, the arrears duration buckets, is not the dimension the estimand splits on, and the dimension the estimand splits on, banks against non-banks, is the one the publisher never dates: zero sentences across the retrieved corpus carry all three tokens, so the registered admissibility condition is not satisfied.

## 4 Discussion

### 4.1 A ratio can be unreadable for reasons that are invisible in the ratio

A reader who doubts a published ratio formed from thousands of events will look first at the counts behind it, and here they are reassuring. That is the wrong check. Dispersion is the one quantity a large administrative table does not print: it cannot be recovered from the levels published, it does not fall as the cells fill, and it is not what a reader auditing a headline ratio has been taught to look for. On this series it is the whole of the distance between an interval that would settle the question and one that cannot, since the binding constraint is dispersion rather than thin counts, at 280.05 against an allowance of 18.13, where the counts alone would give a standard error of 0.0470.

Two further properties are invisible in the ratio and visible in the publisher's own documentation. Each label-stable segment asserts far less than the straddling contrast, at 1.687458 before the documented change and 1.684499 after it, so the headline compares across a definitional boundary rather than within one; and the instructions that date the move are prose attached to sheets rather than metadata attached to cells. Neither property is concealed, and neither leaves any trace in the ratio: both require the reader to leave the table, read the notes and reconstruct a chronology before the number can be interpreted. The two defects are complementary rather than alternative. The documentary one fixes which span may be compared at all; the statistical one decides whether the span that survives restriction can be read. A diagnostic that tested only the first would restrict the window and then report the restricted contrast as though restriction had made it legible, and one that tested only the second would price the uncertainty of a quantity that straddles a definitional move.

The consequence is that the evidence cannot resolve the decision the contrast is quoted for, because the governing interval cannot separate the thresholds the ladder is built on under any dispersion choice the register enumerates, as section 3.4 records. That is why the procedure returns UNDERPOWERED at step 1 rather than a small contrast or a null.

### 4.2 The condition is not peculiar to one table

The screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion. The statistic behind that count is computed from a published quarterly count series alone by a function whose signature accepts no segmentation, documentation or second-book argument, so the screen can be run wherever a producer has already released a count series, at no further collection cost. Quality frameworks for administrative statistics already treat the reporting procedures of contributing institutions as a source of error in their own right ^\[28\]^, and recent work formalises that into a total data quality paradigm for official statistics built on administrative sources ^\[29\]^. What the count adds is not an explanation of the variability those frameworks anticipate but a measure of its consequence for readability, computed on the published series themselves. It is also, on the evidence assembled here, the constraint that decides: as section 3.7 records, it is the width floor and not the denominator floor that fails, and no series in the panel is rescued by the counts it carries.

### 4.3 What a producer of official statistics could publish

Four changes would repair this at the source, each cheap relative to the collection already done. First, publish a dispersion statistic for each series, or the disaggregation from which a user can estimate one; a table that prints levels and counts invites the sample-size check and forecloses the check that binds. Second, date every definitional change to a quarter in machine-readable form, attached to the sheet and the cells it touches, rather than leaving it in a prose note row. Third, where a series straddles a documented change, publish the figures for each segment either side of it and mark the quarters over which the change phases in, so that a user is not forced to straddle in order to cover a span. Fourth, do not print a headline contrast alone: publish beside it the interval that the producer's own variability implies. None of the four is a new principle. Existing guidance on communicating quality, uncertainty and change asks producers to say what a change does to comparability ^\[30\]^, the European quality and metadata reporting framework asks the same of administrative and multi-source processes ^\[31\]^, and the Code of Practice already requires that users be told the nature and extent of a change ^\[19\]^. What is missing is the quantity that decides whether the change can be adjusted for at all. The screening statistic used here is one way to supply the first and the fourth of the four, since it is computable from a count series the producer has already released.

## 5 Limitations

The second full application was attempted and is deleted on the documentation branch of the specification, on evidence rather than on a collection gap: 20 documents and 186 PDF pages were assembled, and 19 of 19 main quotations and 8 of 8 corroborating quotations were re-verified against the files on disk. The two findings that delete it are reported at section 3.8, and neither is a statement about the second publisher's subject matter. The consequence for this paper is that the demonstration set is one real series returning one terminal state. That is a limitation and not a result. The procedure's behaviour on real data is evidenced once, and everything else reported here about that behaviour comes from constructed panels and from the screening primitive.

Two registered claims are dropped rather than reported. The first is arithmetic, an implication of two registered constants; it belongs in Methods, where it is stated at section 2.4 and labelled structurally empty, and no count is reported for the cell it concerns. The second is the undocumented break scan, dropped under its own registered drop condition, for the reason printed at section 2.7: its detection floor lies above the break it selected, so the break the scan selected is not used anywhere in this paper.

Two claims are reported as weakened, and both are stated in their weakened form wherever they appear. The dispersion is not only a pandemic artefact, at 152.79, but the excess is materially sensitive to trend specification. Separately, no cell of the variant space rescues the comparison, but the smallest standard error over the 2,754 cells of that space is 0.3397, above the width floor yet far below the realised value, and the claim is weakened on that ground. A third result is likewise weakened: the regulated book is not an outlier of the national-grain subset, at a headroom of 0.293119 and a rank of 6 of 13, but that rank moves by more than two positions when one publisher's series are removed.

The floors are functions of the decision rather than universal constants. The width floor of 0.20 exists to separate 1.50 from 2.20, and a user whose decision needs less resolution faces a weaker floor; framed as an equivalence test, the same point is that the resolution required is a property of the question rather than of the data ^\[32\]^. That does not rescue this comparison, because the bound ratio exceeds 2.20 under every dispersion choice enumerated. The procedure also cannot separate a change in a reporting perimeter from any change in conduct that coincides with it, and no window restriction can, so restriction removes real signal along with contamination. Nor is the integrity branch's silence evidence of anything: as section 3.8 records, it cannot detect the shift it reads against at the registered pre-segment dates. Finally, and centrally, no claim is made here about mortgage conduct regulation in any jurisdiction. The subject is whether a published number can be read, and the finding is that this one cannot be read as it appears.

## 6 Conclusion

The paper neither replaces the published contrast with a smaller one nor withdraws it. The excised bridge is undecided: the bridge contrast is 2.004041 with a governing 95 per cent interval of [0.6891, 5.8286] that includes 1.00 and a lower bound below 0.90, at a dispersion selected by a rule fixed before any interval was inspected. Withdrawing the contrast as a measurement artefact is not licensed either: of the three registered reclassification conditions the first two hold and the third fails, at a bridge lower bound of 0.732701 under the registered dispersion and 0.670966 under the governing one, with the segment floor cleared at 1.684499, so the failure is the one the claim is about.

What the paper delivers is that diagnosis and a transportable artefact. The procedure is one module with no series-specific branch, at zero matches across 690 executable lines, with a sha256 identical before and after every run, all five terminal states reachable and eight of eight controls passing. It returns COLLAPSES on a panel whose contrast is false by construction, SURVIVES at 21 of 21 seeds on a panel whose true stable contrast is 5.000000, and, on the two controls built to test its attribution, names as failing the floor that fails.

The general lesson is small and uncomfortable. A headline ratio computed from thousands of events, on a table maintained to a high standard by two public bodies, can still be unreadable, and the quantity that decides whether it is readable is not published beside it. The remedy sits with the producer, and the screening count reported here suggests the condition is common rather than exceptional.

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
