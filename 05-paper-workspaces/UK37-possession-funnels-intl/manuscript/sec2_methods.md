## 2 Data and methods

### 2.1 The published return, and what is read from it

The primary series is the Mortgage Lenders and Administrators Return published jointly by the Financial Conduct Authority and the Bank of England, in its detailed long run tables workbook, sheet 1.7. That sheet separates the two supervisory books into sections: section A carries regulated lending and section B carries non-regulated lending. Two items are read. Item 29 is new possessions in the quarter, a flow. Item 5 is the number of accounts in arrears of at least 1.5 per cent of the balance, a stock. The workbook is quarterly from 2007Q1 to 2026Q1 and this paper uses 2009 to 2025. The file on disk has sha256 `b0afc4d91697632cb05ebf8458e303d828dc5214679cf7c5358270de036e7a6d`.

The panel is not re-derived here. It is assembled by the loader the earlier adjudicated work used, `code/v2r2/r2common.py mlar_panel()`, and wrapped for the procedure by `code/meas/panels.py ew_panel()`. The annual numerator is the four quarterly values of item 29 summed over the calendar year; the annual denominator is the mean of the four quarter end values of item 5. The publisher's own note rows are read mechanically rather than by hand, by `code/meas/build.py notes_rows()` and `workbook_text_cells()`, and enumerated into dated reporting instructions by `code/meas/atk_a.py enumerate_notes()` and `m6()`; the note falling inside the terminal endpoint year is isolated by `m7()`. Every dated change the procedure may use is held in one object, `code/meas/panels.py EW_CHRONOLOGY`, carrying the window moving changes, the integrity candidates, the excluded endpoint years, the publication lag buffer and the break set.

### 2.2 The estimand, at two levels

For book $b$ in {R, N}, with count numerator $P$ and count denominator $A$ at annual grain,

$$ I_{b,y} \;=\; \frac{P_{b,y}}{A_{b,y}}, \qquad C_b(y_0,y_1) \;=\; \frac{I_{b,y_0}}{I_{b,y_1}}, \qquad \rho(y_0,y_1) \;=\; \frac{C_R(y_0,y_1)}{C_N(y_0,y_1)} . $$

$I$ is possessions per arrears case. $C_b$ is the compression of book $b$ across the two years, the factor by which its possessions per arrears case has fallen. $\rho$ is the ratio of the two compressions, and it is what a reader obtains on comparing the two sections of sheet 1.7 across the full window. These are computed by `code/meas/meascore.py rho_of()` within `variant()`.

This paper claims no value for $\rho$. Its estimand is the restriction procedure itself, a verdict function returning exactly one of SURVIVES, WEAKENED, COLLAPSES, UNDERPOWERED and UNDECIDABLE, together with the segment statistics, the excised bridge, the tiling residual, the dispersion estimate, the floors and the reason for the verdict. The procedure is `code/meas/meascore.py run_procedure()`.

### 2.3 The restriction procedure

The procedure is documentation first. Windows are fixed by the publisher's own dated changes and by nothing else, at `code/meas/meascore.py segment()`. On this return that gives a base year of 2009, a pre segment ending 2015, a post segment beginning 2018 and a terminal year of 2025, with the first documented window moving change at 2016Q1, the last at 2016Q3, a publication lag buffer of 6 quarters and endpoint years 2016, 2017, 2020 and 2021 excluded. The span between 2015 and 2018 is excised as the bridge, so the eight adjudicating cells are the two books at 2009, 2015, 2018 and 2025.

The tiling identity, that $\rho_{\text{full}}$ equals the product of the pre, bridge and post contrasts, is checked to a log residual below $10^{-9}$ in `code/meas/meascore.py variant()`; a larger residual voids the run. The clean evidence is then carried across the claimed span without either crediting or debiting the excised bridge,

$$ \ln \rho_{\text{stable}} \;=\; k\left(\ln \rho_{\text{pre}} + \ln \rho_{\text{post}}\right), \qquad k \;=\; \frac{S}{L_{\text{pre}} + L_{\text{post}}}, $$

with $S$ the full span in years; $k$ is 1.230769 on this segmentation. The interval is analytic,

$$ \mathrm{SE}\!\left(\ln \rho_{\text{stable}}\right) \;=\; k\sqrt{\phi \sum_{i=1}^{8} \frac{1}{P_i}} , $$

with a negative binomial Monte Carlo alternative computed when any adjudicating count is small, which governs whenever it is the wider of the two.

Three power floors are evaluated before any interpretation, in `variant()`: an event floor of 25 on every adjudicating numerator cell, a denominator floor of 500 on every adjudicating denominator cell, and a width floor requiring the standard error of the log stable contrast to be at or below 0.20 and, when that passes, the governing interval's upper to lower bound ratio to be at or below 2.20. Failure of any floor on the primary variant returns UNDERPOWERED at step 1 and stops the run, with one exception in one direction only: an informative non primary variant returning COLLAPSES still forces COLLAPSES. The decision ladder, `code/meas/meascore.py decide()`, then reads the 95 per cent lower bound against thresholds of 2.20 and 1.50, subject to downgrade only conditions including a segment floor of 1.20 and any informative non primary variant returning a lower band.

### 2.4 The three floors are not independent

This subsection is arithmetic and not a finding. Because $\sum_i 1/P_i$ is at least $1/P_{\min}$, a width floor pass implies $k^2\phi/P_{\min} \le 0.04$, that is

$$ P_{\min} \;\ge\; 25\,\phi\,k^2 . $$

On every panel $k$ is at least 1, since the claimed span is at least as long as the two segments it contains. Whenever the product $\phi k^2$ is at least 1, therefore, a width floor pass already implies an event floor pass, and the cell in which the event floor fails while the width floor passes is structurally empty rather than empirically empty. No count is reported for that cell anywhere in this paper and no result is read off it. Both floors are evaluated in the same function, `code/meas/meascore.py variant()`.

### 2.5 The dispersion estimator

Dispersion is estimated from the series and never assumed. $\phi$ is a quasi Poisson overdispersion, the Pearson chi square over residual degrees of freedom from a log link Poisson generalised linear model fitted to each book's quarterly count numerator over the two retained segments, taking the larger of the two book values: `code/meas/meascore.py pois_phi()`, `design()` and `phi_cell()`. Two specifications are primary, both quarterly and both carrying seasonal indicators, at `phi_primary()`: one adds an indicator for the post bridge block and gives 280.05281, the other is the literal linear trend and gives 292.76921.

A derived grid over grain, seasonal treatment, trend form and cross book aggregation is enumerated from the module's own `PHI_GRID_PARAMS` by `phi_grid()`, giving the eighteen cells scored at `code/meas/atk_b.py m14()`; sensitivity of the estimate to trend specification within segments is scored at `m15()`. The allowance against which any estimate is read is the largest dispersion the observed counts can carry while still meeting the width floor,

$$ \phi_{\max} \;=\; \frac{(0.20/k)^2}{\sum_i 1/P_i}, \qquad H \;=\; \frac{\phi_{\max}}{\phi} , $$

reported by `variant()` as `phi_max_realised` and `H_realised`. On these eight counts the allowance is 18.132.

### 2.6 The variant grid, derived rather than hand listed

`run_procedure()` computes four registered variants, V1 to V4, which move the pre segment endpoint, the post segment base and the stock convention. Those four are the procedure's own grid and are not the candidate space. The candidate space is derived from the implementation's parameters by `code/meas/atk_b.py derived_window_space()`, which reads the admissible pre ends, post bases, terminal years and stock conventions off `segment()` and `book_year()` and crosses them with the dispersion grid, giving 2,754 cells at `m16()`.

### 2.7 The break scan, and why no data driven break is used

An undocumented break scan is permitted to downgrade a verdict and is never permitted to relocate a window or to upgrade one, at `code/meas/meascore.py break_search()` with `level_shift()`. Its detection floor was calibrated against its own null by a planted shift ladder at `code/meas/rereg.py m25()`, `m25_ladder()` and `_null()`, and the registered mandatory statement is due and printed here: the undocumented break scan's detection floor lies above the break it selected, since the smallest planted shift the ladder tests, 0.5 log points, exceeds the observed maximum absolute difference of 0.41044, so the 2015Q4 break may not be used anywhere. Every window used in this paper is consequently fixed by the publisher's documentation alone.

### 2.8 The screening primitive

The screening statistic, named `H_screen_at_phi_screen`, is computed from one published quarterly count series and from nothing else, at `code/meas/meascore.py h_screen()`, whose signature accepts a single argument and admits no segmentation, documentation or second book argument, a property checked mechanically by reading that signature at `code/meas/atk_c.py m27()`. The function fits a log link Poisson model with a linear trend and three quarterly indicators, takes the dispersion as Pearson chi square over residual degrees of freedom through `pois_phi()`, forms the inverse count sum on the first and last complete calendar years, converts the width floor into a dispersion allowance at a fixed carrying factor of 1.230769, and returns the ratio of allowance to estimated dispersion. A value at or above 1 means the series has the arithmetic capacity to carry an interval narrow enough to decide; below 1 it does not, whatever the point estimate may be.

A second column, `H_screen_at_phi_min_grid`, is the same headroom evaluated at the minimum of the dispersion grid rather than at the screening dispersion, at `code/meas/build.py screen_row()`. The two are separate statistics and are never interchangeable; the screening counts reported below are on `H_screen_at_phi_min_grid`. The screening panel is every published possession or foreclosure count series on disk carrying at least twelve positive quarters, assembled by `code/meas/build.py screening_series()` from the two return books, the Ministry of Justice mortgage and landlord possession court files, the Consejo General del Poder Judicial series on the effect of the crisis, the Instituto Nacional de Estadistica tables on mortgage enforcement, and the Central Bank of Ireland residential mortgage arrears and repossessions file. It is counted at `code/meas/atk_c.py m34()` and ranked within its national grain subset at `m35()`.

### 2.9 Determinism, admissibility and provenance

Seed 0 throughout, one shared virtual environment, no package installation, and every figure computed rather than illustrated. The procedure is inadmissible on any series until control A returns COLLAPSES, control B returns SURVIVES and controls C1 and C2 return UNDERPOWERED, each through the same code path with nothing changed; the synthetic panels are built at `code/meas/build.py` and `code/meas/rereg.py` and executed by `run_measurement.py main()` and `run_rereg.py main()`. The module audit, covering the sha256 of the procedure before and after every run, its executable line count, the reachability of all five terminal states and the token scan for series specific branching, is `code/meas/atk_c.py m26()` with `executable_lines()` and `sha256_of()`. The authoritative object is `results/measurement_final.json`, whose sources field names the three runs it composes and the rows each governs.
