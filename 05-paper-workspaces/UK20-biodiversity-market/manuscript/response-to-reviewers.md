# UK-20 response to reviewers (round one)

The draft titled "Recovering the Spatial Risk Multiplier of England's Biodiversity Offset
Market from the Register's Own Arithmetic" was read by two referees, a conservation-policy
economist recommending major revision and an applied econometrician recommending minor
revision, and in parallel by an adversarial verifier whose only task was to try to refute the
paper's own claims against its own pipeline. The verifier checked 72 claims and returned a
verdict of minor issues only, with four findings: a distance-gradient column labelled as a
unit share when it is an allocation share, a bottom-rung share double-rounded from 15.6 to
15.7 per cent, a Table 8 caption promising ten bodies while showing seven, and the abstract's
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
"at least 14.2 per cent" floor. The two referees converged independently on the last of these
and on the framing that surrounds it.

Nothing was conceded on the strength of the reports alone. Every number the corrections needed
was recomputed against the frozen resolved sample and the whole-register allocation table
before any text was altered (`code/9x_redteam_fixes.py`, output in
`results/redteam_fixes.json`, written up in the "Red-team corrections" section of
`RESULTS.md`). The headline held and reproduces byte-identically. The direction of the finding
is unchanged and every headline number is retained. What changes is how the paper is framed
and how honestly its magnitude is bounded: the contribution is restated as measuring how hard
the statutory spatial-risk ladder bites on the realised market rather than as an audit finding
of over-delivery, the hard-floor "at least 14.2 per cent" is withdrawn as a floor and replaced
by an interval, and three verifier mislabels are corrected. One place in the review was itself
wrong on a magnitude, and it is recorded below rather than quietly adopted.

## Point-by-point

### 1. The abstract sold a mechanical wedge as a discovery of over-delivery (referee one, central)

Finding. A positive wedge is guaranteed the moment any spatial discount binds, so the
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
statement that "developers are conveyed at least 14.2 per cent more gain-site value than they
are credited with" reads as an audit finding when it is partly the metric working as intended:
a gain-site unit created far from the loss is worth less as compensation for that specific
loss, which is exactly what the discount encodes. The paper's own Discussion was agnostic
between the intended-price-of-distance reading and the unpriced-over-delivery reading, but the
abstract, the introduction's contribution paragraph and the positioning were not.

Accepted and reframed, with every number kept. The contribution is now stated as measuring the
realised bite of the spatial-risk ladder: which rung each trade lands on, how often each rung
binds, the realised multiplier distribution, and its incidence across suppliers. The title is
changed to "How Hard the Statutory Spatial Risk Ladder Bites in England's Biodiversity Market:
A Multiplier Recovered from the Register's Own Arithmetic". The abstract now leads with the
realised multiplier and the incidence of the discount (it binds on 39.1 per cent of
allocations and 32.7 per cent of credited units, with 12.4 per cent of units on the bottom
rung), presents the premium and the wedge as two economic readings of that one object, and
states plainly that the wedge's existence is the mechanical consequence of any binding
discount so that what is measured is its magnitude and incidence, not its existence. The
introduction no longer describes the premium and wedge as "three quantities no prior paper
reports"; they are three forms of one quantity. The Discussion keeps its agnosticism and the
abstract now matches it: whether the wedge is the intended price of distance or unpriced
over-delivery, the register cannot say.

> WITHDRAWN CLAIM, quoted here as the record of its withdrawal:
### 2. The "at least 14.2 per cent" floor is not a floor (verifier F4; both referees, central)

Finding. The 14.2 per cent is the premium of the geography-imputed cut, which is the least
favourable of the three defensible coverage cuts, so the standing rule as applied to those
cuts is satisfied. But the paper also discloses assumption-free bounds on H of 0.688 to 0.945,
and it never converts them into the premium currency the abstract uses. Under the upper bound,
with every unresolved unit on the top rung, the premium falls to 1.093, so over-delivery is
about 9.3 per cent, not 14.2. The word "at least" therefore asserted a hard lower bound the
paper's own arithmetic breaches downward.

Accepted and corrected. In the premium currency the paper actually uses, over-delivery equals
P minus one, the assumption-free bounds run from 60.7 per cent (all unresolved units on the
bottom rung, P = 1.6068) to 9.3 per cent (all unresolved units on the top rung, P = 1.0933),
recomputed directly from the resolved sample's gross value of 1,580.12 units and the 1,398.92
unresolved units. The hard-floor language is removed from the abstract, Section 5.4, the
Discussion and the Conclusion. The replacement statement separates direction from magnitude:
the premium exceeds one on all three coverage cuts and at both assumption-free bounds, so the
direction (the ladder bites, and developments convey more value than they are credited with)
is not in question; the magnitude is 14.2 per cent on the least favourable of the three
coverage cuts, 19.2 per cent on the directly recovered sample, and at least about nine per cent
with no imputation at all. Section 5.4 and the Discussion now report the premium at the
assumption-free bounds explicitly, and the Discussion's "honest range" sentence names the
0.688 to 0.945 assumption-free interval alongside the 0.834 to 0.906 range of defensible cuts.

### 3. The distance-gradient top-rung share is an allocation share, not a unit share (verifier F1)

Finding. Table 6's final column is computed as `(m == 1).mean()` in
`09_ladder_attack.py`, an unweighted row fraction, so it is the share of allocations at the top
rung. The manuscript body called it "the share of units on the top rung". The H column in the
same table is correctly credited-unit-weighted, so the distance conclusion is untouched, but
the label was wrong and the two quantities differ by up to about twelve points in the middle
bands.

Confirmed and corrected. The column is relabelled "share of allocations at rung 1.00" and the
body sentence now reads "the share of allocations on the top rung". The displayed values are
unchanged and are correct as allocation shares. For completeness the credited-unit-weighted
top-rung share was recomputed: 99.5, 85.8, 63.7, 56.8, 17.8 and 22.4 per cent across the six
bands. That series is not monotone, so the allocation share is both the accurate label for
the values shown and the cleaner monotone summary; a note to this effect is added to the table
caption and to `RESULTS.md`.

### 4. The bottom-rung share is 15.6, not 15.7 per cent (verifier F2)

Confirmed and corrected. 264 of 1,687 resolved allocations sit on the bottom rung, which is
15.649 per cent, or 15.6 per cent to one decimal; the code's own stdout prints 15.6. The
manuscript's 15.7 was a double-rounding of the four-decimal stored value 0.1565. Corrected in
Table 2 and in the Section 2 reconciliation with Duffus et al., and in the rung table in
`RESULTS.md`. The paired unit share (12.4 per cent) and the discounted shares (39.1 and 32.7
per cent) were already correct and are unchanged.

### 5. Table 8 promised ten bodies and showed seven (verifier F3)

Confirmed and corrected. The caption reads "ten largest responsible bodies" but only seven
rows appeared. The three omitted, all present in `ladder_supporting.json`, are now listed:
Vale of White Horse (29.88 units, H 0.983, 3.2 per cent on the bottom rung), South Downs
National Park (27.51 units, H 0.888, 1.9 per cent) and West Oxfordshire (25.45 units, H 1.000,
0.0 per cent). Every value already shown was correct. The same three rows are added to the
supplier table in `RESULTS.md`.

### 6. The interval rests on far fewer effective clusters than its nominal 158 (referee two)

Accepted and disclosed. The 95 per cent interval is a site-cluster bootstrap and carries
site-membership sampling uncertainty only, not measurement or coverage error, which are the
business of the attacks in Sections 5.2 to 5.4. Unit weight is concentrated: the single
largest importing site holds 9.6 per cent of resolved units, the top five 23.5 per cent and
the top ten 34.3 per cent, so the effective number of clusters is about 43 by Kish's measure
rather than 158. A leave-one-site-out check over the ten largest sites keeps H within 0.882 to
0.912. All of this is now stated in Section 4.3, so a reader does not take 0.838 to 0.931 as
total uncertainty or "158 clusters" as 158 independent ones.

### 7. The permutation placebo tests the identifying structure, not the headline magnitude (referee two)

Accepted. The placebo shuffles whole trades between parcels and measures the exact-reproduction
rate of the three-rung ladder; it establishes that the register's actual grouping of trades
into parcels, and not a random one, reproduces the statutory ladder, which is necessary for
identification but is distinct from the sign or size of H. The abstract previously wrote that
"the finding survives a permutation placebo". It now attributes the placebo to what it tests
(that the register's parcel grouping, not a random one, reproduces the statutory ladder, p =
0.000) and attaches the magnitude validation to the in-district falsification, the concordance
at kappa 0.55 and the distance gradient, where it belongs. Section 5.2 already framed the
placebo correctly; the change is to the abstract.

### 8. The 0.887 multiplier and the 1.19 premium look inconsistent without the Jensen note (referee two)

Accepted. The premium is the credited-unit-weighted mean of one over the multiplier and
exceeds the reciprocal of the mean multiplier, which is 1/H = 1.13, by Jensen's inequality; the
gap widens with the spread of the discount across trades. A one-line note is added in Section
5.1 so that 0.887 (11.3 per cent written down) and 1.19 (19.2 per cent more conveyed) are not
read as contradictory.

Two further minor points are taken. The Duffus et al. comparator is now flagged in Section 2
as a preprint not yet peer reviewed. The geography-imputed cut is now named at the point the
0.906 figure is stated as a missing-at-random-within-tier imputation, rather than only in the
provenance notes.

## Claims withdrawn

Withdrawal is listed here rather than left to be inferred from the diff.

1. That developers are conveyed "at least 14.2 per cent" more gain-site value than they are
   credited with. Withdrawn as a hard floor. The 14.2 per cent is the least favourable of the
   three coverage cuts, not a bound across the paper's own assumption-free scenarios, under
   which over-delivery can be as low as about 9.3 per cent. Restated everywhere as a
   coverage-cut figure with the assumption-free floor of about nine per cent alongside it.
2. That the wedge and premium are an audit finding of over-delivery, and that they are "three
   quantities no prior offset-market paper reports". Withdrawn. A positive wedge is the
   mechanical consequence of any binding discount; the premium and the wedge are two economic
   readings of the single recovered multiplier, and the empirical content is the magnitude and
   incidence of the bite, not the existence of the wedge. The direction (H below one, premium
   above one) is retained on every cut and both bounds.

Nothing in the paper's direction is withdrawn. The recovered multiplier is below one on every
defensible cut and on both assumption-free bounds; it obeys an in-district rule the estimator
never sees on 99.2 per cent of the 367 allocations where that rule binds; it recovers the
statutory 0.75 and 0.50 unprompted out of 53 candidate ladders; and it falls monotonically
with distance at Spearman minus 0.52.

## Where the fix pass found the review itself to be wrong

One statement in the verifier's report did not survive recomputation, and the record should
show it. The verifier put the assumption-free over-delivery floor at about 5.8 per cent, which
is one over the upper H bound minus one, 1/0.945 minus one. That is not the currency the paper
states its claim in. The paper's over-delivery is the premium minus one, and the premium is the
credited-unit-weighted mean of one over the multiplier, which by Jensen's inequality exceeds
one over the mean multiplier. Recomputed in the paper's own currency, the assumption-free floor
is 9.3 per cent (premium 1.0933 with every unresolved unit on the top rung), not 5.8 per cent.
Both referees computed 9.3 per cent independently and are correct. The sign point the verifier
was making, that the direction survives the upper bound, is unaffected and is adopted.

## Standing

The verifier returned minor issues only and both referees judged the paper close, one at minor
and one at major revision, with their central objection concerning the framing of a mechanical
quantity and the honesty of a magnitude floor rather than the validity of the recovery. With
those corrected the paper is more honest than the version they read and no bolder than its own
arithmetic supports. The contribution is stated as measuring the realised bite of the statutory
spatial-risk ladder; the multiplier is carried as an interval whose least favourable coverage
cut is 0.906 and whose direction survives to an assumption-free premium floor of about nine per
cent; the interval's effective clusters, the placebo's true target and the Jensen gap are now
disclosed; and every headline number is unchanged. One class of claim, the hard-floor and
over-delivery framing, was withdrawn; nothing in the finding's direction was.

We would welcome a further round. The correction pass is deterministic at seed zero, reads
every value from the paper's own JSON outputs at run time, and is released as
`code/9x_redteam_fixes.py` with `results/redteam_fixes.json`, so every number in this document
can be checked independently of our description of it.
