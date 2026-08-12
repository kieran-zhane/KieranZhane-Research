# UK-36 response to reviewers (round one)

The draft was read by an adversarial verifier whose only task was to try to refute the paper's own claims against its own pipeline, working blind to the code and to the results, and then by a measurement pass that derived the paper's specification space from the estimating source and evaluated the statistic on every admissible cell.

The verifier registered eleven attacks, each admissible only if a construction in which the claim is false returned OVERTURNED and a construction in which it is true returned SURVIVES. Four attacks cleared that two-sided gate. Three of the paper's nine kept claims were overturned on those four; the other six were dropped because their attacks could not be shown capable of failing, which is a verdict on the attack and not a defence of the claim. The measurement pass then found that the paper's published robustness range was a one-at-a-time star touching 24 of the 194 admissible cells and missing both true extremes.

Nothing was conceded on the strength of a report alone. Every number below was recomputed against the frozen estimation samples before any text was altered, and the attack script's own verdict string was replaced and the script re-run, which reproduced its results object apart from that string. The rung estimates are unchanged and reproduce exactly: the conditional England and Wales gradient is still 1.114 and the year-fixed-effects rung still 0.949. What changed is the framing, the reporting device, and eleven claims that are now withdrawn.

## Point-by-point

### 1. The published robustness range was a star, not a bound (measurement pass, central)

Finding. The earlier draft reported one hand-chosen least-favourable cut per jurisdiction and treated those four cells as the paper's defensible range. Four cells chosen by an analyst, each of a different kind, are not a bound on a product space.

Accepted, and replaced by a mechanical enumeration. The space is now derived by parsing the two analysis scripts with a tool that refuses a hand-written candidate list and refuses to build until every varying construct it finds is claimed or dismissed in writing; it refused eleven times on this paper. Five dimensions, a product of 3,024 combinations, 194 admissible after eight exclusion rules, 189 computable. The gradient runs from 0.5994 to 1.5718 over that space. The star through the base cell would have reported 0.9494 to 1.4805, so the true minimum lies below it and the true maximum above it. Each of the four withdrawn cuts was above its own jurisdiction's true minimum, by 0.1221 in England and Wales.

### 2. The cross-country meta-analytic pool has no estimand (verifier, D1)

Finding. The paper pooled four coefficients on four institutionally different dependent variables and reported heterogeneity statistics across them. Inverse-variance weights give the least precise leg almost no weight and almost no contribution to a heterogeneity statistic, so a homogeneity result there is an algebraic consequence of imprecision rather than evidence.

Accepted in full. Every pooled figure and every heterogeneity statistic is withdrawn. Table 3 now has four jurisdiction columns and no pooled column, and Section 4.3 states why. Comparisons across jurisdictions are made in words, about sign and about whether an interval excludes one, and the envelope in Section 5.6 reports the range each jurisdiction occupies over its own 63, 47, 39 and 40 admissible cells.

### 3. "Replicates in one jurisdiction" is a statement about cluster counts (attack A3, OVERTURNED)

Finding. England and Wales carries 312 clusters, France 98, the Netherlands 286 and Scotland 32. A count of jurisdictions whose interval excludes one is therefore largely a count of precisions.

Accepted, and now reported as a result rather than repaired away. Resampling the England and Wales panel 1,000 times at the Scottish cluster count and refitting the conditional rung, the interval lies entirely above one in 19.2 per cent of draws; at the French count 40.0 per cent; at the Dutch count 99.5 per cent. Section 5.7 reports these resampling shares and the cluster counts they are computed at, and the manuscript makes no claim of the withdrawn form anywhere. The same exercise found that on a synthetic panel with no gradient the procedure returns an interval excluding one in 13.4 per cent of 32-cluster draws against a nominal 5, and that over-rejection is now stated beside the Scottish intervals.

### 4. The audited Irish absence was a property of the search (attack A8, OVERTURNED)

Finding. The claim that no sub-national machine-readable Irish distress outcome exists was made by opening one portal. A programmatic enumeration of 12,908 CSO cubes and 18 courts files, with two decoy records injected to test the geography-and-concept conjunction, found CSO HSQ13, Local Authority Loan Arrears, carrying a Local Authority dimension, plus four survey debt cubes carrying a Region dimension. Neither decoy was flagged, so the enumerator is sound.

Accepted and the claim withdrawn. Table 1 now records the Irish leg as scoped and not built, and Section 3.6 names HSQ13, states that an Irish leg is buildable, and gives the two reasons this paper does not build it: HSQ13 covers local authority loans rather than the commercial mortgage book the other four outcomes describe, and adding a fifth jurisdiction after the specification space was derived would put a leg into the envelope that the pre-specification never contained.

### 5. The fuel attribution cannot be separated from its correlates (attack A2, inadmissible)

Finding. Off-gas share is also a rurality, tenure, dwelling-age and household-age index. The attack built to test whether the reversal is fuel-specific failed its own false-world control on both passes, so it is not capable of returning a verdict in either direction.

Accepted. The attribution is withdrawn and the measurement is kept. Section 5.3 now reports that conditioning on off-gas share moves the England and Wales estimate from 0.949 to 1.198 while conditioning on deprivation alone leaves it at 0.964, and states in terms that this is a property of the specification and not an attribution to the carrier. One place in the review was itself wrong on a premise and it is recorded rather than quietly adopted: an amendment asserted that the mains-gas share is an exact affine transform of the off-gas share, which would have made one of the seven controls a restatement of the treatment. It is not, because unknown fuel carries 1.63 per cent of certificates on average; the correlation is minus 0.916 and the amendment's exclusion rule therefore excluded nothing.

### 6. The Dutch vintage audit was a near-identity on the untouched population (verifier, U3)

Finding. The reassignment rule sends a certificate on a defunct municipality code to the modal live code among certificates sharing its four-digit postcode district, and the reported accuracy was computed on the certificates the rule never moves. Dutch postcode districts nest inside municipalities almost everywhere and each audited certificate votes for its own answer, so the statistic measures the nesting of the geography.

Accepted and the audit withdrawn. What replaces it is a coordinate of the derived space rather than a validation: whether the exposure is built from live municipality codes alone, dropping every defunct-code certificate rather than reassigning it, is one of the six levels of the window and subset dimension, and it appears in the Dutch envelope. The rule itself is described plainly, resolving 484,315 of the 503,140 defunct-code certificates and leaving 0.33 per cent of all certificates unassigned.

### 7. The Scottish positive control did not fire (verifier, D7)

Finding. The Scottish deprivation coefficient has a p-value of 0.13 on 32 clusters and was recorded as passing on direction alone, which means both a significant and a non-significant result were admissible.

Accepted. The Scottish positive control is withdrawn and Section 5.9 says so. No Scottish null is licensed anywhere on its strength; the Scottish rows stand as unpowered rows. The one Scottish point claim the paper still makes, the within-gas estimate of 0.604 whose interval lies below one, carries its own evidence of detection and does not need a control to license it. The French income-against-poverty comparison is withdrawn for a related reason, the two conditioners being near-collinear at departement grain.

### 8. The gradient could be entirely between areas (attack A10, SURVIVES)

Finding. The exposure is time-invariant within area, so year fixed effects absorb none of it and every estimate in the ladder is a comparison between areas.

Tested and reported. A cumulative exposure built from the England and Wales lodgement-year aggregate joins the sample at a rate of 1.000000 with no unmatched areas, and its within-to-between standard deviation ratio is 0.3668, so within-area identification exists. With year fixed effects it returns 1.1212; adding local authority fixed effects, which removes every between-area comparison, returns 1.2999. Removing between-area comparison leaves the association larger, not smaller. Section 5.8 reports this as a single design check for one jurisdiction and it is deliberately not in the envelope, whose exposure coordinate is the one the pre-specification fixed.

### 9. The dose-response reading of the fuel correction (verifier, D4)

Finding. The paper claimed that the size of the fuel correction tracks the national heating stock. Its own table contradicts that: France has the highest median off-gas share at 62.9 per cent and among the smallest movements, smaller than the Dutch movement at an off-gas share of 2.97 per cent.

Accepted and withdrawn. Four countries cannot carry a dose-response and these four do not point that way. Section 5.3 now reports the heterogeneity of the movement as an unexplained heterogeneity.

### 10. Attenuation from a noisy instrument (anticipated objection)

The exposure is built from a modelled letter band with documented test-retest error, and only 48 per cent of England and Wales repeat pairs stay in band. Three features of the design answer the objection and Section 6.2 sets them out: the exposure is an area aggregate over a median of 41,838 certificates per authority, so independent certificate-level error averages down in the share; the same construction on the same rows recovers a 2.04-fold deprivation gradient; and attenuation shrinks estimates towards one, whereas the finding here is an envelope from 0.5994 to 1.5718 and a within-gas estimate of 1.481 sitting beside one of 0.604 on the identical specification.

## What the paper now claims, and what it does not

It claims a bound, reported with the winning cell beside every extreme, and three measurements inside it: the movement of the coefficient under a fuel control that the field never uses, the cluster-count decomposition of the cross-country count, and the within-area estimate for one jurisdiction. It does not claim to overturn any loan-level result, does not average across four institutionally different outcomes, does not attribute the coefficient movement to the heating carrier as against its correlates, and does not assert an Irish absence. It is smaller than the draft it replaces and every number in it survives its own attack.
