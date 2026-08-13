# UK-40: response to the adversarial adjudication (protocol v2, pass 2) and to the envelope check

This document records how the manuscript "Repricing the Flood: A Claims-Side
Backtest of Risk Rating 2.0 and the Limits of Validating a Modelled-Risk Price"
responds to two internal refereeing instruments: the protocol v2 adversarial
adjudication of 6 August 2026 (binding register: attacks/ATTACK-REGISTER-V2.md,
pass 2; run record: attacks/V2-RUN.md; results objects: results/v2p2_att1.json
to results/v2p2_att6.json, assembled into results/v2_results.json), and the
specification-envelope check (attacks/ENVELOPE-CHECK.md; code
code/v2/envelope_check.py; console record code/v2/envelope.log; results object
code/v2/_envelope.json).

Pass 1 of the register is preserved unmodified at
attacks/ATTACK-REGISTER-V2-PASS1-ARCHIVED.md and attacks/V2-RUN-PASS1-ARCHIVED.md,
with its results at results/v2_results_PASS1_ARCHIVED.json. Pass 2 governs, and
nothing pass 1 asserted is carried into the manuscript on pass 1's authority.

## 1 What the adjudication did

Pass 2 reduced the paper's record to six claims, dropped the rest before any
testing, and attacked each surviving claim once with a falsification threshold
fixed in advance and two synthetic controls: one in which the claim is false by
construction, on which the attack must overturn it, and one in which the claim
is true, on which the attack must leave it standing. An attack that fails either
control is deleted and its confound is reported as untestable rather than as a
result.

| Claim | Subject | Verdict |
|---|---|---|
| C1 | claims-side regime share exceeds in-force share every month of the phase-in | INADMISSIBLE (untestable by A1) |
| C2 | the 48-fold frequency gap is composition rather than risk | OVERTURNED |
| C3 | neither tariff ranks attritional loss | SURVIVES |
| C4 | within-regime premium is monotone on realised loss across bins | INADMISSIBLE (untestable by A4) |
| C5 | the pooled positive difference is an aggregation effect | SURVIVES |
| C6 | no specification shows a significant Risk Rating 2.0 advantage | SURVIVES |

The manuscript asserts exactly that set, with C1 and C4 reported as descriptions
carrying no adversarial warrant, and with C2 withdrawn and replaced by the
number its own attack produced.

## 2 The adjudication's central criticism, and why it was right

The register's diagnosis was that the paper's abstract-carrying claim is a null
and that every registered attack could only reduce power. Reweighting to a
composition on which the two books already differ by at most 0.072 is close to
an identity; the within-tract restriction removed one Risk Rating 2.0 claim in a
thousand; leaving all named events out deletes 96.7 per cent of the Risk Rating
2.0 claims and 90.7 per cent of the legacy claims, which widens the interval and
therefore pushes a null toward survival whatever the truth is. A test that
returns the same verdict on a true claim and a false one is not a test.

We accept this without qualification. Section 4.8 of the manuscript states it in
those terms, and the re-specified attacks are power-increasing or bias-removing
rather than data-removing. Table 5 is retained because a reader is entitled to
see the original cuts, but it is labelled in its own caption as a star whose
extremes are not bounds, and no range in the paper is read off it.

## 3 Claim by claim

C2, overturned, and withdrawn from the paper. The earlier draft read the
Risk Rating 2.0 to legacy claim-frequency ratio of about 48 as mostly a
composition artefact. Direct standardisation on tract by loss month by
flood-zone group, on strata holding at least 20 contracts of each regime, leaves
a standardised ratio of 20.618 with a tract-clustered interval of 17.877 to
24.236, on retained strata carrying 80.4 per cent of Risk Rating 2.0 exposure
and 47,046 of its claims. The decomposition runs 47.31 crude, 36.14 within
retained strata, 20.62 after standardisation. Inside comparable cells Risk
Rating 2.0 policies still claim at 75.05 per thousand exposure-years against a
legacy 2.08. The controls behave: 47.79 when Risk Rating 2.0 truly carries 48
times the hazard in every stratum, 0.90 when the hazard depends only on the
stratum and exposure is tilted. Section 5.7 now reports the standardised ratio,
and the interpretive sentence that the gap is mostly composition is withdrawn
by name in attacks/WITHDRAWN.txt. The replacement claim is stronger and less
comfortable: the two books are not exchangeable even inside a tract, a month and
a flood zone.

C3, survives. A programmatic factorial over geography, cell minimum, four
score normalisations and loss year, 128 cells with the winning cell printed,
reaches at most 0.6555 in 2022, 0.5719 in 2023, 0.6408 in 2024 and 0.5524 in
2025. The claim-false control clears 0.70 in every year, reaching 0.775 to
0.872; the claim-true noise control tops out at 0.559 over the same 128 cells,
so the threshold is not mis-set for multiplicity. One wording repair was
required and has been made: the earlier draft said the attritional area under
the curve stays below 0.65 in every loss year, and the factorial maximum in 2022
is 0.6555, so Section 5.6 now says that no specification reaches 0.70 and only
one of four loss years reaches 0.65.

C5, survives, restated as a decomposition. The earlier draft claimed the
difference was negative in every one of the six sampled states. Three of those
arms rest on 30, 56 and 84 legacy claims, and sign consistency on arms that thin
is not evidence; that sentence is withdrawn. What replaces it is the aggregation
gap: the pooled difference minus the exposure-weighted mean of the within-state
differences is +0.0498, interval +0.0232 to +0.0775, with +0.0285 under legacy
claim weighting and +0.0243 after dropping states with fewer than 100 legacy
claims, against an exposure-weighted mean within-state difference of -0.0337.
Controls return +0.0002 with an interval spanning zero when pooling can create
nothing, and +0.2821 when it must. Table 8 keeps the per-state rows, with a
caption saying explicitly what they can and cannot support.

C6, survives. A power-increasing enumeration over geography, cell minimum,
weighting, discriminand and window, 96 cells each with its own bootstrap and its
own minimum detectable difference, returns a maximum of +0.0736 with a lower
bound of -0.0067 and an own minimum detectable difference of 0.1047. Fifteen of
the 96 cells clear the 0.033 power gate and none of them is significantly
positive. The claim-true control, drawing both regimes' scores from one common
distribution, produces zero cells clearing the gate with a positive lower bound,
which is what makes the power-gated limb the discriminating one.

C1 and C4, inadmissible. A1's claim-true control failed: on a synthetic book
where the phase-in gap is real and large by construction, it returned an
overturning verdict, and the failure survives every variation of the two free
parameters the register left open. A4's claim-true control failed at zero noise
on a panel whose bin loss ratios increase strictly by construction, because a
five-bin monotonicity requirement at 80 per cent bootstrap agreement needs far
more claims than three of its eight arms carry. Neither result is evidence
against C1 or C4. Both descriptions remain in the manuscript, in Sections 5.7
and 5.8, each labelled in its own paragraph as carrying no adversarial warrant,
and both confounds are recorded as untestable in Section 6.6.

## 4 The envelope check, and the correction it forced

The paper's robustness evidence was a table of ten named cuts, each one step
from a base specification. That is a star, and the extremes of a star are not
bounds on the product of the choices it moves over. The check derives the space
from the pipeline's own source with the shared enumerator, which reads levels
off the code and refuses an author-supplied list.

Seven dimensions were discovered: cell geometry, scoring window, contract
minimum, event exclusion, composition reweighting, tract regime depth and bin
count. The product is 432 cells; 276 are inadmissible under three written rules,
each recording an impossibility rather than a preference; 156 remain and all 156
are computable. Before any extreme was published the base cell was reproduced
against the pipeline: +0.0161245253 against +0.0161245253 on the difference in
area under the curve, and 13.8445473166 against 13.8445473166 on the top-bin
loss ratio.

The result changes two things in the paper.

First, the range. The true minimum is -0.0235, at tract cells with a 10-contract
minimum, all named events removed and only both-regime tracts retained; the true
maximum is +0.0758, on the subcell panel at a 50-contract minimum with Hurricane
Ian removed and pooled-composition reweighting. The star reached 10 of the 156
cells and would have published -0.0134 to +0.0194. It understated the range by
0.0101 at the low end and 0.0564 at the high end. Both winning specifications
are printed beside their numbers in Table 6.

Second, the direction. The project's standing rule selected the smallest value
in the robustness table as the least favourable defensible cut. For a claim that
the new price delivers no gain, the hostile direction is the largest value, so
that rule as applied selected the number most favourable to the paper's own
conclusion. The abstract no longer carries -0.0134 in any role, and the phrase
naming that rule is withdrawn.

The disciplined reading required one further step. Eight of the 156 cells carry
an interval excluding zero on the positive side, which read naively would
overturn the paper. Not one of the eight is powered: they are one corner of the
space, the subcell panel at a 50-contract minimum with Ian removed, with own
minimum detectable differences of 0.0988 to 0.1022, three times the gate. Among
the 36 cells that do clear the gate the largest difference is +0.0181, interval
-0.0056 to +0.0397, and none is significant in either direction. Section 5.3
reports the derived space, the power gate and all eight of those cells,
rather than reporting the range of the difference alone.

## 5 What was withdrawn, and where it is recorded

Every string below is listed in attacks/WITHDRAWN.txt and appears nowhere in the
live workspace.

1. The interpretation of the 48-fold frequency gap as mostly composition.
   Overturned by A2; replaced by the standardised ratio of 20.618.
2. The least-favourable-cut rule as applied, and -0.0134 as the abstract's
   number. Replaced by the envelope of Table 6, whose extremes are -0.0235 and
   +0.0758, and the power gate of Table 7, at which the largest powered
   difference is +0.0181.
3. The claim that the difference is negative in every one of the six sampled
   states. Replaced by the aggregation gap of +0.0498.
4. The top-to-bottom loss-ratio tilt ratio as a reported statistic. Retired for
   numerical instability; the bin vectors are reported instead, and the top-bin
   loss ratio is shown to range from 0.0410 to 18.6213 over the derived space,
   which is why it is context and not a verdict.
5. Withdrawn: the description of the head-to-head as resting on a five-year
   record. It rests on one loss year; the longer leg has no legacy comparator
   and is labelled Risk Rating 2.0-only wherever it appears.
6. The claim that the attritional area under the curve stays below 0.65 in every
   loss year. Repaired to the factorial's own maxima.
7. Withdrawn: the claim that the monthly phase-in gap survived every cut put to
   it. A1 is inadmissible, so it survived no cut and none is claimed for it.

Separately, and recorded as a sourcing failure rather than as a withdrawal: the
earlier draft reported a completed novelty sweep of the actuarial venues and
rested a first-ever claim on it. The project record states that this sweep is
outstanding. The sentence is removed, Section 2.5 now says plainly what has not
been done, and no priority claim rests on it anywhere in the submission set.
This is a claim that cannot be sourced, not a claim an attack overturned, and it
is listed under its own heading in attacks/WITHDRAWN.txt so that the sweep still
enforces its absence.

## 6 Target journal

The paper is submitted to the Journal of Risk and Insurance. The object is a
deployed rating plan scored against realised claims, and the two portable
results, a power-gated discrimination envelope for a public tariff and a
demonstration that the register's rating-regime marker is not exchangeable, are
addressed to that readership. The project's verified submission-facts file
carries no entry for this title, so no submission fee, article processing
charge, decision timeline or abstract word limit is asserted anywhere in the
submission set, and each must be checked against the publisher's own guide for
authors before submission. Climate Policy, which the file does record, is the
recorded alternative, with the North American Actuarial Journal as the
actuarial-venue option.
