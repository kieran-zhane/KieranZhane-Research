# Response to reviewers

This response accompanies a substantially rebuilt manuscript. Between the previous version and this one the paper was put through the programme's adversarial protocol: twelve claims were registered, one attack was written for each with its falsification condition fixed as a number before any statistic was computed, and a claim-false and a claim-true control were built and run for every attack before the real populations were touched. Eleven of the twelve attacks returned OVERTURNED on their claim-false construction and SURVIVES on their claim-true construction, which is the admissibility gate; the twelfth did not, and its verdict is therefore not reported. Five claims were overturned, one weakened, five survived and one was returned untestable.

The result is that this revision is shorter and claims less than the version the reviewers saw. Two whole register legs are gone. We set out below what each point produced, and we begin with the withdrawals rather than with the defences, because that is the honest order.

## Part 1. Claims withdrawn, and why

### W1. The Netherlands leg, and the instrument-release contrast that carried it

Withdrawn in full. The claim was that crossing an instrument release boundary multiplies the probability that the letter moves on an unchanged dwelling. On the 1,108 Dutch characteristics-identical pairs the crude contrast is large, but it does not survive the registered stratification on gap band by building type by first band: of 104 strata, 72 have pairs in only one arm and are dropped, leaving 32 with 738 exposed and 370 unexposed pairs, and the pooled Mantel-Haenszel risk ratio is 1.1107 with a Robins, Breslow and Greenland interval of 0.8570 to 1.4393. The postcode cluster bootstrap 2.5th percentile is 0.8102. The release boundary is a proxy for the gap and for the composition of the pairs, not a cause.

The Dutch level was separately withdrawn before any testing, and for an independent reason: 443 pairs sit in 169 postcode clusters at an intra-cluster correlation of 0.776, with 31.4 per cent of the mass in two bulk recertification events. That population supports no level on any scale. With the contrast and the level both gone the Dutch leg carries nothing, so it is removed rather than qualified.

### W2. The characteristics restriction as a renovation filter, and the bound built on it

Withdrawn. The previous version reported a zero-elapsed-time placebo that the England and Wales arm passed and the French arm failed. Rebuilt with the pair ordering on a certificate hash, the England and Wales arm fails as well. On 16,490 pairs sharing a lodgement day and differing on the survey date, of which 4,596 are characteristics-identical, the restriction cuts the rate by a relative 0.5130 where accumulated renovation is impossible by construction, against 0.3787 on the short-interval population: a ratio of 1.3545 with a dwelling bootstrap interval of 1.2844 to 1.4249. More than the whole restriction effect reproduces where renovation cannot have occurred.

The consequence is that the restricted rate bounds nothing and is not presented as bounding anything. It is reported as a description of a population selected on two assessors having concorded about the fields the register publishes, which is a different thing from the dwelling being unchanged.

### W3. The least-favourable-cut figures

Withdrawn and replaced. The previous version reported a minimum over what it described as the pipeline's own full candidate space. An abstract-syntax-tree enumeration of every interval window named anywhere in the analysis code finds five, of which the pipeline's own factorial iterated over two, and every reported tier-one minimum sits above the enumerated minimum: shortfalls of 1.1872, 1.3318, 6.4470, 1.0218 and 2.2223 percentage points across the five register and basis combinations that were reported.

The replacement is not a repaired minimum but a different object, and it is the main methodological addition in this revision. Section 5.1 evaluates the disagreement rate on every cell of the specification space derived by machine from the analysis source, and publishes the true minimum and maximum with the machine descriptor of the cell that produced each. In England and Wales that is 22.3966 to 63.4738 per cent over 240 cells; in France 12.1637 to 63.4006 per cent over 270 cells. The one-at-a-time sweep that the previous version reported as robustness reaches 13 and 14 of those cells, runs 24.0544 to 50.5849 and 13.9905 to 37.4706, and misses both ends in both registers.

### W4. Scotland's structurally absent repeats, and the four-register framing

Withdrawn. Across 40 quarterly Scottish extracts the two keys the publisher uses find 9 and 10 repeat dwellings, which is what the previous version reported. A constructed normalised-address and postcode key finds 2,635 on 1,497,656 keys, 1.7594 per 1,000, so about 0.18 per cent of address keys carry more than one certificate and the published keys do not find them. The absence is a property of the keys, not of the register, and the register-design comparison built on it goes with it.

### W5. The absence of an assessor identifier

Withdrawn. The previous version asserted that neither open register publishes an assessor or scheme identifier and drew a non-identification conclusion from that. Profiling all 93 England and Wales columns and all 17 French columns held on disk against a flag rule written before any column was seen returns twelve flagged columns, and every one is an address line, a place name, or a fabric or heating description. What that establishes is that the profiling rule is not specific enough to license an absence claim. The manuscript now says only that the decomposition was not attempted, and asserts nothing about whether it could be identified.

### W6. Three claims never tested by an attack that could fail

The symmetric-noise doubling of the worsening share, and the floors that rested on it, are withdrawn as untestable by construction. Every matched one-month-inflow level and every cross-register ordering or level comparison is withdrawn: single-month draws, one of them sitting on a method transition, with a demonstrated understatement of the interval. And the design effect quoted as a headline number is withdrawn in favour of the between-month standard deviation and a minimum over the filter grid, reported in Section 5.5, because the ratio moves from 6.3626 to 10.3332 across that grid.

Every one of these strings is listed in the withdrawal file held with the code, and the withdrawal was swept across the whole repository rather than only across the manuscript, including the figure-generating scripts and the rendered figures, which were regenerated.

## Part 2. What the run left standing, and how the manuscript reports it

### MAJOR 1. Is anything in the paper robust?

Five claims survived their attacks and are what the revision is built on.

The disagreement is one band deep and directional. On 106,718 pairs with a strictly positive inspection-date gap under the hash-rebuilt ordering, 86.83 per cent of disagreements are exactly one band, 15,300 pairs move from D up to C against 1,117 from C down to D, and marginal homogeneity is rejected with a Stuart-Maxwell statistic of 29,401.87 on 6 degrees of freedom. The control that randomises certificate order within the pair returns a Stuart-Maxwell p of 0.8459 and a ratio of 0.9873, so the asymmetry is not an artefact of the sort key.

The C to D line is the most exposed of the six adjacent-band boundaries at 14.32 per cent, with an excess exposure over the mean of the other five of 3.4070 unweighted and 4.2874 after reweighting to the register.

The England and Wales rate is non-stationary. Standardised to 967 cells of first band by property type by gap band by transaction group, on the 28 of 171 months clearing an 80 per cent coverage floor, the slope is 0.2983 percentage points per calendar month with a Newey-West lag-12 interval of 0.2670 to 0.3297. France through the identical procedure on 61 of 61 months returns 0.0988 with an interval of -0.0038 to 0.2015, so the procedure does not manufacture a trend.

A single window is worth much less than its own interval suggests: the minimum ratio of between-month to mean within-month variation over the ten-cell filter grid is 6.3626.

And the French open register purges the certificates its own replacement key points at: 0 of 13,797 links resolve against 3,857,497 distinct certificate numbers, and 100 keys probed against the live interface resolve 0 times, while the control of 100 known-present numbers resolves all 100.

### MAJOR 2. The instrument-break claim in England and Wales

The reviewer asked whether the method-break result holds in both registers on the same test. It does not, and the manuscript now says so. On the 47,745 calendar-restricted French pairs the pooled Mantel-Haenszel risk ratio is 1.1569 with an interval of 1.1180 to 1.1971, which clears 1. On the 89,708 calendar-restricted England and Wales pairs it is 1.0233 with an interval of 0.9918 to 1.0557, which does not. The verdict is halved and is reported as halved in Section 5.6.

We record beside it, and label as a diagnostic rather than as the registered test, that the registered exposure pools all three England and Wales era boundaries while the claim names one. Restricted to the RdSAP 10 boundary alone, 1,441 crossing pairs against 207,217 within-era pairs give a calendar-restricted risk ratio of 1.1019 with a lower bound of 1.0430. That is why the arm fails: composition, not a null.

### MAJOR 3. Length and scope

The manuscript is materially shorter. Two register legs, the four-register curation comparison, the renovation-probe apparatus and the agreement-coefficient discussion have gone or been reduced to a paragraph, and the results section now has seven subsections rather than ten. Where a claim was cut it was cut from the abstract as well as from the body; the abstract carries only the base-cell rates of 31.47 and 17.41 per cent, the two envelopes, the trend, the variance ratio and the boundary result.

### MINOR 1. Agreement coefficients

Retained, but only as the paradox. Unweighted Cohen kappa is 0.574 in England and Wales and 0.757 in France, the quadratic-weighted coefficient 0.822 and 0.891, and Gwet's AC1 0.641 and 0.802. The Landis and Koch adjectival benchmarks are applied to the unweighted coefficient alone. The point the manuscript makes with them is that high weighted agreement and mandate-relevant instability are the same fact, because a shallow disagreement is exactly the one that crosses an adjacent boundary.

### MINOR 2. Reproducibility of the envelope

The envelope is produced by one script that adds two analysis sources to the shared derivation tool, declares four dimensions per register, records a written reason for each varying construct that is not a dimension, and writes every cell value to a machine-readable file. Reproduction is checked first: the machinery returns 31.4699 per cent on 207,217 England and Wales pairs and 17.4123 per cent on 117,624 French pairs at the base cell, matching the pipeline's own results file to the digit. The derivation tool refuses a hand-written list of levels, and it refused the four factorial loops in this pipeline because their tuple elements are runtime boolean masks; the levels are therefore read by the paper's own syntax-tree extractor over the same files and are flagged runtime-derived. The three limitations that follow are stated in Appendix C and are not hidden: the space is a lower bound on the true space, and so the published range is a lower bound on the true range.

## Part 3. What we would still like a referee to press on

Two things. First, the attribution question is now open in a way it was not before: with the placebo failing in both registers we can no longer bound how much of the disagreement is unrecorded renovation, how much is threshold-targeted behaviour and how much is instrument noise, and we say so rather than papering over it. A referee who sees a design that would separate them from published certificate data alone would be doing us a service. Second, the trend in Section 5.4 rests on the 28 of 171 months that clear a composition-coverage floor, which is a punitive floor and a small sample of months; the direction is not in doubt at an interval of 0.2670 to 0.3297, but a referee may reasonably want a different standardisation and we would run it.
