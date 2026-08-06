## 2 Data and methods

### 2.1 The published return, and what is read from it

The primary series is the Mortgage Lenders and Administrators Return, published jointly by the Financial Conduct Authority and the Bank of England, in its detailed long run tables workbook, sheet 1.7: section A carries regulated lending, section B non-regulated. Two items are read: item 29, new possessions in the quarter, a flow; and item 5, accounts in arrears of at least 1.5 per cent of the balance, a stock. The workbook is quarterly from 2007Q1 to 2026Q1 and this paper uses 2009 to 2025. The file on disk has sha256 `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`.

The two sentences section 1 quotes are rows 20 and 21 of the workbook's own Notes sheet ^\[1\]^. The move is of the boundary between the books rather than of a definition inside one, and the publisher's wording covers most second charge loans rather than all, so the transfer is documented as partial. Two further quarters are registered against the same move from outside the workbook: 2016Q2, containing the Mortgage Credit Directive implementation date of 21 March 2016 (Directive 2014/17/EU, SI 2015/910), and 2016Q3 as the late adoption tail carried in the restriction test register. No date used in this paper is inferred from a release period or read off the data.

The panel is assembled at `code/meas/panels.py ew_panel()`: the annual numerator is the four quarterly values of item 29 summed over the calendar year, the annual denominator the mean of the four quarter end values of item 5. The note rows are read mechanically rather than by hand, and every dated change the procedure may use is held with its provenance in `EW_CHRONOLOGY`.

### 2.2 The estimand, at two levels

For book $b$ in {R, N}, with count numerator $P$ and count denominator $A$ at annual grain,

$$ I_{b,y} \;=\; \frac{P_{b,y}}{A_{b,y}}, \qquad C_b(y_0,y_1) \;=\; \frac{I_{b,y_0}}{I_{b,y_1}}, \qquad \rho(y_0,y_1) \;=\; \frac{C_R(y_0,y_1)}{C_N(y_0,y_1)} . $$

$I$ is possessions per arrears case and $C_b$ the compression of book $b$ across the two years, the factor by which that intensity changed: above 1 where it fell and below 1 where it rose, so $\rho$ is not in general a ratio of two falls. $\rho$, the ratio of the two compressions, is what a reader obtains on comparing the two sections of sheet 1.7 across the full window.

There is no sampling design here, no design variance and no finite population correction, for the reason section 1 gives. Every interval is model-based, on a quasi-likelihood count model: each adjudicating numerator cell is the realisation of a count process whose variance is $\phi$ times its mean, with $\phi$ estimated from the observed series rather than assumed ^\[7\]^. The superpopulation is the set of realisations of that process at a fixed reporting perimeter, not a set of firms that might have been sampled instead.

This paper claims no value for $\rho$: its estimand is the restriction procedure itself, a verdict function at `code/meas/meascore.py run_procedure()` returning exactly one of SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED and UNDECIDABLE together with the statistics the verdict is read from. Where an interval is printed below it is reported as a width and not as a location.

### 2.3 The restriction procedure

Windows are fixed by the publisher's own dated changes and by nothing else, at `code/meas/meascore.py segment()`. On this return that gives a base year of 2009, a pre segment ending 2015, a post segment beginning 2018 and a terminal year of 2025, with documented window moving changes at 2016Q1 to 2016Q3 and a publication lag buffer of 6 quarters. The span between 2015 and 2018 is excised as the bridge rather than modelled as a level shift, for the documentary reason section 1 gives, so the eight adjudicating cells are the two books at 2009, 2015, 2018 and 2025. Excising it makes no estimate of the move at all, which is the conservative choice.

Four endpoint years are excluded, fixed in the chronology before any interval is inspected: 2016, because 2016Q1 to 2016Q3 relabel accounts between the two books; 2017, as the last year inside the buffer; and 2020 and 2021, as suppression years in which the stay on possession proceedings and the payment deferrals held the counts down administratively rather than relabelling them. Every remaining dated change is reported and moves nothing. The 2025Q2 note on sheet 1.7 is neither kind: it reclassifies cases between the arrears stock and the possession flow within a book, not between the two books, so it does not move the boundary the estimand is defined on. 2025 is retained, its two cells adjudicate, and the change inside it is carried as a limitation at section 3.3.

The multiplicative decomposition of $\rho_{\text{full}}$ into the pre, bridge and post contrasts is checked in `variant()` to a log residual below $10^{-9}$; a larger residual means the panel was not held fixed and voids the run. It is a run validity gate and never a finding. The clean evidence is then carried across the claimed span without either crediting or debiting the excised bridge,

$$ \ln \rho_{\text{stable}} \;=\; k\left(\ln \rho_{\text{pre}} + \ln \rho_{\text{post}}\right), \qquad k \;=\; \frac{S}{L_{\text{pre}} + L_{\text{post}}}, $$

with $S$ the full span in years; $k$ is 1.230769 on this segmentation. The interval is analytic,

$$ \mathrm{SE}\!\left(\ln \rho_{\text{stable}}\right) \;=\; k\sqrt{\phi \sum_{i=1}^{8} \frac{1}{P_i}} , $$

with a negative binomial Monte Carlo alternative computed when any adjudicating count is small ^\[21\]^, which governs whenever it is the wider of the two.

Three power floors are evaluated before any interpretation, in `variant()`: an event floor of 25 on every adjudicating numerator cell, a denominator floor of 500 on every adjudicating denominator cell, and a width floor requiring the standard error of the log stable contrast to be at or below 0.20 and, when that passes, the governing interval's upper to lower bound ratio to be at or below 2.20. Each is fixed before any interval is inspected ^\[6,22\]^. That ratio limb is a floor on interval width, not the ladder's SURVIVES threshold of 2.20 further down, which is read on a lower bound: the two constants coincide numerically and adjudicate different quantities. Failure of any floor on the primary variant returns UNDERPOWERED at step 1 and stops the run, save that an informative non primary variant returning COLLAPSES still forces COLLAPSES. The ladder, `decide()`, then reads the 95 per cent lower bound against thresholds of 2.20 and 1.50, subject to downgrade only conditions.

### 2.4 The three floors are not independent

This subsection is arithmetic and not a finding. Because $\sum_i 1/P_i$ is at least $1/P_{\min}$, a width floor pass implies $k^2\phi/P_{\min} \le 0.04$, that is

$$ P_{\min} \;\ge\; 25\,\phi\,k^2 . $$

On every panel $k$ is at least 1, since the claimed span is at least as long as the two segments it contains. Whenever the product $\phi k^2$ is at least 1, therefore, a width floor pass already implies an event floor pass, and the cell in which the event floor fails while the width floor passes is structurally empty rather than empirically empty. No count is reported for that cell anywhere in this paper.

### 2.5 The dispersion estimator

$\phi$ is a quasi Poisson overdispersion, estimated from the series and never assumed: the Pearson chi square over residual degrees of freedom ^\[23\]^ from a log link Poisson generalised linear model fitted at `code/meas/meascore.py pois_phi()` to each book's quarterly count numerator over the two retained segments, taking the larger of the two book values. Extra-Poisson variation is familiar in aggregated administrative counts ^\[24\]^ and is detectable rather than assumed away ^\[25\]^. Two specifications are primary at `phi_primary()`, both quarterly and both carrying seasonal indicators rather than a seasonal adjustment filter ^\[26\]^: one adds an indicator for the post bridge block, the other is the literal linear trend, and section 3.4 reports both. A derived grid over grain, seasonal treatment, trend form and cross book aggregation gives the eighteen cells scored at `code/meas/atk_b.py m14()`.

The allowance against which any estimate is read is the largest dispersion the observed counts can carry while still meeting the width floor,

$$ \phi_{\max} \;=\; \frac{(0.20/k)^2}{\sum_i 1/P_i}, \qquad H \;=\; \frac{\phi_{\max}}{\phi} , $$

reported by `variant()` as `phi_max_realised`. It is a joint property of the adjudicating counts and of $k$: the same eight counts would allow a larger dispersion at a smaller $k$.

This paragraph states assumptions and is not a finding. The analytic standard error above rests on exactly three. First, the eight adjudicating annual counts are treated as independent: the variance sums $1/P_i$ over the eight cells with no covariance term, so serial dependence within a book and any shock common to both books are assumed away. This is the assumption that decides the width, because $\phi$ is estimated from the misfit of a trend model to serially correlated quarterly residuals and is then applied as though it were idiosyncratic cell noise, part of which a difference between two books would cancel. Second, the dispersion estimated at quarterly grain is transferred unchanged to annual totals. Third, the arrears denominators are known constants contributing no variance, entering the denominator floor and the point estimate but never the standard error. The first is the one the register's own alternative relaxes: a moving block bootstrap on the annual log intensity difference between the two books, at `code/meas/atk_a.py block_bootstrap_se()`, three year blocks, 2,000 replications and seed 0, is the only registered variance estimate that does not assume independent quasi Poisson cells, and section 3.4 reports its standard error beside the analytic one with its two caveats.

### 2.6 The variant grid, derived rather than hand listed

The four registered variants V1 to V4 move the pre segment endpoint, the post segment base and the stock convention; they are the procedure's own grid and not the candidate space. That space is derived from the implementation's own parameters at `code/meas/atk_b.py derived_window_space()` rather than listed by hand, crossing the admissible windows and stock conventions with the dispersion grid, and contains 2,754 cells.

### 2.7 The break scan, and why no data driven break is used

An undocumented break scan is permitted to downgrade a verdict and never to relocate a window or upgrade one, at `code/meas/meascore.py break_search()`, on the standard treatment of level shifts at unknown dates ^\[27\]^. Its detection floor was calibrated against its own null by a planted shift ladder, and the registered mandatory statement is due: the undocumented break scan's detection floor lies above the break it selected, since the smallest planted shift the ladder tests, 0.5 log points, exceeds the observed maximum absolute difference of 0.41044, so the break the scan selected may not be used anywhere. Every window used in this paper is consequently fixed by the publisher's documentation alone.

### 2.8 The screening primitive

The screening statistic takes one argument, a published quarterly count series, at `code/meas/meascore.py h_screen()`; its signature accepts no segmentation, documentation or second book argument, a property checked mechanically at `code/meas/atk_c.py m27()`. It fits a log link Poisson model with a linear trend and three quarterly indicators, takes its dispersion as in section 2.5, converts the width floor into a dispersion allowance on the first and last complete calendar year totals, and returns the ratio of allowance to dispersion. A value at or above 1 means the series has the arithmetic capacity to carry an interval narrow enough to decide; below 1 it does not, whatever the point estimate may be.

The allowance is not formed from the screened series alone. Two constants in that allowance are taken from the primary estimand and are held fixed for every series screened: the carrying factor 1.230769, which is the primary variant's own span over the sum of its two label-stable segment lengths, 16 over 13, and a factor of 4 that inflates the two endpoint year totals to the eight cells the primary estimand adjudicates on. At `meascore.py:797` and `:798`, with $P_{\text{first}}$ and $P_{\text{last}}$ the first and last complete calendar year totals of the screened series,

$$ \Sigma_{\text{screen}} \;=\; 4\left(\frac{1}{P_{\text{first}}} + \frac{1}{P_{\text{last}}}\right), \qquad \phi_{\max}^{\text{screen}} \;=\; \frac{\left(0.20 / 1.230769\right)^2}{\Sigma_{\text{screen}}} . $$

The factor of 4 is a cardinality match and not a quarters per year conversion: the endpoint totals are already four quarter totals, and replicating each gives an eight term inverse count sum of the cardinality the estimand it screens for adjudicates on, an implementation omitting it obtaining an allowance and a headroom four times too large. Neither constant is derived from the series screened, so the screen is neutral in its control flow while calibrated to one series' design; section 4.2 states what that permits and what it does not.

Three quantities are in play and are never interchangeable. `H_screen_at_phi_screen` is that ratio, at `meascore.py:799`; `H_screen_at_phi_min_grid` is the same allowance divided by the smallest dispersion anywhere on the specification grid; the third is the allowance itself, `phi_max_screen`, equivalently the headroom at Poisson dispersion. Which figure sits on which is fixed here once: the count of computed series failing the width floor is on `H_screen_at_phi_min_grid` and holds on `H_screen_at_phi_screen` as well; the split between series unable to pass even at Poisson dispersion and series retaining the arithmetic capacity to pass is on the allowance; and the count of rows for which the width floor is the sole failing floor, at section 3.7, is on `H_screen_at_phi_screen`.

The screening panel is every published possession or foreclosure count series on disk carrying at least twelve positive quarters, assembled at `code/meas/build.py screening_series()` from the two return books, the Ministry of Justice possession court files, the Consejo General del Poder Judicial and Instituto Nacional de Estadistica series on mortgage enforcement in Spain, and the Central Bank of Ireland arrears and repossessions file. A row clearing that threshold is still returned uncomputed if it carries fewer than two complete calendar years or a non-positive endpoint year total, and one assembled row is uncomputed on the first ground. The panel is an assembly of 246 published possession and foreclosure count series from five publishers and is not a sample of published statistics: 214 rows are Ministry of Justice rows, 210 are at individual court grain, and 13 are at national grain.

### 2.9 Determinism, admissibility and provenance

Seed 0 throughout, one shared virtual environment and no package installation. The procedure is inadmissible on any series until control A returns COLLAPSES, control B SURVIVES and controls C1 and C2 UNDERPOWERED, each through the same code path with nothing changed; the module audit is `code/meas/atk_c.py m26()`. The procedure is one module with no series-specific branch: a scan for seven publisher and sheet identifiers returns zero matches across 690 executable lines, the sha256 is identical before and after every run, all five terminal states are reachable, and eight of eight controls pass.

That scan searches seven lower case strings, mlar, fca, cbi, ireland, irish, second charge and 1.7, so it establishes that no branch is keyed to a named series and not that no constant in the module is taken from one. The constants that are so taken are the two named in section 2.8, and they are not visible to this scan. The authoritative object is `results/measurement_final.json`.

### 2.10 The scope of the verdict

This is a scope statement and not a finding, placed in Methods so that no later sentence has to carry it. The verdict binds one estimand and one only: the log of the stable contrast $\rho_{\text{stable}}$ formed on this panel's eight adjudicating cells, the two books at 2009, 2015, 2018 and 2025, read against a width floor of 0.20 on its standard error, that floor fixed before any interval was inspected so that the resulting interval could separate the ladder's thresholds of 1.50 and 2.20. UNDERPOWERED is a statement about the interval those eight cells support for that quantity, and about nothing else.

It is not a verdict on the Mortgage Lenders and Administrators Return, on sheet 1.7, or on item 5 or item 29, none of which is adjudicated here; nor on any other window, aggregation grain, sheet or series; nor a finding about the producer's compliance with any standard. The phrase cannot be read, used of the contrast throughout this paper, means that this estimand cannot be read at this width, and extends no further. Equally, no quantity left unadjudicated is certified by the omission: nothing here is a clean bill of health for any other statistic in this return, and a reader who wants a verdict on one must run the procedure on it.
