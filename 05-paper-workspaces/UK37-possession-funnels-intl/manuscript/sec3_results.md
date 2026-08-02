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

First, the integrity branch cannot detect the shift it reads against at the registered pre-segment dates. The minimum detectable shift at 80 per cent power is 1.379453 at 2014Q2 and 1.112394 at 2015Q2 against a 0.35 trigger, so its failure to fire is uninformative about the pre segment and may not be read as evidence that the segment is clean. Relatedly, the undocumented break scan's detection floor lies above the break it selected: the smallest planted shift the ladder tests, 0.5 log points, exceeds the observed maximum absolute difference of 0.41044, so the break the scan returned may not be used anywhere.

Second, the second series does not admit the estimand on its own published rows. The Central Bank of Ireland file fails the reconciliation identity at 0.161905 of reporting dates the publisher's documentation does not cover on the first residual and 0.055556 on the second, both above the registered 5 per cent trigger, and the failing residuals are systematically signed, at a positive share of 0.224299 with a mean absolute residual of 9.290323 against a tolerance of 5.0. On this series the segmentation dimension that can be documented, the arrears duration buckets, is not the dimension the estimand splits on, and the dimension the estimand splits on, banks against non-banks, is the one the publisher never dates: zero sentences across the retrieved corpus carry all three tokens. The second full application was therefore attempted and is deleted on the documentation branch of the specification, on evidence rather than on a collection gap, with 20 documents and 186 PDF pages on disk and 19 of 19 main and 8 of 8 corroborating quotations re-verified.
