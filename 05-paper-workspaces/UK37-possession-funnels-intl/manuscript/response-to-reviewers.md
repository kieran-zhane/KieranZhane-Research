# UK-37 response to reviewers (round 1)

The manuscript titled "Default Without Dispossession: Arrears-to-Possession Funnels in Four Legal
Systems" was reviewed for the Journal of Financial Stability by three referees and, in parallel, by
an adversarial number-verifier whose only task was to reconcile every figure in the abstract, the
tables and the results narrative against the pipeline's stored JSON outputs. Referee 1 is a
financial-stability and housing-finance economist and wrote to identification and interpretation.
Referee 2 is an applied econometrician and wrote to inference, censoring and robustness. Referee 3
is an editor-adjacent generalist and wrote to contribution, framing, journal fit and desk-reject
risk. This document responds to all four.

Nothing was conceded on the strength of the reports alone. Every material finding a referee
questioned was recomputed against the stored pipeline outputs before any sentence of the manuscript
was altered. The one recomputation that changed a headline was the United States delay statistic,
which was rebuilt from scratch as a censoring-aware Kaplan-Meier estimator (`code/09_us_km.py`,
output `results/us_km.json`, written up in Finding 3 of `RESULTS.md`); the reference list was
re-audited citation by citation against the sentence each reference supports
(`references/VERIFICATION.md`); and the two attacks, the headline gap and the funnel matrices were
re-read against `results/attack.json`, `results/headline.json` and `results/support.json` before we
accepted or rejected any point. The number-verifier's own conclusion was that the figures reconcile:
it found no blocker and no major discrepancy, only two minor fixes, which are recorded below.

The net effect of the revision, stated honestly:

- The headline is unchanged in direction and magnitude. The United Kingdom over Ireland
  matched-severity dispossession gap survives both pre-specified attacks, and its least-favourable
  defensible value, at least 11.6 times, is unchanged.
- One headline magnitude was weakened. The United States judicial delay was previously quoted from a
  completer-only median (21 against 11 months, a ratio of 1.91). That statistic conditions on
  completion and overstates the delay. The censoring-aware recomputation gives a much smaller
  time-ratio and a modest but sign-robust delay; the abstract now quotes the completion-flow form,
  about 1.45 times faster non-judicial completion at baseline and at least 1.36 times across every
  state classification. This is a genuine reduction and we report it as one.
- One robustness reading was withdrawn outright. The Attack 1 claim that deeper United Kingdom
  arrears face a higher measured possession intensity, so that matching is conservative by
  construction, was a denominator-only artefact and is withdrawn.
- The financial-stability commensurability thesis was promoted from an aside to a named
  contribution.
- The United Kingdom versus England and Wales mislabelling was corrected throughout.
- Missing literature was added and one orphan reference removed.

The finding is materially better evidenced and somewhat less bold than the version the referees read.

## Referee 1 (financial-stability and housing-finance economist)

### R1.1 and R1.3 Causal language

Concern. The abstract and several body passages used "determine" and similar causal verbs for a
comparison the paper itself describes as descriptive, creating an internal tension with the Section
7.3 disclaimer.

Addressed by reframing. The causal verbs are replaced with associational language throughout: the
cross-system differences are now stated as institutions with which the observed intensities are
associated, accounting for the great majority of cross-system variation conditional on matched
severity, rather than as effects any institution determines. Section 7.1 now reads "Conduct
regulation is associated with a compressed level" and "Judicial process, by contrast, is associated
with delay", and Section 7.3 states plainly that the comparison is descriptive and claims no causal
identification. The abstract, Section 1 and Section 8 were brought into line with that disclaimer.

### R1.5 The United States delay statistic ignored censoring

Concern. The headline delay of 21 against 11 months was a median among completed loans only. Because
under half of loans that ever reach 180-day delinquency go on to a completed forced sale, a
completer-only median conditions on the event and cannot support a claim about the delay faced by
the population of defaulted loans.

Recomputed, and the claim is weakened. The delay statistic was rebuilt as a censoring-aware
Kaplan-Meier estimator over all loans that ever reach 180-day delinquency, right-censoring the
majority that never complete (`code/09_us_km.py`, `results/us_km.json`), with the delay ratio
bootstrapped directly (2,000 draws, seed 0). The censoring-aware results, all from `us_km.json`:

- The Kaplan-Meier median time to completion is 125 months in judicial states against 102 in
  non-judicial at baseline, a delay ratio of 1.23 (direct-bootstrap 95 per cent interval 1.13 to
  1.32). Because barely more than half of loans ever complete, this median sits deep in the sparse
  right tail and is fragile: across the four classification cuts it spans 1.07 to 1.35, and at the
  least-favourable cut its interval touches 1 (0.98 to 1.15). We report that fragility rather than
  suppress it.
- The completion hazard, the same flow-over-stock unit as the Irish and United Kingdom legs, is 90
  completions per 1,000 post-180-day loan-years in judicial states against 131 in non-judicial at
  baseline, a judicial-over-non-judicial ratio of 0.69, so non-judicial states complete 1.45 times
  as fast at baseline and at least 1.36 times across every cut.
- The restricted-mean survival time to a common horizon is 1.065 at baseline, ratio 1.04 to 1.09
  across cuts, its bootstrap interval excluding 1 at every cut.

The judicial-slower sign is robust; the magnitude is modest. The abstract, Section 5.3 and Section
7.1 now quote the completion-flow form, at least 1.36 times faster non-judicial completion, as the
least-favourable defensible delay magnitude, in place of the old "at least 1.75x" which was the
completer-conditional ratio. The completer-only median of 21 against 11 months (ratio 1.91) is
retained explicitly as a completer-conditional sensitivity in Section 5.3, with the statement that
it overstates the ratio because it ignores censoring.

### R1.2 The two "level" estimands were not harmonised

Concern. The paper mixed a per-exposure flow intensity and a lifetime completion probability without
stating that they are different estimands.

Addressed by reframing. Section 5.3 now uses the annual completion hazard, 90 against 131 per 1,000
post-180-day loan-years, as the cross-system level unit that is commensurable with the Irish and
United Kingdom flow-over-stock intensities, and keeps the lifetime probability of forced sale given
ever-180-day (0.309 judicial against 0.363 non-judicial, a difference of 5.5 points) as a
United-States-internal level decomposition, with a sentence stating that the two estimands differ.

### R1.4 The headline uncertainty object

Concern. The Poisson and conditional-binomial intervals were presented as the headline uncertainty,
though the dominant uncertainty is the choice of stock-flow convention, not sampling.

Addressed by reframing. The convention-grid range is now the primary uncertainty object: Section
5.1 and Section 6.2 present the like-for-like range (13.4 to 14.9 times in 2024, 11.6 to 13.7 in
2025) as the range that matters, and the Poisson and conditional-binomial intervals are labelled
sampling-only, conditional on the stocks. We also note that the Irish numerator carries non-sampling
noise, since the Central Bank of Ireland possession-stock identity balances in only 42.5 per cent of
its fully-populated cells (`results/cbi_reconciliation.json`), so the sampling interval understates
the true uncertainty on the Irish rate.

### R1.6 "Procedural friction without level compression"

Concern. The 5.5-point level difference was described as no level compression, which overstates the
point.

Addressed by reframing. Section 7.1 now states that the 5.5-point difference is about a 15 per cent
relative reduction in the eventual probability of forced sale, small relative to the timing gap and
far smaller than the order-of-magnitude Ireland to United Kingdom level gap, rather than describing
it as no compression at all.

### R1.7 "At least 11.6x" is a specific cell, not a within-year floor

Concern. The reader could take 11.6 times as a floor within 2024.

Confirmed and corrected. It is the 2025 fourth-quarter cell. Section 6.2 now states the floor per
year explicitly: 13.4 times in 2024 and 11.6 times in 2025 (`results/headline.json`), and that at
least 11.6 times is a per-year floor and not a within-2024 floor.

### R1.8 and R1.10 Framing of the United States arm and missing literature

Concern. The United States arm should be framed as confirmatory with respect to the existing
foreclosure-delay literature rather than as a decisive contrast, and the matched-severity claim is a
two-system claim (Ireland and the United Kingdom) plus a United-States within-country contrast, with
Spain flows-only.

Addressed by reframing and by added literature. Section 2.1 now states the United States arm is
confirmatory with respect to Mian, Sufi and Trebbi [13] and Gerardi, Lambie-Hanson and Willen [14],
reproducing the delay-without-prevention signature rather than establishing it. Section 7.3 states
that the matched-severity claim is a three-system claim (Ireland, the United Kingdom and the United
States), that within the United States it is a within-country contrast, and that Spain is
flows-only. The "four legal systems" title is retained, and the abstract foregrounds the asymmetry
between the matched systems and Spain.

### R1.11 The United Kingdom MLAR construction was not self-contained

Concern. The paper leaned on the unpublished companion study [1] for the construction of the United
Kingdom arrears and possession series.

Confirmed and corrected. Appendix C now inlines the construction: which MLAR fields are used, the
table 1.7 provenance, the splices and the scope, so the paper is self-contained and the companion
[1] is a reference rather than a dependency.

### R1.13 The financial-stability contribution was not named

Concern. The commensurability argument, which is the journal-fit anchor, was buried.

Addressed by reframing. The commensurability wedge is now the fourth named contribution in Section
1: a given deep-arrears stock carries different latent loss and different loss timing across
enforcement regimes, so cross-system arrears and non-performing-loan monitoring on the stock alone
compares non-commensurable quantities, and the wedge is quantified for four systems. Section 7.2 is
devoted to what this means for stability monitoring, and the abstract's second sentence now states
it.

## Referee 2 (applied econometrician)

### R2.1 The Attack 1 reading is a denominator-only artefact

Concern. The claim that deeper United Kingdom arrears face a higher measured possession intensity,
so that severity matching widens the gap and is conservative by construction, does not follow from
the table, because the numerator is held fixed as the denominator shrinks.

Confirmed and withdrawn. The attack holds each numerator fixed (Ireland at 109, the United Kingdom
at 8,209) while deepening the cut shrinks each denominator, so the per-1,000 intensities on both
sides rise mechanically with depth. That rise is a property of the convention, not a measured
increase in the intensity faced by deeper loans. Section 6.1 now reframes Attack 1 as an upper-bound
convention applied symmetrically: all completed dispossessions divided by the deep-arrears stock at
the matched cut, in both systems. What the construction does show, and this is the point that
survives, is that because Ireland's stock is far deeper than the United Kingdom's (57.9 per cent of
the Irish over-90-day stock is more than 720 days past due), the Irish denominator shrinks
proportionally less, so the matched ratio never falls below the unmatched 13.4 times: matching
Ireland's depth cannot close the gap. What the construction does not do is sign the residual bias in
the ratio, because neither numerator is split by band; that bias is now stated as unsigned. The one
validly conservative component is the denominator crosswalk alone: a balance band maps to a minimum
days-past-due, so the matched United Kingdom denominators if anything include shallower loans,
understating the United Kingdom intensity in each matched cell. The withdrawn reading is removed from
the abstract, Section 4.3, Section 5.1, Section 6.1 and Section 8.

### R2.2 and R2.3 Censoring in the United States delay

Concern. The delay statistic must handle right-censoring, and the delay ratio needs a real interval
rather than the degenerate integer-month intervals of the completer-only median.

Recomputed. As set out under R1.5, the delay is now a censoring-aware Kaplan-Meier median with the
ratio bootstrapped directly (`results/us_km.json`), giving a genuine interval (1.13 to 1.32 at
baseline), and it is corroborated by the completion hazard and the restricted-mean survival time,
both of which handle censoring by construction and both of which exclude the null at every
classification cut. The integer-month granularity of the median grid is stated in Section 5.3.

### R2.4 The headline interval label

Concern. The Poisson and conditional-binomial intervals should be labelled as sampling-only.

Confirmed and corrected, as under R1.4: the sampling intervals are labelled conditional on the
stocks, the convention grid is the primary uncertainty object, and the Irish numerator's
non-sampling noise is noted.

### R2.7 The crosswalk grid versus band-edge selection

Concern. It was unclear whether the reported robustness ranges over the annuity grid or over the
band-edge selection.

Confirmed and corrected. Table 5 and its note now state that the loose, tight and grid-maximum labels
are band-edge selections taken at the central annuity case, and that the reported matched-cell range
is over the band-edge selection, with the annuity grid (r 2 to 6 per cent, 10 to 25 remaining years)
carried separately as the crosswalk sensitivity (`results/crosswalk.json`). The over-720-day cut is
noted to map to a minimum of about 500 days at the central case and 274 to 718 days across the grid.

### R2.8 Multiple-comparisons exposure from reporting the least-favourable cut

Concern. Reporting a least-favourable cut across many computed cuts invites a multiple-comparisons
objection.

Addressed by reframing. Section 6.2 now states that the least-favourable cut is the minimum over all
computed cuts, a deliberate anti-cherry-picking convention: quoting the single worst cell for the
paper's claim converts the apparent multiple-comparisons exposure into a conservative statement,
because the gap survives even at the cut chosen to minimise it.

### R2.9 Spain "converts at a collapsing rate"

Concern. "Converts" implies cohort conversion, which the same-year flows cannot support.

Confirmed and corrected. Section 5.5 now describes Spain as a same-year evictions-per-filing ratio
that falls across the decade, a descriptive co-movement of two flows, not a cohort conversion
probability.

### R2.10 Reproducibility

Concern. The environment and archive location were not pinned.

Addressed. Appendix B now pins the environment (package versions and input hashes), states the
code and processed-output archive location, and states that the Freddie Mac arm requires the
reader's own licensed pull of the Single-Family Loan-Level Dataset because that data cannot be
redistributed; every other input is open with recorded provenance in the data manifest.

## Referee 3 (editor-adjacent generalist)

### R3.1 The contribution and journal fit

Concern. The financial-stability contribution, which is what makes the paper a fit for this journal
rather than a housing-economics paper, was not foregrounded, raising desk-reject risk.

Addressed by reframing, as under R1.13. The commensurability wedge is now a named contribution and
the subject of Section 7.2, and the abstract leads with it.

### R3.3 Causal framing

Confirmed and corrected, as under R1.1.

### R3.4 Missing literature

Concern. The paper omitted the Irish arrears corpus, the non-performing-loan and forbearance
literature, and the cross-country creditor-rights tradition.

Addressed. The reference list now carries the Irish Central Bank corpus (Kelly and O'Malley [9],
McCann [10], Lydon and McCann [11], Danne and McGuinness [12]), the non-performing-loan and
forbearance literature (ESRB [4], IMF [5], ECB [6], and the zombie-lending channel via Caballero,
Hoshi and Kashyap [7]), and the cross-country enforcement tradition (Djankov, McLiesh and Shleifer
[16]; Djankov, Hart, McLiesh and Shleifer [17]; World Bank [18]), plus Gutierrez and Delclos [30] on
the Spanish eviction geography. Sections 2.1 and 2.3 position the paper against each. All additions
were checked for claim support in `references/VERIFICATION.md`.

### R3.6 Table placement

Concern. The body carried too many tables for a general reader.

Addressed. Three tables were moved to the appendix (the Irish orders series, the FHFA extract and
the Spanish flows), and the funnel is now presented as a figure in the body.

### R3.8 The United Kingdom versus England and Wales mislabelling

Concern. The headline called the MLAR arrears and possession cell "England and Wales", but MLAR
covers the whole United Kingdom, regulated and non-regulated; only the Ministry of Justice court-stage
rows are England and Wales.

Confirmed and corrected. The headline system is now labelled United Kingdom (MLAR) throughout the
abstract, Section 5.1 and the tables, with a first-use note distinguishing the UK-wide MLAR arrears
and possession statistics from the England-and-Wales court-stage funnel rows, and Section 5.2 flags
every stage ratio that mixes the two scopes.

### R3.9 and R3.10 Reproducibility and self-containment

Confirmed and corrected, as under R2.10 and R1.11: the archive and environment are pinned in
Appendix B, and the MLAR construction is inlined in Appendix C.

### R3.12 Cross-section versus cohort

Concern. The Irish and England-and-Wales funnel stages are same-year cross-sections, not entry-cohort
probabilities, because of pipeline lag.

Confirmed and corrected. Section 5.2 and the provenance notes now state that orders granted in a
given year do not resolve to repossessions in that year, so the stage ratios are same-year
cross-sections and not cohort conversion probabilities; the public aggregates cannot support
entry-cohort funnels for either system, which is stated as a standing limit rather than approximated.

## Number-verifier

The verifier reconciled every abstract, table and narrative figure against the JSON outputs and
returned no blocker and no major discrepancy. Two minor fixes:

1. The Irish jurisdiction-split range was stated as "83 to 94 per cent" of incoming possession cases
   carried by the Circuit Court; the minimum across the published years is 77.5 per cent (3,055 of
   3,941 in 2017, from `ie_orders.json` checks.c3_open_csv). Corrected to "78 to 94 per cent" and the
   `ie_orders.json` granularity string aligned.
2. A `mean_abs_residual_full_cells` key (value 9.3) was added to `results/cbi_reconciliation.json` so
   the reconciliation figure quoted in Section 5.7 and the provenance notes is machine-readable
   rather than narrative-only.

## Claims withdrawn or weakened

We list these here rather than leave them to be inferred from the diff.

1. Withdrawn. The Attack 1 reading that deeper United Kingdom arrears face a higher measured
   possession intensity, and that severity matching is conservative by construction for the ratio.
   It was a denominator-only artefact. The surviving statement is that matching Ireland's depth
   cannot bring the ratio below the unmatched 13.4 times, and that the residual bias in the ratio is
   unsigned.
2. Weakened. The United States judicial delay magnitude. The completer-only 21-against-11-month
   median (ratio 1.91) overstated the delay by conditioning on completion. The censoring-aware
   headline is the completion-flow form, at least 1.36 times faster non-judicial completion (1.45
   times at baseline), with a tail-fragile Kaplan-Meier median ratio of 1.23 (1.13 to 1.32). The
   completer-only median is retained as a labelled sensitivity.
3. Weakened. "Procedural friction without level compression" is now a 15 per cent relative reduction
   (5.5 points), stated as small relative to the timing gap rather than as no compression.
4. Corrected. The "at least 11.6x" floor is the 2025 cell; the per-year floors are 13.4 in 2024 and
   11.6 in 2025.
5. Corrected. The headline system is the United Kingdom (MLAR), not England and Wales.
6. Corrected. The reference list is now 30 references: the orphan Financial Conduct Authority entry
   that was attached to no sentence was deleted, the transposed DOI on Gerardi, Lambie-Hanson and
   Willen was corrected to 10.1016/j.jue.2012.06.003, and the companion-study title and several
   source URLs were corrected per `references/VERIFICATION.md`.

Nothing in the paper's direction is withdrawn. The matched-severity United Kingdom to Ireland gap
survives both attacks with a least-favourable value of at least 11.6 times, and the United States
judicial-slower sign is robust across every classification cut, era and the COVID window on three
censoring-robust magnitudes.

## Standing

The revision leaves the central finding unchanged in direction and strengthens the evidence for it:
the level compression is measured against a properly labelled uncertainty object, the delay is
measured with censoring handled correctly and quoted at its robust rather than its most favourable
magnitude, one over-reached robustness reading is withdrawn, and the financial-stability
commensurability wedge that fits the paper to this journal is promoted to a named contribution and
given its own section. One reading was withdrawn and one headline magnitude genuinely reduced, and
both are reported with the same prominence as the results that held. The full recomputation is
deterministic at seed 0 and released with the paper, so every correction in this document can be
checked against the JSON outputs independently of our description of it.
