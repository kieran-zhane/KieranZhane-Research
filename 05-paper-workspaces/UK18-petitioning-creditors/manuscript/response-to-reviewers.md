# UK-18 response to reviewers (round 1)

The draft titled "Who Pulls the Trigger? Petitioning-Creditor Identity and the Enforcement
Cycle in UK Compulsory Liquidation" was returned by two referees, both recommending major
revision, and in parallel by an adversarial verifier whose only task was to refute the
paper's claims against its own pipeline. The verifier checked 90 claims and returned a
failing verdict with one material finding, a Methods-versus-code misdescription of the
conversion analysis, and five minor ones. The referees' principal objections were the
estimand (the census records advertised petitions, not petitions presented), the
abstract-carrying rise figure (a joint cut one referee showed to be internally incoherent
and the other showed not to be least favourable), the uncertainty carrier for the headline,
the folk-figure rejection, the conversion analysis, and a wrong-formula MDE.

Nothing was conceded on the strength of the reports alone. Every finding was recomputed
against the stored panel before any text was altered (`code/9x_redteam_fixes.py`, SEED=0,
output `results/redteam_fixes.json`, written up in the "Red-team corrections (round 1)"
section of `RESULTS.md`). Most held. Several were implemented differently from what the
reviewer proposed because the recomputation showed the proposal to be either infeasible on
the data or a repetition of the error under correction, and four reviewer statements did
not survive recomputation; those are recorded below rather than quietly dropped, because a
response that reports only the hits is not a record.

The revision withdraws the abstract's rise figure outright, rescopes the estimand to
advertised petitions, replaces the headline's uncertainty carrier, corrects the conversion
analysis and the MDEs, and adds three audits the draft should have carried. The headline
level, both year-pair nulls, the plateau reading, the volume decomposition and the
credit-risk conclusion all survive, some strengthened.

## Point-by-point

### 1. The estimand: advertised petitions, not petitions presented (referee 2, major point 1; their strongest objection)

Finding. The paper measured who advertises winding-up petitions and reported it as who
presents them. Advertisement follows service and precedes the hearing (r. 7.10 IR 2016);
petitions settled, withdrawn or restrained before gazetting never enter the record, the
selection operates through the collection-threat mechanism the paper itself invokes, and
its direction plausibly inflates the HMRC share and the conversion rates.

Accepted in full; fixed with scope, as it must be, since no re-cutting of Gazette data can
observe petitions that were never gazetted. The abstract's first sentence is corrected, the
estimand in Methods 4.1 now names advertised petitions as part of the population
definition, every headline statement is rescoped, the conversion analysis is restated as
conditional on advertisement, the likely direction of the selection is stated in the
abstract (the HMRC share of petitions presented is at most the share advertised), and
advertisement selection is now the first limitation in Section 6.4. The Ministry of Justice
Civil Justice Statistics Quarterly reconciliation, which counts presentations and would
size the gap, is promoted to required pre-submission work with the advertised-to-presented
coverage ratio to be reported by year; the series is not on disk and no external data were
fetched in this round, so the reconciliation is a commitment, not a delivered number, and
the paper says so.

### 2. The +17.1-point (1.48x) rise is withdrawn (referee 1, major point 6; referee 2, major point 3)

Finding. The abstract's least favourable rise multiplied the H2-2022-rebased census rise
(+22.7 pp) by a firm-mix attenuation factor (0.751) that the paper's own attack A4 shows is
mostly a dissolved-firm selection artefact (coverage-stable pairs give 0.94 to 1.11); the
factor applied (0.7509) differed from the factor quoted in A4's text (0.764) without
disclosure; the number carried no interval; and it was not the smallest member of the
paper's own menu: referee 2 computed the like-for-like H2-to-H2 rise at +19.9 pp and a
2023-plateau rebase at +7.7 pp.

Confirmed on every count and the claim is withdrawn, not repaired. Recomputation verifies
+19.9 exactly (H2 2022 at 35.5 per cent of 2,204 petitions to H2 2025 at 55.4 per cent of
3,186) and +7.7 on the 2023 base. We did not adopt referee 2's attenuated variant (+15.0)
for the same reason the original number fails: multiplying any member of the family by an
attenuation factor the attack has invalidated repeats the error under a smaller number.
The manuscript now reports the base-dependent family in full (+31.0 crude with Jeffreys
interval 29.2 to 31.4; +22.7 on H2 2022; +19.9 like for like; +7.7 on the 2023 plateau),
states that H2 2022 is itself inside the resumption transient so no admissible
within-window base exists for a single rise figure, and quotes the family's range in the
abstract with no headline rise number. The growth claim is re-anchored on the volume
decomposition (point 3), exactly as referee 2 proposed.

### 3. The recovery decomposition gains an interval and strengthens under rebasing (both referees, minor)

Finding. The 87.4 per cent HMRC share of the post-CIGA volume recovery carried no
uncertainty, and the base-year objection that dismantles the share rise was never applied
to it.

Confirmed and computed. Jeffreys Monte Carlo propagation gives 83.1 to 91.7 per cent on
the calendar-2022 base. Rebasing on annualised H2 2022 raises the share to 98.6 per cent
(92.4 to 105.6; above one means non-HMRC annual volume fell on that base), confirming
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
referee 2's direction claim exactly: every rebasing that answers the CIGA objection makes
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
A1 stronger, so the calendar figure is the least favourable member of its family and is
what the abstract carries, now with its interval.

### 4. The conversion analysis: Methods did not match the code, and the sign-flip inference was wrong (verifier M1, material; referee 1, major point 5; referee 2, major point 2)

Finding. Methods 4.4 claimed both arms test conversion to "a Gazette winding-up order or an
official compulsory-liquidation record"; the code's name arm matches Gazette orders only.
The split labelled "by creditor type" is a template-proxy split (HMRC-template against the
rest), undisclosed in Section 5.5. The two published arms differed in outcome universe and
population as well as matching key, so attributing their sign flip to the key alone did not
follow. The abstract quoted the more favourable arm (66.7 per cent) without conditioning.

Confirmed, and the recomputation goes further than the reviewers asked. The reviewers'
preferred completion, running the name arm against the official record too, is infeasible:
the record-level official file carries company numbers but no company names, which the
reviewers could not have known without the file open. Instead the three confounded
dimensions are separated by holding two fixed at a time. On the numbered subset with the
Gazette-order outcome, switching the matching key moves the comparison from 9.5 points
against the comparison arm (number key, p < 0.001) to exactly 0.0 points (name key,
p = 0.99); adding the official record to the numbered arm moves it to 2.8 points the other
way; extending the name arm to the full window gives 2.3 points. The published inference
("an artefact of the matching key") is replaced by the correct and stronger statement: the
comparison is not identified at this coverage, in any direction. Section 4.4 now describes
each arm's actual outcome set and population; Section 5.5 names the proxy, quantifies its
contamination (10.1 per cent of the comparison arm is HMRC, attenuation 0.90) and corrects
the MDE to an effective 3.57 pp on the creditor scale; the "would have been detected"
sentence is withdrawn (the binding problem is identification, not power, as referee 1's
minor point said); petitioner substitution under r. 7.17 is discussed; the official
record's geography (England, Wales and Scotland; the 61 numbered NI petitions convert to an
official record at exactly zero) is disclosed; and the abstract quotes the conversion range
60.6 to 66.7 per cent with the conditioning stated, least favourable end first.

### 5. The MDE formula: a multiplier of 2 where the paper promises 2.80 (referee 2, major point 5)

Finding. Methods defines every MDE at 80 per cent power; `13_support.py` computed the
census-strata MDEs as 2 x SE, a significance bound. Referee 2 predicted "about 5.0pp".

Confirmed. Corrected figures: 5.1 pp for the 2023-2024 null and 5.0 pp for the 2025-2026
null, against observed differences of 0.7 and 0.1 pp; both nulls survive comfortably. The
25.6 against 25.7 pp inconsistency the verifier flagged is a sample-size artefact ((60, 60)
against (60, 59)) and both figures now appear with the reconciliation. Every other Table 6
entry was re-verified against its code path.

### 6. The uncertainty carrier for the headline (referee 1, major point 3)

Finding. The abstract attached the day-clustered bootstrap interval (49.4 to 52.5) to the
headline although the degenerate strata carrying about 84 per cent of census weight
contribute zero variance to it, the replicate estimator substitutes point rates for empty
strata and renormalises over labelled strata (both undisclosed and both shrinking the
interval), the sample was drawn as a random sample of notices rather than days, and the
paper's own Section 4.2 rejects plug-in variances on exactly this ground.

Confirmed against the code and accepted. The Jeffreys Monte Carlo interval (49.6 to 53.4)
is now the interval attached to the E2 point in the abstract, Table 1 and the conclusion.
B6 is retained as a robustness row with an honest statement of what it can and cannot
detect at mean cluster size 1.2 to 1.6, and its substitution rule is documented in Methods.
The day-clustered rise interval is demoted to a recorded figure with the reason stated (the
pooled rates difference out, making it artefactually tight). None of this moves any
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
conclusion: the least favourable admissible interval remains E1's 44.6 to 55.9 and the
majority statement was already scoped to it.

### 7. The folk-figure rejection was mechanically false as a universal (verifier; referee 1, major point 4; referee 2, minor)

Finding. "The practitioner folk figure of about 60 per cent lies outside every interval
computed here" is contradicted by the paper's own 2025 intervals (56.8 to 60.4
day-clustered; 56.9 to 60.9 Jeffreys), the 2026 intervals, the E1 2025 Wilson interval and
the 2016 anchor.

Confirmed by mechanical check over every interval in the released JSONs. The corrected
statement appears everywhere the claim did: 60 per cent lies outside every 95 per cent
interval for the 2022-2026 window share and inside the 2025 and 2026 year intervals, so
the folk figure fails as a description of the window average and cannot be rejected as a
description of the current period. Referee 1's reading, that a recently formed rule of
thumb most plausibly describes the current period, is adopted in the introduction.

### 8. The rate-homogeneity assumption (referee 1, major point 2)

Finding. All year-level and month-level figures apply stratum rates pooled over the window
to period-specific template mixes; the assumption was never stated, the leave-one-year-out
check lacks the power to validate it at the claimed precision, and the monthly series is a
template-mix index.

Accepted. Section 4.1 now states the assumption explicitly, with the B3 power caveat
(about 25 pp per year). The requested sensitivity band is computed: letting the two mixed
strata move anywhere inside their pooled Wilson intervals in any year moves the 2025 share
by at most plus or minus 2.4 pp (56.4 to 61.1) and bounds the crude rise within +27.3 to
+35.4; the plateau, both nulls and every step direction survive. Section 5.7 now presents
the monthly series as a template-mix index calibrated by pooled rates and describes the
December-January seasonal as a seasonal in the filing-route mix. The full-text fetch
(point 12) removes the assumption entirely. The band is worst-case rather than the
hierarchical model the referee sketched; on 23 and 6 labelled notices a hierarchical
year-varying-rate model would return the prior, and the bound is the honest version.

### 9. The Advocate General and classifier audits (referee 2, major point 4)

Finding. The classifier routes bare "Advocate General" strings to government_other; the
manuscript documented neither the rule nor any classifier audit; the bank pattern mixes
named institutions with generic suffixes on a 14-notice cell; the submission-form stratum's
Scottish attribution was asserted rather than shown.

Audited, with mixed outcomes for the referee. The Advocate General risk is empirically
empty: all 16 Scottish-route HMRC notices retain the Commissioners for HM Revenue and
Customs phrase and classify correctly on it, zero bare Advocate General strings occur
anywhere in the labelled sample, the eight government_other notices are three Secretary of
State and five Northern Ireland rating-authority petitions, and the recode sensitivity is
exactly +0.00 pp on the headline (see "Where the reviewers were wrong", item 1). The bank
audit went the other way and against the draft: all 14 in-cell names are genuine banks or
finance companies, but the false-negative sweep of the residual bucket the referee asked
for found six petitions by finance companies the pattern missed (an insurance premium
finance lender on five notices, an equipment lessor, a bridging lender). Recoding them
gives 6.1 per cent (2.9 to 9.3) against the published 4.5 (1.5 to 7.5); the paper now
quotes 4.5 as a lower bound with the recode ceiling alongside, and the credit-risk
conclusion survives at either figure. The submission-form stratum is confirmed to carry no
company number on any of its 1,798 census notices and is relabelled "Edinburgh or Belfast
submission form", with the edition field settling the sample attribution (23 of 24 are The
Edinburgh Gazette). Section 6.1 is rescoped to the compulsory-liquidation component of
default labels, as the referee required, with the administration and receivership channels
named as where secured lenders actually act.

### 10. Small statement corrections (verifier, minor; referee 2, minor)

All confirmed and corrected. Six of the nine strata are degenerate (five at exactly 0, one
at exactly 1), not five; corrected in Sections 3.3, 4.2 and 6.4 and in the `11_headline.py`
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
docstring, which also had 0 of 13 for a 0-of-12 stratum. Northern Ireland's share peaks at
3.8 per cent in 2025 and the window endpoint is 2.9 per cent; "across the window" corrected
in Sections 3.2 and RESULTS. The HMRC-over-residual factor is 1.36, not the 1.35 produced
by rounding display values. The abstract's estimator description now says 298 parsed
in-window notices rather than "a 360-notice labelled sample". The A4 text now discloses
both attenuation factors (0.764 calendar, 0.751 H2-based) and no longer says the
coverage-stable windows remove the effect "entirely". The leave-one-year-out divergences
now carry the joint test referee 1 requested: chi-square 5.57 on 5 df, p = 0.35. The
admissibility rule the least favourable comparison uses is now defined in Section 4.2 (E0
and the 2016 anchor are the two exclusions, each on the paper's own diagnostics). A
partnership and contributories sentence completes the initiation-margin accounting in
Section 3.1. Table 5's estimator choice is now explained (no creditor type other than HMRC
has a degenerate template, so E2 cannot be built type by type).

### 11. Figures and reference housekeeping (both referees, minor)

Partially deferred. A visual abstract built from the released JSONs now exists
(`figures/visual_abstract.png`), showing the corrected headline with its interval family,
the withdrawn rise beside its replacement family, the conversion non-identification and
the volume decomposition; the 55-month series it draws is deposited machine-readably in
`results/support.json`. A full production figure set (the monthly series with policy
shading as a numbered manuscript figure, the Stage-0-versus-census year profile) and the
archiving of the practitioner references [10]-[12] with capture dates are production work
scheduled with the pre-submission pass, alongside the target-journal housekeeping both
referees noticed. The seasonal-factor block in `attack.json` that mismatches the backfill
frames' actual July span is noted in RESULTS as a deposit defect to be cleaned at the same
pass; nothing in the manuscript relies on it.

### 12. The binding limitation is self-imposed and removable (referee 1, major point 1 and strongest objection)

Finding. The identity variable rests on 1.22 per cent of the census; the authors themselves
cost the complete full-text fetch at 27.4 hours and state it would convert every estimate
into arithmetic; a measurement paper that possesses its population and submits the sample
has not finished the measurement.

Accepted without qualification, and not performed in this round, which we state plainly
rather than obscure: this revision round ran no network retrieval, and a 27.4-hour
fair-use fetch does not fit inside it. What the revision does is stop the manuscript
claiming otherwise. The abstract and Section 3.2 now state the labelled fraction and the
fetch cost; Section 6.5 names the fetch as required before submission, in the referee's
own terms, with the post-stratification machinery redesignated as the validation exercise
it will become; and the targeted top-up alternative (raising the two mixed strata and NI
to about 50 labelled notices each) is recorded there as the minimum acceptable fallback if
the full fetch is blocked, with the attack to be re-run either way. Every claim that
survives in the meantime is scoped as a survey estimate of the advertised-petition census,
which after this revision is what the paper says it is.

## Claims withdrawn

1. That the least favourable admissible reading of the 2022 to 2025 rise is +17.1
   percentage points, a factor of 1.48. Withdrawn in full, from the abstract, Section 5.3,
   Table 4 and the conclusion. The construction multiplied the H2-2022 rebase by a firm-mix
   attenuation the paper's own attack invalidates, applied a factor other than the one it
   quoted, and was not least favourable within its own menu. Replaced by the base-dependent
   family +7.7 to +31.0 with no single headline number.
2. That the practitioner folk figure of about 60 per cent lies outside every interval
   computed here. Withdrawn as a universal. It holds for every interval on the window
   average and fails for the 2025 and 2026 year intervals, and the corrected two-sided
   statement appears wherever the claim did.
3. That the two conversion arms' sign flip is an artefact of the matching key. Withdrawn
   and replaced: the arms differed in outcome universe and population as well as key, and
   the like-for-like recomputation shows the comparison is not identified in any direction.
4. That a true by-creditor conversion difference larger than about 3 points would have been
   detected. Withdrawn. The MDE applies to the template split (3.21 pp; effective 3.57 on
   the creditor scale), and the binding failure is identification, not power.
5. That two thirds of petitions convert, stated unconditionally. Withdrawn as stated;
   replaced by the range 60.6 to 66.7 per cent across matching keys and outcome records,
   conditional on advertisement, on the population of advertised petitions.
6. That firm mix's 2022-2025 attenuation is "retained as a conservative bound because the
   standing rule requires the least favourable cut". Withdrawn as a justification: an
   invalidated correction does not become a bound by pointing at the rule that would
   require a valid one.

Nothing in the paper's direction is withdrawn. The level (50.6 per cent, least favourable
admissible interval 44.6 to 55.9), both year-pair nulls at their corrected MDEs, the
plateau, the blocked pre-COVID verdict, the volume decomposition (87.4 per cent with its
new interval, rising under every rebase) and the credit-risk conclusion all stand.

## Where the reviewers were wrong

Recorded with the same prominence as the concessions.

1. Referee 1 suggested functionally-HMRC Advocate General petitions routed to
   government_other could raise the level by up to 1 to 3 points, and referee 2 pressed
   the same routing rule and the sheriff-court stratum as undisclosed risks. The audit
   finds zero bare Advocate General strings in the entire labelled sample; every Scottish
   HMRC filing carries the Commissioners phrase and classifies correctly; the eight
   government_other notices are Secretaries of State and the Northern Ireland rating
   authority; the recode sensitivity is +0.00 pp. The routing rule existed and is now
   documented, but the bias does not.
2. Both referees proposed completing the name-match arm against the official record. The
   official record-level file contains no company names, so the completion is impossible;
   the like-for-like decomposition delivered instead answers the same question with the
   data that exist.
3. Referee 2's suggested adoption of an attenuated like-for-like rise (about +15.0)
   repeats the withdrawn error: the attenuation factor is the invalidated quantity, and no
   member of the family should be multiplied by it. The unattenuated +19.9 they computed
   is confirmed exactly and reported in the family.
4. The verifier listed the 2016 anchor's Wilson interval among the intervals containing 60
   per cent that falsify the abstract's universal claim. It does, but the paper had already
   ruled that anchor inadmissible (design effect 23.5); the corrected folk-figure statement
   rests on the 2025 and 2026 year intervals, which are admissible, so the verifier's
   counterexample list was right in conclusion and partly wrong in support.

## Standing

Two referees judged the paper unpublishable as it stood, for reasons that were correct in
substance: the abstract carried a rise figure whose construction the paper's own attack
invalidates, the estimand was named wrongly, the conversion Methods misdescribed the code,
and an MDE was computed with the wrong formula in the table that exists to keep nulls
honest. All of that is now fixed or withdrawn, and the two audits the review forced made
the paper better in opposite directions: one dissolved a suspected bias to exactly zero,
the other found six lender petitions the classifier missed and moved a headline
composition figure against the draft's favour, which is reported with the same prominence.
The paper is more limited than the version the referees read, and says so in its own
abstract: it measures advertised petitions, by survey, pending a fetch it has costed at
27.4 hours and now names as required. Within that scope its headline survives every check
either round could construct: 50.6 per cent with a least favourable admissible interval of
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
44.6 to 55.9, no majority claimed, a volume recovery that is 87.4 per cent or more one
creditor on every base, and a compulsory-liquidation flag that is not a lender decision at
either end of the audited lender share.

The full recomputation is deterministic at seed zero, runs in under a second from the
stored panel, and is released as `code/9x_redteam_fixes.py` with
`results/redteam_fixes.json`, so every correction in this document can be checked
independently of our description of it.
