# Response to reviewers

This document answers the adversarial review the paper was put through before submission: two independent adversary rounds against the attack register, a second adversary's audit of that register, and a mechanical gate over the specification space. Every point below changed the manuscript. Where a point removed a claim, the claim is gone from the paper and from the repository, and the string it was made in is listed in the project withdrawal file so that it cannot return unnoticed.

## MAJOR 1. The attack on the headline could not fail

The first adversary's finding was that "the informativeness of the null is an identity in the fitted standard error", so no data could have contradicted it.

That is correct and the construction is withdrawn. The earlier draft multiplied the fitted standard error of the specification it was defending by a fixed constant and called the product a bound. Nothing about the data enters that calculation except the standard error of the very estimate at issue, so it could not fail and it carried no information about whether the specification was the right one.

The replacement can fail and does. A known warned-country effect is injected into the observed outcome, the conditioned specification is refitted, and the rejection rate is recorded over 1,000 replications at each of seven injected sizes. On the real data the rejection rate is 0.815 at an injected effect of 0.58 percentage points, with a realised size of 0.072 at zero. On a construction in which the claim is false, with the warned indicator replaced by an indicator sharing 52.5 per cent of its variance with the conditioner, the rejection rate at the same injected effect falls to 0.604 and the attack overturns. Section 5.3 reports both.

## MAJOR 2. The candidate list was hand-written and the verdict was narrative

The second finding was that the robustness section chose its own specifications and then described the result in prose rather than reading a verdict off a registered number.

The repair is mechanical. The specification space is now derived from the analysis source by abstract syntax tree inspection, which discovers module-level literals, configuration dictionaries, loop iterables, keyword grids and comparison switches, and which refuses to build a space until every varying construct it finds is either claimed as a dimension or dismissed in writing. Four dimensions were found: the conditioner subset at 176 levels, the base quarter at 8, the end quarter at 22 and the reporting-bank floor at 4. The product is 123,904 cells, of which 39,704 are admissible and 23,744 are computable.

The verdict is now a pair of numbers with the cell that produced each. Over the whole derived space the warned coefficient runs from -0.9235 to +5.0839 percentage points. Section 5.4 and the project envelope file carry the winning cell for each extreme.

## MAJOR 3. The published robustness range was not a bound

The gate's finding was that a one-at-a-time star through the base cell reaches 207 of the 39,704 admissible cells, which is 0.52 per cent, so extremes read off it bound nothing.

Accepted in full, and the consequence is the paper's central result rather than a caveat on it. The earlier draft reported that across every specification imposing both attacks the coefficient lay between -0.236 and +0.278 percentage points. Holding the measurement window at the published values and varying only the two knobs that draft varied, the coefficient over those 247 cells runs from -0.5962 to +1.5519 percentage points. Opening the window, which the draft never did because the base and end quarters were module-level constants, widens it to the whole-space range above. Section 6.2 sets out how a well-intentioned robustness section produced a bound that was wrong by an order of magnitude.

## MAJOR 4. Four attacks reject a claim that is true

The adversary's controls established that four of the eight registered attacks return the same verdict on the construction where the claim is false and on the construction where it is true.

They are reported as inadmissible, with the computation that explains each. Three fail on power: a Holm correction over ten indicators, a control subsample of two countries, and a Holm correction over nine indicators each demand more separation than 24 to 28 countries can supply at the effect sizes the claims themselves assert. The fourth fails structurally: the curve it scores contains every under-conditioned specification, so 66.7 per cent of that curve clears the threshold on a panel built to make the claim true. Table 5 records all four. Their claims are untestable by the designs registered against them, which is neither a confirmation nor a refutation, and no claim in the paper rests on any of them.

## MAJOR 5. The vintage claim could not be tested on the source

The registered vintage attack recovers as-of-vintage country values from the December 2021 risk dashboard and its statistical annex. Recovery yields 1 of 24 countries for household debt and 0 of 24 for residential property price growth, against a registered floor of 18, so the registered escape binds.

The claim is dropped. Section 3.4 states the failure, its cause, which is that the dashboard draws per-country values as vector bars while printing only labels and axis ticks in the text layer, and the diagnostic that the highest count of country-adjacent numbers on any page of either document is 5. Vintage leakage is now an untestable limitation with the recovered count stated, not a claim in either direction.

## MINOR 1. Novelty claims with no falsification condition

Four "first" claims and one narrower one were dropped. A literature scan has no falsification condition expressible as a number on this data. Section 2.1 now reports the search, its languages and its registers, and states no priority.

## MINOR 2. An arm declared uninformative but still displayed

The binary arm was reported and then declared uninformative in the same section. It is now removed from the paper entirely. It remains in the analysis script so that the frozen results file still reproduces from source, marked there as retired.

## MINOR 3. A hedged claim

An ordering residual was described as flagged rather than claimed, which is a claim wearing a hedge. It is gone. The rank scale is now a second envelope with its own units, running from -3.2744 to +13.8344, reported in Section 5.4 with its winning cells and with no assertion attached.

## MINOR 4. Two thin country cells dropped by name

The earlier draft dropped Bulgaria and Hungary by name in a robustness cut. That exclusion is now a dimension: the reporting-bank floor takes 4 levels read off the panel's own bank counts. It is swept rather than chosen, and the winning cells in Table 4 record which floor produced each extreme.

## MINOR 5. Strata and the debt service ratio row

The starting-level strata carried a numerical claim although the high stratum contains one warned country. The claim is gone and Appendix B keeps the display, labelled as a display. The debt service ratio row runs on 11 to 12 countries, below the panel's own coverage floor; it now carries no claim, and conditioner subsets containing it are excluded from the specification space by a published-coverage rule rather than by preference.

## What did not change

The register, the estimator and the permutation machinery are unchanged. The base cell of the derived space reproduces the pipeline exactly, at -0.0200 percentage points with a standard error of 0.2076 and a permutation p of 0.92427, against the pipeline's own -0.020, 0.208 and 0.924, and the unconditional cell at +1.0038 with 0.4312 and 0.02195. The envelope is therefore evaluating the same estimator on the same data as the paper; the only difference is that it evaluates all of the cells rather than one.
