## 3 Results

### 3.1 The contrast as published

A published FCA and Bank of England table, MLAR sheet 1.7, supports a regulated against non-regulated compression contrast of 5.6965 on possessions per arrears case over 2009 to 2025. The producers publish the two items and state no value for the comparison; 5.6965 is the quantity a reader of the table would form from them. Recomputation under the registered convention reproduces that quantity exactly, at 5.696531, so nothing in what follows turns on a disagreement about arithmetic.

### 3.2 The cells behind the contrast

The eight adjudicating cells, which Table 1 gives, each carry thousands of possessions. The smallest possession count is 2,973 and the smallest arrears denominator is 39,076.75. Whatever prevents the contrast from being read, it is not a shortage of events.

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

Each label-stable segment asserts far less than the straddling contrast, at 1.687458 before the documented change and 1.684499 after it. The publisher's own note rows carry at least nine dated reporting instructions, of which two land on sheet 1.7 or inside an endpoint year of the headline comparison, and a second documented reporting change sits inside the terminal endpoint year of that comparison, at 2025Q2. The straddling contrast therefore spans a documented move in the labelling that defines the two books.

The excised bridge is undecided. The bridge contrast is 2.004041, with a governing 95 per cent interval of [0.6891, 5.8286] that includes 1.00 and a lower bound below 0.90, at a dispersion selected by a rule fixed before any interval was inspected: three residual degrees of freedom per book over the eight bridge quarters, so the whole-span dispersion governs rather than the bridge one.

Withdrawing the contrast as a measurement artefact is not licensed either. Of the three registered reclassification conditions the first two hold and the third fails, at a bridge lower bound of 0.732701 under the registered dispersion and 0.689051 under the governing one, with the segment floor cleared at 1.684499, so the failure is the one the claim is about rather than an incidental one. The second of those bounds is the lower limit of the interval quoted above, on the same registered window of 68 quarters; the third condition requires a bridge lower bound above 1.00 and neither dispersion supplies one.

### 3.4 The verdict, and the floor it is returned on

A documentation-first restriction procedure returns UNDERPOWERED at step 1, on the width floor, under both dispersion specifications: the standard error of the log stable contrast is 0.786018 against a threshold of 0.20. The two admissible specifications give 280.05281 under the segment specification and 292.76921 under the literal one. UNDERPOWERED is not a rejection of the published contrast. It is the procedure declining to adjudicate a quantity whose interval is too wide for any band of the ladder to be reached, and because the return is made at step 1, where the register places the power floor, no later step is reached on this series. The scope of that verdict is fixed at section 2.10.

The governing interval on the stable contrast has an upper-to-lower bound ratio above 2.20 under every dispersion choice the register enumerates, at 21.78435, 517.33873, 3.03622 and 3.78687, so it cannot separate the ladder's thresholds of 1.50 and 2.20. An interval that cannot distinguish a modest contrast from a substantive one cannot license the published reading, whatever the point estimate.

Three of those four ratios come from a dispersion choice and one does not. The four rest on standard errors of 0.786018 under the registered dispersion, 1.594056 under the annual one, 0.28332 under a moving-block bootstrap and 0.339678 at the smallest dispersion the derived grid allows, and all four exceed the width floor of 0.20. The bootstrap is the informative case: a moving-block bootstrap on the annual log-intensity difference between the two books, at three-year blocks and 2,000 replications, and the only variance estimate reported here that does not assume independent quasi-Poisson cells; 3.03622 is the bound ratio its standard error implies, because the bootstrap supplies a standard error directly and never estimates a dispersion parameter. The register fixed in advance that the width-floor attack would be overturned if that bootstrap standard error came in at or below 0.20. It did not fire, at 0.28332. Two caveats travel with the figure: it rests on fifteen annual points, one per adjudicating year, and two of its thirteen admissible block positions straddle the excised bridge and so treat that gap as a single-year step. Subject to those, the verdict holds under the variance estimate that assumes least about how these counts vary, and not only under the one the register registered.

### 3.5 The failure is dispersion and not counts

The failure is not a small-numbers problem: the counts alone would give a standard error of 0.0470, since the summed inverse counts over the eight adjudicating cells are 0.001456372, against a realised 0.7860. The binding constraint is dispersion rather than thin counts, at 280.05 against an allowance of 18.13.

The possession moratorium of 2020 and 2021, and the resumption that followed it, are the obvious candidate for extreme variability in a series spanning 2018 to 2025. The registered answer is a fit that never sees those quarters. The dispersion is not only a pandemic artefact: fitted over the pre-window alone, which ends years before the moratorium, it stands at 152.79, against the same allowance of 18.13. The excess is materially sensitive to trend specification, and this is reported as weakened, so the moratorium is not excluded as a contributor; what the pre-window figure establishes is that the dispersion does not require it.

Nor is the failure an artefact of the particular cut taken, though the robustness on that point is narrower than a pair of agreeing figures suggests. The two admissible dispersion specifications are both log-linear trends differing by a single indicator for the post-bridge block, so 280.05281 and 292.76921 are close relatives rather than independent checks. The derived grid is far wider: across its eighteen cells the dispersion runs from 52.30107 to 1262.22175 with a median of 299.91979, and the smallest cell is the one that replaces the linear trend with period fixed effects at quarterly grain with seasonals retained. That spread is a property of the mean model rather than of the counts: a quasi-Poisson dispersion estimated against a trend the series does not follow absorbs the misfit of that trend, and the regulated book falls from 36,978 possessions in 2009 to 4,620 in 2018. The honest robustness claim is therefore made at the minimum rather than at the pair. At that best-fitting cell the dispersion is 52.30107, still far above the allowance of 18.13, and the realised headroom there is 0.346685 against the 1.0 a pass requires. That same cell, taken at the registered window, is also where the standard error of the log stable contrast reaches its smallest value anywhere in the variant space, at 0.3397, itself above the width floor of 0.20. No cell of that space rescues the comparison, and this last claim is reported as weakened because 0.3397, while above the floor, sits far below the realised value; the space contains 2,754 cells, and the four variants that could be listed by hand are not that space.

### 3.6 What the procedure can return

An UNDERPOWERED return is only informative if the procedure can return the other states. It can, on the module audited at section 2.9.

On a panel whose contrast is false by construction, the procedure returns COLLAPSES. On a panel whose true stable contrast is 5.000000, at least twice the SURVIVES threshold, and whose cells are fat enough that the width floor passes at every seed, the procedure returns SURVIVES at 21 of 21 seeds, with lower bounds from 3.997172 to 4.860641. On a second constructed panel built nearer the threshold, at a noiseless stable contrast of 2.775 that sits 26.1 per cent above the SURVIVES threshold of 2.20, it returns SURVIVES at 15 of 21 seeds; that figure is a near-threshold power rate for the procedure and is not read here for any verdict. Neither panel is evidence about severe dispersion, since the controls run near Poisson, so what the seeds establish is that the states are reachable in the code rather than that they are reachable on data like this table's.

The procedure also attributes its failures to the right floor. The power floor overrides a favourable truth at two different floors: the width-floor control fails exactly the width floor at 21 of 21 seeds with the event floor never firing, at 0 of 21 against a tolerance of 2, and the event-floor control fails the event floor at 21 of 21 against a required 19. Registration alone is no protection here, since a positive control can be registered with the confound running in the wrong direction and still pass, at a measured crossing of 1.000000, that being the injected intensity ratio at which the constructed contrast changes sign, so the control's apparent confirmation is a property of the direction chosen for the confound rather than of the procedure.

### 3.7 The screening primitive and the panel

The screening statistic takes one argument, a published quarterly count series, its signature accepting no segmentation, documentation or second-book argument, and compares that series against a width-floor allowance fixed at the primary estimand's own geometry; it agrees with the realised width-floor outcome on both books of the demonstration panel, returning H_screen_at_phi_screen of 0.041911 and 0.104149, and differs by 6.49 per cent across the registered comparability pair. That pair is constructed rather than published: two series carrying the same relative profile and the same true dispersion, one natively quarterly and one aggregated from monthly, so the 6.49 per cent is the relative gap between their two headroom values and measures how far the screen moves when nothing moves but the reporting grain. The gap is identical on the real run and on both controls.

The screen's only two disagreements with a realised width-floor outcome, both on the constructed decline control, come at H_screen_at_phi_screen of 0.435209 and 0.550265, and both predict failure where the full procedure realises a pass. On the evidence recorded here the screen over-flags rather than under-flags, which is the conservative direction for a screen: it costs a user a second look rather than letting an unreadable series through.

Applied to that panel the screening primitive is reportable only as a count: 245 of 245 computed published series fail the width floor, with 222 of them unable to pass at any dispersion and 23 retaining the arithmetic capacity to pass. One assembled series was not computed, the Ministry of Justice series for mortgage repossessions at the Mayors and City of London Court, which carries fewer than two complete calendar years.

The panel fails for a different reason from the one diagnosed on sheet 1.7. The 222 are the rows whose counts alone are insufficient at Poisson dispersion, their median smaller endpoint year total is 27 events, 100 of the 245 computed rows fail the procedure's event floor of 25, and the panel median dispersion at the most favourable defensible specification is 1.59591. That count of 100 is a marginal and not a count for the cell in which the event floor fails while the width floor passes, which section 2.4 records as structurally empty. The panel is an assembly rather than a sample, and its composition is set out at section 2.8; nothing in this paragraph is a statement about published statistics at large.

Within the thirteen national-grain series of the panel the primary regulated book's dispersion headroom at the most favourable defensible specification, H_screen_at_phi_min_grid, is 0.293119, sixth from the lowest of the thirteen and inside the panel's Tukey fence of [-0.499184, 0.943765], so it is not an outlier of that subset; the lower limb of that fence lies below zero and a headroom cannot, so the comparison has content only on the upper side. Its rank moves by more than two positions when the Central Bank of Ireland series are removed, so this is reported as weakened.

The width floor and not the denominator floor is the binding constraint: the cell in which the denominator floor fails while the width floor passes is empty on evidence, the width floor is the sole failing floor for 146 of the 246 rows read, those rows being the 245 computed screening series plus one demonstration row, and the denominator floor was evaluable on only 3 rows, which is the whole evidential base for the second limb.

### 3.8 Two negative results, and what they do not license

Two registered checks returned against the reading they were built to support, and both are reported here rather than in a supplement.

First, the integrity branch cannot detect the shift it reads against at the registered pre-segment dates. The minimum detectable shift at 80 per cent power is 1.379453 at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, so its failure to fire is uninformative about the pre segment and may not be read as evidence that the segment is clean. Relatedly, and for the reason stated at section 2.7, the undocumented break scan's detection floor lies above the break it selected, and that break is not used anywhere in this paper.

Second, the second series does not admit the estimand on its own published rows. The Central Bank of Ireland file fails the reconciliation identity at 0.161905 of reporting dates the publisher's documentation does not cover on the first residual and 0.055556 on the second, both above the registered 5 per cent trigger, and the failing residuals are systematically signed, at a positive share of 0.224299 with a mean absolute residual of 9.290323 against a tolerance of 5.0. On this series the segmentation dimension that can be documented, the arrears duration buckets, is not the one the estimand splits on, and the dimension it does split on, banks against non-banks, is the one the publisher never dates: zero sentences across the retrieved corpus carry all three tokens, so the registered admissibility condition is not satisfied.
