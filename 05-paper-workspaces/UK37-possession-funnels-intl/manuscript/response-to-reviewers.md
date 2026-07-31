# UK-37 response to reviewers (round 3): the paper is not the paper you reviewed

This document accompanies a manuscript whose subject has changed. Rather than
answer the previous round's findings against a draft that no longer exists, it
does four things: it states the certification result that forced the change, it
records what was withdrawn and how completely, it answers the adjudicator's
three mechanical findings, and it then goes back through the earlier findings
and marks each as adopted, moot or still open.

We have not preserved the earlier rounds' responses as an annex. They restate,
at length, numbers belonging to a claim that is now withdrawn, and reproducing
them here would defeat the repository-wide withdrawal operation described in
section 3. They remain in the project's version history.

## 1. What happened

The previous draft's headline was a cross-country matched-severity comparison
between two European enforcement systems, with a within-country perimeter
decomposition beside it as supporting evidence, and a United States judicial
contrast as a third arm.

Under adversarial protocol v2 the project was certified with four separated
roles on each claim. A DESIGNER wrote the specification and saw no results. An
ADVERSARY, who saw only the specification, the data dictionary and the raw
schemas, and who opened neither the analysis code nor any result, wrote five
attacks, fixed each computation, and fixed a NUMERIC falsification condition in
advance. An ANALYST implemented them exactly as registered, with no authority
to alter a condition. An ADJUDICATOR, who wrote none of the above, read each
computed statistic against its registered threshold. The protocol additionally
required every attack to be run unchanged on a constructed case where the claim
is false by construction, and shown to return a rejection there, before its
result on real data was admissible.

All five attacks fired on their constructed cases, so all five results are
admissible. The verdicts were:

| attack | subject | verdict |
|---|---|---|
| A1 stock saturation and duration composition | cross-country | OVERTURNED |
| A2 definitional degrees of freedom | cross-country | OVERTURNED |
| A3 measurement variance against institutional variance | cross-country | OVERTURNED |
| A4 censoring, portfolio exit and classification | United States | WEAKENED |
| A5 product mix, moving boundary, geographic scope | within-country | SURVIVES |

The supporting evidence outlived the headline. The paper has been rebuilt
around the within-country contrast, which is what A5 tested and what survived
every registered specification. The cross-country arm is withdrawn in full. The
United States arm is retained as a secondary and explicitly weaker contrast,
restricted to the statistic that survived A4.

We think the asymmetry is the most useful thing in the submission. One arm died
and one arm lived under an identical procedure, run by the same adversary in
the same session against the same falsification standard. That is the strongest
available evidence that the surviving arm is not an artefact of the procedure,
and it is why we report the failure at length rather than quietly dropping it.

## 2. The new claim, in one paragraph

One regulatory return splits a national mortgage book at the conduct-regulation
perimeter and publishes both halves quarterly under identical definitions,
enforced through the same courts, against the same housing market. Between 2009
and 2024 the FCA-regulated half's possession rate per arrears case fell
6.637-fold, from 169.78 to 25.58 per 1,000. The non-regulated half's did not
fall: 93.85 per 1,000 in 2009 and 108.53 in 2024. The ratio of the two falls is
7.674 in 2024, with a 95 per cent Poisson bootstrap interval of 7.313 to 8.059.
Run on every year the return covers, it rises from 1.018 in 2010 to 7.674 in
2024, excludes 1 in fifteen of sixteen years and reaches the adversary's
substantiality floor of 1.5 in twelve.

## 3. The adjudicator's three mechanical findings

### (a) The least-favourable cut omitted dimensions the pipeline varies

Upheld. The previous draft enumerated 164 candidate cuts and wrote the list by
hand. The list omitted at least three dimensions the pipeline actually varied:
the alternative possession numerator, the loan-book denominator and the
severity schedule.

The candidate space is now DERIVED by parsing the pipeline's own sources with
Python's `ast` module (`code/12_within_perimeter.py:135`). Module-level
constants, literal for-loop iterables, keyword arguments at call sites and
function-argument defaults are read out of the code and become dimension
levels. Eight dimensions are discovered: instrument (3), possession numerator
(2), denominator base (4), denominator convention (6), severity schedule (4),
reference distribution (2), geographic reallocation fraction (4) and
product-mix multiplier (3). The naive product excluding the year is 13,824; the
admissible non-year space is 6,720; with sixteen comparison years it is 107,520
cells. The script asserts a floor of 24 non-year cells and aborts otherwise.
The winning cut is printed beside every reported number, in the manuscript's
Table 5, in the results file and in the JSON.

The omission was not harmless, which is the point. The dimensions the
hand-written list left out are precisely the ones that produce the
least-favourable value in the pre-2019 years: the winning cells there use the
securitised instrument together with either the deepest-band or the loan-book
denominator and a fixed severity schedule.

The result of doing it properly is a claim with a sharper boundary than the
previous draft's. In the three comparison years the adversary registered, 2023
to 2025, the least-favourable cell of 6,720 gives 1.650, 2.512 and 1.647, every
interval excludes 1, and 100 per cent of cells clear 1.5. Over the whole
sixteen-year panel it does not hold: the minimum falls below 1.5 in thirteen
years and below 1.0 in ten, reaching 0.297 in 2016. We state the claim at that
boundary and we do not exclude a single cell, because every cell is a published
definition applied to published data.

### (b) Four withdrawn claims survived in the repository, including inside the figure

Upheld, and the fix is procedural rather than editorial.
`code/13_withdrawal_sweep.py` treats withdrawal as a repository-wide operation.
It does not work from a typed list of numbers, because a typed list drifts from
the thing it withdraws. It HARVESTS the distinctive numbers from the artefacts
that computed the withdrawn claims, walking the JSON outputs of the withdrawn
pipeline at the wildcard paths where those claims live, and formats each value
at two decimal places and, at ten or above, one. It adds a register of
distinctive phrases, since a phrase has no artefact to be read off. It then
scans every markdown, Python, text, CSV, JSON and Word file in the workspace,
reading the Word file by unzipping its document XML.

Surfaces are classified rather than treated alike. CLAIM-BEARING surfaces are
the results file, the manuscript, this document, the figure script and the
reference audit; they must carry no withdrawn number and no hard phrase, and
the sweep exits non-zero if they do. AUDIT-TRAIL surfaces are the attack
register, the run logs and the withdrawn pipeline's own scripts and JSON; they
are expected to carry the withdrawn numbers, because they are the record, and
are counted rather than cleaned. Phrases naming the comparator countries are
treated as soft: they are permitted, because the manuscript must be able to say
which comparison could not be identified, and every occurrence is printed with
its line number so the context is checked rather than assumed.

`figures/visual_abstract.png` was regenerated from
`code/9v_visual_abstract.py`, which was rewritten from scratch. It previously
carried four withdrawn claims: a cross-country point estimate, a quoted floor
described as a survival threshold, a funnel-stage comparison, and a panel built
on the severity-matching construction that was itself shown to be an algebraic
identity. It now reads only `results/within_perimeter.json` and shows the
two-book level panel, the compression-ratio panel, the least-favourable cut by
year and the registered specification battery.

One artefact is knowingly stale and we flag it rather than hide it.
`manuscript/UK37.docx` was not regenerated at this revision, by instruction. It
still contains the withdrawn cross-country claim. The sweep reports it under
`stale_by_instruction`. It must be regenerated from the current markdown before
submission and should not be circulated in the meantime.

### (c) Two statistics were described in Methods differently from the way the code computes them

Upheld, and both are in the United States arm.
`code/14_methods_code_check.py` now resolves each of seventeen statistics named
in the manuscript's Method section to exactly one line of source, by regular
expression rather than by a hard-coded line number, so the map cannot go stale
silently and fails loudly if the code changes shape.

1. THE WINDOW. Methods said the duration runs from the month a loan reaches 180
   days past due. The code runs it from `default_period`, which the shared
   builder defines as the first CREDIT-EVENT month, the earlier of the first
   month at a delinquency status of 180 days or worse and the first month
   carrying a zero-balance code in {02, 03, 09}
   (`_shared-credit-data/code/gse_freddie.py:495`). On the restriction used
   here the two coincide or the credit-event month is earlier, so the window
   opens at or before the point Methods claimed. Methods now states the code's
   definition.

2. THE ESTIMATOR. Methods named the 40th percentile of time to completion as an
   estimand. The code applies a data-adaptive rule that takes the highest
   candidate quantile reached in both arms from a candidate set
   (`code/09_us_km.py:52`), which on this panel happens to return 0.40. A
   selected quantile is not a pre-specified one. This draft does not report
   that quantile at all, and Methods records the selection rule rather than the
   realised value.

## 4. Earlier findings, marked

### Adopted, and now the paper

- The England and Wales leg pooled the conduct-regulated and the non-regulated
  book, and should not have. This was the previous round's first material
  finding. It is now the paper's subject.
- The convention grid omitted the perimeter axis, and the calendar year sat
  outside every grid. Both are now dimensions of the derived candidate space,
  and the panel runs on every year the return covers rather than on selected
  years.
- The headline scope was not the least-favourable defensible one. Section 3(a)
  above.
- The pre-specified attack could not fail. Protocol v2 makes this structurally
  impossible to repeat: an attack that cannot be shown to reject a constructed
  false claim is deleted from the register and the paper reports the confound
  as untestable. The attack on the surviving claim returns a rejection on its
  constructed panel, where the true ratio is 1 by construction and two
  confounds are imposed at known magnitude, giving 1.053, 1.001 and 0.938 with
  intervals covering 1.
- The reported uncertainty was not the paper's uncertainty. Conceded then and
  addressed now. The sampling interval and the definitional space are reported
  as separate objects, and the definitional space is the larger of the two: the
  bootstrap interval on the 2024 ratio spans about a tenth of the point
  estimate while the derived space takes the same year's value down to
  2.512, a factor of three below the base specification.
- The paper was too long. The body is now just over 9,500 words on a narrower subject.

### Moot, because the claim they concerned is withdrawn

The findings about the comparator country's internal segmentation, about the
two national numerators possibly not being the same event, about the severity
crosswalk's degrees of freedom, about the composition bound's construction,
about the court-list series, about the Spanish flows panel and about the
whole-Enterprise benchmark all concerned the cross-country arm. That arm is
withdrawn in full. We record only that two of those findings anticipated the
attacks that killed it: the observation that the crosswalk carried more freedom
than the comparison could absorb, and the observation that the two agencies'
numerators might not be counting the same event, are close to the mechanisms of
A2 and A3 respectively. Reviewers who raised them were right, and the design
failed for the reason they gave.

### Answered, on the surviving claim

- THE DENOMINATOR IS ENDOGENOUS TO THE ENFORCEMENT REGIME. Still a real
  concern, and no longer a cross-country one. Within the return, a book whose
  possession rate falls may accumulate arrears cases that a more aggressive
  book would have removed, which would bias the compression ratio upward. Three
  things bound it. The denominator base is a dimension of the derived space
  with four levels, one of which is the whole loan book and therefore not
  affected by arrears-case accumulation at all; it gives 8.028 in 2024 against
  the base 7.674, that is slightly higher rather than lower. The severity
  standardisation prices the composition of the arrears stock directly. And the
  regulated book's arrears stock fell by a third over the window, so it is not
  accumulating in absolute terms.
- COMPETING RISKS WERE TREATED AS INDEPENDENT CENSORING. Addressed in the
  secondary arm by reporting the two competing-risk extremes explicitly and by
  dropping the statistic whose sign flips between them. The surviving statistic
  is a timing ratio on a follow-up-equalised frame.
- THE TWO ARMS ARE DIFFERENT ESTIMANDS. Conceded and stated in the manuscript.
  The main arm is a period rate ratio and the secondary arm a cohort duration
  ratio; no number crosses between them, and the secondary arm is used only to
  establish that procedural friction moves timing rather than level.
- THE FINANCIAL-STABILITY FRAMING WAS ASSERTED RATHER THAN EARNED. Narrowed to
  a claim we can support: a monitor holding an arrears stock needs the
  perimeter split and a recent conversion rate, because one side of the
  perimeter moved by a factor of six in fifteen years while the other did not
  move at all. We do not attempt a balance-sheet translation, which would need
  collateral-value and discount-rate assumptions the open-data discipline does
  not support.
- REFERENCES. The list is now 25 items, of which five are marked UNVERIFIED in
  the accompanying audit. The March 2016 boundary instrument is stated from the
  return's structure and the conduct sourcebook rather than from an
  independently verified citation, and that is flagged in the manuscript rather
  than papered over.

### Still open

- THE STATE CLASSIFICATION IN THE SECONDARY ARM is a fixed attribute over a long
  panel, and the arm is inferred at loan level while judicial status varies at
  state level, so its intervals are narrower than the design supports. Unfixed.
  It is one of the reasons the arm is reported as weaker than the main one.
- THE RETURN IS A UNITED KINGDOM BOOK while the conduct perimeter narrative is
  usually told about England and Wales. A common scope error cancels in a ratio
  of ratios; a differential one does not. The geographic bound is a one-sided
  adversarial stand-in, not an elimination.
- THE SEVERITY STANDARDISATION IS NOT A DIRECT STANDARDISATION, because the
  return does not publish possessions by arrears band. It is a multiplicative
  composition adjustment under an assumed common schedule, and the schedule
  fitted from the data under the null is economically perverse, loading 326.30
  per 1,000 on the shallowest band and zero on the three deepest. We report
  that rather than repair it, because it is evidence against the null it was
  fitted under.
- NO BASE-YEAR SENSITIVITY IS REPORTED. The 2009 base was fixed by the
  adversary before any result was seen. Adding a base-year dimension now would
  be a post-hoc addition to a registered space, and we would rather leave the
  gap visible than fill it after the fact.

## 5. Claims withdrawn at this revision

1. The cross-country matched-severity comparison, at every perimeter pairing,
   in every year, at every convention and at every matched-severity cell.
2. Every least-favourable-cut statement attached to that comparison.
3. The composition-null bound that tested it, and its per-year verdicts.
4. The funnel-stage description of the comparator country.
5. The comparator country's court-list, orders and repossession-reconciliation
   findings, and the Spanish flows panel.
6. The whole-Enterprise foreclosure benchmark.
7. The United States LEVEL contrast: the sign of the difference in eventual
   probability of forced sale flips between competing-risk extremes in a
   quarter of entry years, its absolute value exceeds ten percentage points in
   a third to two fifths of them, and the pooled difference lies inside a
   permutation null with p = 0.083.
8. The 40th-percentile time-to-completion statistic, as a Methods-versus-code
   mismatch.
9. The description of the United States duration window as running from
   180-day entry.
10. The claim that the previous draft's least-favourable cut was computed over
    the space the pipeline varies.

Additionally, the LEVEL contrast between the two books inside the return is not
claimed. It does not survive the derived definitional space: the minimum of the
non-regulated over regulated possession-rate spread is below 1.0 in every one
of the sixteen years, and the 2024 spread of 4.242 can be driven to 0.961. The
paper claims the ratio of the two books' movements, which does survive, and
says so explicitly.

## 6. What survives

- Q(2023) = 6.454 [6.118, 6.828], Q(2024) = 7.674 [7.313, 8.059], Q(2025) =
  5.697 [5.445, 5.968].
- The sixteen-year panel: Q from 1.018 to 7.674, median 3.231, interval
  excluding 1 in fifteen of sixteen years and at or above 1.5 in twelve.
- Severity standardisation under three schedules: 4.281, 5.600 and 4.148 under
  the fitted schedule in the three comparison years, and higher under both
  fixed schedules.
- Product mix at three times the buy-to-let possession rate: 3.957, 4.673 and
  3.450.
- Geographic reallocation at 15 per cent: 5.521, 6.419 and 4.929.
- Both securitisation instruments, all six denominator conventions, both
  possession numerators and all four denominator bases.
- The 2016 boundary move is the wrong sign for the rival explanation: the
  estimated break is -0.978 in the regulated book against -0.487 in the
  non-regulated one, where the registered condition required the reverse. The
  pre-boundary basis already gives 1.564 and 1.687 with intervals excluding 1.
- The least-favourable cell of 6,720 in the registered comparison window is
  1.647.

## 7. Standing, and what would change our mind

The claim is descriptive. Conduct regulation is not randomly assigned to
mortgage books, and we do not identify a causal effect. What the design does is
exhaust the usual alternatives by construction: a macroeconomic story would
have to act on one book and not the other in the same year, a court-capacity
story on one book and not the other in the same courts, and a composition story
would have to survive three schedules, a product-mix bound and a deepest-band
restriction that moves the ratio the wrong way for it.

Three observations would change the reading, and all three are available from
later vintages of the same public return without any new data collection. If
the ratio keeps rising fastest in the years when the buy-to-let share of the
non-regulated book moves fastest, the composition explanation is back in play;
most of the available movement in that share has already happened, and the
ratio's steepest years are not the years of fastest share movement. If the
regulated book's possession rate returns to within a factor of two of its 2009
level as forbearance cohorts exhaust, the compression was a deferral rather
than a reduction, and the 2022 and 2025 rises are the first thing to watch. And
if a future vintage of the return reclassifies accounts between the two
sub-tables at scale, the panel will need a second break test.

We would rather be told which of those is wrong than be told the result is
interesting.
