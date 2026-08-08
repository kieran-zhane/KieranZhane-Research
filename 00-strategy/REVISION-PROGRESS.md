# Revision programme progress

Running record for the structured revision programme over the 23 papers that were sitting in
`2 To revise` when this programme began (UK-1a, UK-2 and UK-11 had already been repaired and moved
out in an earlier, separate effort). Processed in batches of roughly four. Written by the record
keeper: no finding is changed and nothing is repaired in this document or by the filing actions it
records.

**For the next session: read the load-bearing section immediately below, then the methods-quartet
update that follows it, then the running tally, then "Next session resume point" at the foot of
this file.**

Companion documents: `06-papers-by-status/STATUS.md` carries the folder counts this record keeps in
sync, and each paper's workspace under `05-paper-workspaces/` is the source of truth behind every
number quoted here, not the copies in `06-papers-by-status/2 To revise/`, see the housekeeping note
below.

## Load bearing: UK-M1's placebo result and what it means for UK-M2, UK-M3 and UK-M4

Read this before anything else in batch 1. UK-M1's within-regime placebo test comes back against
the paper's own regime framing, and the record states it is the third of three sibling papers in the
conformal-credit family to do so.

A vintage displacement of two to three years, placed wholly inside the calm pre-GFC period with zero
label events falling in the crisis calendar, reproduces almost the whole of the paper's headline
signature: default-class coverage falls 10.6 percentage points at alpha 0.1 (20.2 points at alpha
0.2) while AUC stays flat (0.857 against 0.860), which is 71 per cent of the paper's own smallest
printed boundary collapse. The per-vintage curve decays smoothly through the 2004/2005 boundary
rather than breaking at it: calm 2003 to 2004 vintages at 0.69 to 0.73 are statistically
indistinguishable from crisis 2005 to 2007 vintages at 0.65 to 0.66.

UK-M1 does not collapse all the way to the placebo, and that is the finding that saves it. Crisis
cohorts sit significantly deeper (0.58 to 0.66), so a genuine crisis-specific component survives on
top of the ordinary out-of-time drift. The recorded action for UK-M1 is therefore reframing, not
withdrawal: from "collapse across macroeconomic regime boundaries" to "out-of-time vintage
displacement that regime shifts deepen". That reframe is already present in the current manuscript
and cover letter, checked directly in the workspace during this pass, and the mechanical gate passed
8 of 8 against them.

What this means for the rest of the family:

- **UK-M2.** Named directly in the UK-M1 record as the comparison case. UK-M2's own placebo already
  reaches full magnitude, meaning its apparent regime-specific collapse is fully explained by
  ordinary vintage displacement with nothing left over. Its eventual repair pass should expect a
  harder correction than UK-M1's: the same reframe, but without UK-M1's residual crisis-specific
  effect to keep. Whether any regime-specific claim survives UK-M2 at all is the open question its
  repair pass needs to settle.
- **UK-M3 and UK-M4.** Not reported as tested against this specific placebo yet. The UK-M1 record
  itself instructs, at programme level, that "UK-M2/M3/M4 repairs should reuse this displacement
  reframe": whoever repairs UK-M3 and UK-M4 should run the equivalent within-regime placebo before
  trusting either paper's regime-boundary framing, and should be ready to reframe toward vintage
  displacement rather than assume the UK-M1 pattern does not apply to them.
- The identity of the third prior sibling, beyond UK-M1 and UK-M2, is not stated in the record
  handed to this pass. Flagged here rather than guessed at.

This is a methodological finding that outranks any single M-series repair. The four papers share one
estimation design, so a defect in how one member's regime comparison is built is a reasonable prior
on all four, not a one-paper problem.

## Load bearing update: the methods quartet is complete (batch 2)

Batch 2 processed UK-M2, UK-M3 and UK-M4, so all four papers built on the shared Freddie Mac
Single-Family Loan-Level Dataset regime design, UK-M1, UK-M2, UK-M3 and UK-M4, have now been checked
against a within-regime displacement placebo, or, for UK-M4, against an equivalent structural
caveat. Read from the manuscripts themselves rather than restated from memory:

- **UK-M1.** Partial. Recapping the load-bearing finding above: a two-to-three-year vintage
  displacement wholly inside the calm pre-crisis era reproduces the full qualitative collapse
  signature and 71 per cent of the paper's own smallest printed boundary collapse, but crisis
  cohorts sit significantly deeper than any calm-displaced vintage reaches, so a genuine
  crisis-specific residual survives on top. Reframed, not withdrawn, to "out-of-time vintage
  displacement that regime shifts deepen".
- **UK-M2.** Full. The within-calm placebo exceeds the smallest genuine cross-regime decay, the GFC
  cell, outright in seven of ten model-alpha cells, and matches it in the rest. No regime-specific
  residual is claimed; the manuscript states the suite measures out-of-time reliability decay at the
  regime boundaries "without attributing it to them."
- **UK-M3.** Full, and starker. Ten calm-to-calm vintage boundaries lying wholly inside the 1999 to
  2004 block remove more raw recourse than the real crisis boundary in 29 of 30 model-boundary pairs.
  At matched reject rates the crisis drop sits inside the calm placebo range for two of three models
  and above it only for the neural network, 0.151 against a calm ceiling of 0.134, an explicitly
  unquantified residual. The manuscript states it "claims a displacement effect that the crisis
  boundary instantiates," not a crisis effect.
- **UK-M4.** Never separated in the first place. Training is frozen at 2006 and each later window is
  scored on the loans then at risk, which moves calendar era, origination-vintage mix and seasoning
  together by construction; the manuscript treats every result, positive and negative, as stability
  under that joint displacement rather than a clean calendar-regime effect, and runs no dedicated
  placebo arm, because its own design caveat already answers the question the other three needed a
  placebo to settle.

Across the three papers that ran a matched placebo design, UK-M1, UK-M2 and UK-M3, the surviving
regime-specific residual shrinks in one direction: a genuine surviving effect in UK-M1, to
essentially nothing in UK-M2, to at most an unquantified sliver in one of three models in UK-M3.
This is exactly the direction batch 1's load-bearing note predicted for UK-M2 ("a harder correction
than UK-M1's... without UK-M1's residual crisis-specific effect to keep") and it turned out to
extend to UK-M3 as well. UK-M4 sidesteps the question by never claiming a clean regime effect at
all.

**What this establishes about the shared backbone.** On this panel, an apparent regime-boundary
effect on out-of-time reliability, robustness or recourse validity is, to a first approximation,
ordinary out-of-time vintage displacement that a regime shift amplifies, not a distinct phenomenon
caused by crossing a named macroeconomic boundary. That is a property of the shared estimation
design across all four papers, not of any single paper's data handling, now confirmed by direct
measurement in three of the four and by construction in the fourth. Any future paper built on this
same Freddie panel design that reports a regime effect without a within-regime placebo control
should be treated as suspect until tested the same way.

**What is still open.** Batch 1's load-bearing note flagged a third, unidentified prior sibling
paper, beyond UK-M1 and UK-M2, that showed this pattern before this programme began. That identity
is still not established, and it is not one of the four papers named here: UK-M3 and UK-M4 were
both explicitly untested against this placebo as of batch 1, so neither can be the prior sibling.
The methods quartet is complete; the third-sibling question is a separate, still-open thread.

## How to read a batch entry

Each paper carries the verdict this pass reached, the mechanical gate result, the key finding in
close to the words the pass recorded, what changed in the manuscript's substance, what is still
open, and the honest journal target as the cover letter in the workspace currently states it, which
is not always the journal named in this folder's own tracking-copy README, see the housekeeping note
below.

## Batch 1 of 6, 7 August 2026

Papers: UK-M1, UK-7, UK-17, UK-8. All four came back with a green mechanical gate (exit 0, 8 of 8
checks, 0 findings). Three moved to `1 To submit`. One did not, on its own record's own terms.

### UK-M1, UKM1-conformal-credit

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** PASS, exit 0, 8 of 8 checks against `manuscript/UKM1.docx`: abstract 377 words, markdown
  matches docx; 157 letter numbers, 0 untraced; cross-references resolved; withdrawal swept on 31
  patterns, 0 live hits; envelope and subspace clean; docx citations [1] to [21] in order with 0 em
  or en dashes; style clean.
- **Key finding.** See the load-bearing section above in full. In short: a within-regime placebo
  (vintage displacement, no crisis-calendar exposure) reproduces 71 per cent of the paper's smallest
  printed boundary collapse, but a genuine crisis-specific residual survives on top of it, so the
  paper is reframed rather than withdrawn.
- **What changed.** The regime-collapse framing is retired in favour of "out-of-time vintage
  displacement that regime shifts deepen". Checked directly against the workspace during this pass:
  the cover letter already carries the new language in full, and the manuscript the gate ran against
  reflects it.
- **What remains open.**
  - The gate's twelve non-checks stand (listed in `1 To submit/README.md`); references are unchanged
    since the G5 verification pass, 21 entries, none added or removed.
  - `attacks/V2-ADJUDICATION.md` does not exist for this paper; the repair applied `V2-RUN.md`
    verdicts and the `ENVELOPE-CHECK.md` mandate directly, and they agree with the orchestrator
    summary. An adjudicator record could still be minuted.
  - `ENVELOPE-CHECK.md` holds its extremes as prose bullets, so the gate's envelope harvest is
    vacuous here. Manuscript Table 4 carries the cells regardless. Left untouched as audit trail.
  - The cover letter carries the standard `[EDITOR NAME PLACEHOLDER]`, confirmed in the workspace.
    This is the same convention every other paper already in `1 To submit` uses, not a defect
    specific to UK-M1. The Journal of the Operational Research Society has no entry yet in
    `03-journals/SUBMISSION-FACTS.md`, so no journal facts are asserted.
  - A1, A3, A6, A7 remain UNTESTED and are carried as limitations (section 7.4, items five, seven and
    nine). Programme level: UK-M2, UK-M3 and UK-M4 repairs should reuse this displacement reframe,
    per the load-bearing section above.
- **Journal target.** Journal of the Operational Research Society, retargeted from the European
  Journal of Operational Research. Confirmed directly against the workspace cover letter.

### UK-7, UK07-renewables-spv-credit

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** PASS, 8 of 8 checks, 0 findings, 0 skipped, exit 0 (2026-08-07). Withdrawal swept 19
  explicit patterns, 0 live hits. Envelope extremes 2 of 2 carried with winning cells. 263 letter
  numbers, all traced. Docx invariants clean.
- **Key finding.** The abstract headline was out by a factor of two. `code/02_clean.py` line 167
  halves the raw B1610 quantity on the premise that it is measured in MW; the raw file's own ceiling
  proves it is MWh per settlement period (Seagreen's plant-level maximum is 536.27, which is 0.9977
  of the half-hour energy cap implied by its 1,075 MW nameplate capacity, and zero settlement periods
  exceed that cap across four years of data). Independent recomputation from the raw file reproduces
  the published 40.48165866 to eight decimal places under the halving, and 80.96331733 without it.
- **What changed.** The premium is corrected from 40.5 million pounds to 80.9633 million pounds. The
  full envelope (`candidate_space.py`, 2,160 cells, 1,080 admissible once the unit is pinned, all
  evaluated) runs from 0 million pounds, an empty `register_expected_start` window, to 242.28 million
  pounds. The published bound of 40.5 to 66.4 million pounds fails in both directions under both unit
  readings and covers only 14.9 per cent of admissible cells; excluding the empty-window zeros, the
  floor is 51.39 million pounds and 68.4 per cent of cells exceed the published ceiling.
- **What remains open.**
  - An adversary append-only register amendment re-admitting A2 with the quantity unit pinned;
    `ENVELOPE-CHECK.md` is the working document. Not a task for the repairer.
  - Journal ladder decision for the programme: the finding strengthens at 80.96 million pounds, and
    the cover letter still addresses Energy Economics.
  - The gate's twelve unperformed checks remain (references verification currency, paraphrase,
    figure-pixel text and the rest); a green gate is not full clearance.
  - Numbered-to-author-year reference conversion is still needed at submission (note A9(f)).
  - Seagreen's implied load factor of 0.14 to 0.17 against a settled minimum of 0.195 is caveated in
    section 6.1, but the curtailment and CfD-metering-scope question stays open research.
  - `attacks/V2-RUN.md` still points at `results/v2_results.json`; the append-only record was not
    edited, and `results/README.md` documents the move.
- **Journal target.** Energy Economics, the current cover letter target. The strengthened finding is
  grounds to revisit whether a higher rung of the ladder is now warranted; that decision was left to
  the programme, not made here.

### UK-17, UK17-dro-fresh-start (not moved)

- **Verdict.** Ready on the gate's own terms, but not moved. The pass's own record states plainly
  that gate green is not full clearance here, and names the independent repair-verification pass as
  a precondition for the exact action of moving this paper to `1 To submit`. That precondition has
  not been met: no `V2-REPAIR-VERIFICATION.md` exists for this paper, in either the workspace or the
  tracking folder. This record keeper left UK-17 in `2 To revise` rather than resolve that tension by
  fiat. Flagged here for the next session, or for Kieran, to settle. UK-M1, UK-7 and UK-8 carry no
  equivalent statement in their own records, which is why they moved and UK-17 did not; this is the
  one place in the batch where "gate green" and "ready to move" come apart on the record's own words.
- **Gate.** PASS, exit 0, all eight checks green, zero findings. Withdrawal swept 12 explicit
  patterns, 0 live, 42 marker-exempt, 16 audit-trail. Docx rebuilt and green.
- **Key finding.** The published envelope of [2,605, 11,896] excess debt relief orders is not a bound
  on the design in either direction. Over 6,516 admissible cells of the product space derived from
  the paper's own code (`candidate_space.py`, the registered A1 retention rule, zero skips), the
  twelve-month excess ranges from negative 1,605,906 (2023-01, cubic trend, no seasonality, a fit the
  registered rule retains) to positive 38,908 (2022-07, cubic trend, seasonally adjusted series). 58.5
  per cent of cells fall outside the published range and 1,414 reverse the sign. The published
  minimum of 2,605 itself comes from a cell the paper's own degrees-of-freedom rule rejects (n_F of
  15 against 2p of 20).
- **What changed.** Nothing needed repair at the centre. The primary cell reproduces exactly (9,090.9
  orders, 24.68 per cent, rebuilt independently in numpy IRLS, difference 4.5e-8 from the manuscript
  figure), and the space median, 9,259, sits close to it, so the headline holds even though the
  printed envelope around it does not.
- **What remains open.**
  - Independent repair-verification pass, the house `V2-REPAIR-VERIFICATION` pattern, is needed
    before moving to `1 To submit`. This is the paper's own stated position, not an inference added
    here.
  - C1 placebo support, C3, C4 and C6 remain UNTESTED under v2, controls inadmissible; disclosed in
    section 6.5, not resolved.
  - No Fiscal Studies section exists yet in `03-journals/SUBMISSION-FACTS.md`; add it before portal
    entry.
  - `V2-RUN.md` quotes the A4 B-range top as 0.864; `results/v2/a4.json` gives 0.8679, and the
    manuscript carries 0.810 to 0.868 from that JSON. The append-only register was left unedited.
  - The derived space is a lower bound on the true width: trend orders 4 and 5 sit outside the code's
    named levels, disclosed in section 5.4.
- **Journal target.** Fiscal Studies.

### UK-8, UK08-scenario-backtest

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0, all eight checks PASS against the rebuilt `UK08.docx` (abstract, numbers,
  cross-references, withdrawal, envelope, subspace, docx, style).
- **Key finding.** The adjudication's promoted headline number does not survive at the paper's own
  stated precision. The calendar-matched No Additional Action arm's plus 0.214 rests on two
  bar-height gaps of 0.23 and 0.31 percentage points on Chart 4.4, which are 1 and 2 native pixels of
  the raster (4.99 pixels per percentage point), below both the stated 0.5 percentage point precision
  and the 0.2 percentage point cross-digitisation agreement. At that true precision the arm admits
  four orderings and only the sign survives (counts range plus 0.07 to plus 0.32, rates plus 0.43 to
  plus 0.61). Only the Late Action ordering is precision invariant, minimum gap 2.01 percentage
  points, so its numbers in the adjudicated replacement sentence all stand: minus 0.321 pooled, plus
  1.000 within class, minus 0.368 placebo.
- **What changed.** The abstract's envelope claim is also corrected. The true envelope of the
  abstract's statistic over the derived 24,840-cell space is [-1.00, +0.94], or [-0.95, +0.76]
  restricted to the n=7 cells, both ends nominally significant, one third of the space positive,
  against a published bound of [-0.71, -0.04]. The published bound sits outside the true envelope, in
  the unfavourable direction, and matches a 23-cell star readout rather than the full space, which is
  consistent with the one-dimensional-star defect found across the programme.
- **What remains open.**
  - The Journal of Banking Regulation has no entry in `03-journals/SUBMISSION-FACTS.md`; Kieran needs
    to gather editor and format facts before submitting, and the letters assert no word caps for
    exactly this reason.
  - User-side blockers stand: a data request to the Bank of England for the Chart 4.4 values,
    watchlist-use citations, and a Zenodo DOI at submission.
  - `references/verified.csv` is the Rev 4 verification; no references were added or altered this
    pass, but a fresh reference-verification run is a separate instrument the gate does not perform.
  - Figures 1, 3 and 4 PNGs are unchanged, code and baked text checked clean; only Figure 2 and the
    visual abstract required redrawing.
  - UK-34's recorded A2 exposure sits in that paper's own workspace, untouched by this pass.
- **Journal target.** Journal of Banking Regulation, retargeted from the Journal of Financial
  Stability named in this folder's tracking-copy README, see the housekeeping note below.

## Housekeeping found while filing this batch

Two things surfaced while moving files that are worth recording even though this pass did not repair
either of them.

**The `06-papers-by-status/2 To revise/<paper>/` tracking copies are stale, dated 20 July, against
the workspace files dated 7 August.** Confirmed by direct diff for all four papers in this batch,
including UK-17, which was not moved: every `.docx` and `response-to-reviewers.md` in the tracking
folder differed from its workspace source of truth before this pass copied fresh files across for the
three that moved. Each paper's own README names the workspace as the source of truth, so this is a
known and accepted design, but it means nobody should read a `2 To revise` tracking copy as current
without checking the workspace first. Not fixed here for the sixteen remaining papers this batch did
not touch; worth a dedicated refresh pass of its own.

**`STATUS.md` and the per-paper README index cards were already out of date before this batch ran,**
predating even the UK-1a, UK-2 and UK-11 move. `STATUS.md`'s own count table still read "1 To submit:
1" and "2 To revise: 26 plus thesis" although the folders on disk already held 4 and 23 respectively
before this batch started. UK-M1, UK-7 and UK-8's own `2 To revise` README index cards also named
their old, superseded journal targets and, for UK-M1, the retired regime-collapse framing. A dated
note was appended to the foot of each moved paper's README, original text left in place and nothing
rewritten, recording the correction. `STATUS.md`'s counts are corrected as part of this batch.

## Folder moves made this batch

Moved from `2 To revise` to `1 To submit`, each with its docx, cover letter, response to reviewers
and visual abstract copied fresh from the workspace (the `2 To revise` copies were stale, see above),
plus its README carried across with a dated note appended rather than rewritten:

- UK-M1 (`UKM1.docx`), source `05-paper-workspaces/UKM1-conformal-credit/`
- UK-7 (`UK07.docx`), source `05-paper-workspaces/UK07-renewables-spv-credit/`
- UK-8 (`UK08.docx`), source `05-paper-workspaces/UK08-scenario-backtest/`

Not moved: UK-17, held in `2 To revise` on its own record's stated precondition, see above.

`06-papers-by-status/STATUS.md` counts updated to match: `1 To submit` from 4 to 7 papers (UK-1a,
UK-2, UK-11 and UK-37 already there, plus UK-M1, UK-7 and UK-8), `2 To revise` from 23 to 20 papers
plus the thesis. Total across all four folders is unchanged at 47, since this batch only moves papers
between two of them.

## Batch 2 of 6, 8 August 2026

Papers: UK-M2, UK-M3, UK-M4, UK-16. All four came back with a green mechanical gate (exit 0, 8 of 8
checks, 0 findings). All four moved to `1 To submit`. This batch completes the methods quartet, see
the load-bearing update above.

### UK-M2, UKM2-creditshift-benchmark

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** PASS, exit 0: all 8 checks green against the rebuilt `UKM2.docx`; 0 live withdrawn
  strings (10 deliberate marker-annotated exemptions, each inspected); 4 envelope extremes
  harvested, 0 missing, 0 without a winning cell; abstract 349 of 349 words; no word cap asserted,
  none sourced in `03-journals/SUBMISSION-FACTS.md` for the International Journal of Forecasting.
- **Key finding.** An envelope check (`candidate_space.py`, the model by regime by alpha lattice the
  paper's own code derives, 40 cells, all evaluated) confirms the published decay bound: the true
  envelope, 16.73 percentage points (gbm, GFC, alpha 0.1) to 87.87 points (mlp, COVID, alpha 0.1),
  equals the printed "17 to 88" with the same winning cells. This is the first paper in the
  programme whose published bound is the true extreme of its own space, because Tables 2 and 3
  publish a full 20-cell slab rather than a one-dimensional star. Three narrower misses run in both
  directions. The abstract's "as low as 0.03" coverage floor is not the floor of its own space: the
  true floor is 0.0113, at mlp, COVID, alpha 0.2, a deeper collapse than advertised (the favourable
  direction), and it needs an alpha qualifier the abstract does not carry. Under the paper's own
  seed dimension the 17-point floor slips to 16.40 points (gbm, GFC, alpha 0.1, seed 3), outside the
  published floor, the unfavourable direction though small, 0.33 points. And the seed-extended
  space, 240 cells, is unboundable from the shipped artefacts: the tool refused at 25 per cent
  coverage, because the multiseed companion run is itself a star arm, gbm only and alpha 0.1 only,
  so the 88-point ceiling cell (mlp) carries zero seed replication. Degradation is universal: decay
  is positive in all 100 computed cells.
- **What changed.** Nothing needed repair at the centre; this pass's envelope check confirms rather
  than corrects the headline decay bound, the first such confirmation in the programme. The
  abstract's coverage-floor statistic and the seed-dimension boundary are the two places this pass
  found daylight between the printed numbers and the paper's own derived space, both narrow.
- **What remains open.**
  - A5 repair-universality across the 40-cell lattice remains UNTESTED, the registered criteria are
    inadmissible; the manuscript scopes its claim to five strategies at the GFC, which Table 4
    supports. An adversary re-registration with non-default-coverage and strict-ECE conditions is
    the outstanding attack.
  - Seed replication for the non-gbm zoo was never computed, 180 of 240 cells; the manuscript now
    states no seed-robustness bound is claimed beyond gbm, including at the 88-point ceiling cell.
  - The frame-stage rebuild from documents alone has never been adversarially verified
    post-pinning, only the split stage has; stated in sections 3.1 and 5.3 rather than claimed as
    verified.
  - The U2 archival DOI deliverable is due at acceptance only, stated as such; the U1 priority claim
    rests on the named nearest-neighbour search.
  - Gate blind spots apply: PNG pixel text (figures and the visual abstract were regenerated from
    repaired source on 7 August 2026), paraphrase, and claim truth beyond the tables this pass
    re-verified against the shipped JSONs.
- **Journal target.** International Journal of Forecasting, unchanged, confirmed directly against
  the workspace cover letter.

### UK-M3, UKM3-xai-battery (retargeted)

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** PASS, 8 of 8 checks, 0 findings, 0 skipped, exit 0. Withdrawal swept from the explicit
  `WITHDRAWN.txt`, 18 patterns, 0 live survivors.
- **Key finding.** An envelope check (`candidate_space.py`, the 24-cell product derived from
  `run_xai_temporal_gse.py` and `run_xai_referee.py`, model by tau-rule by action-cap by B, all
  reproduced to nine decimal places) finds the abstract's matched-collapse claim, "0.125 to 0.253",
  is a star read and fails at both ends over its own arm: the true matched envelope is [0.097074,
  0.261905]. The true full-space minimum, 0.097074 at gbm, matched, cap 1, B8, sits 23 per cent
  below the published floor; gbm's z-score falls to 1.11 sigma there, and the floor fails even at
  the paper's own cap 2 (0.118862 at B8, 0.108511 at the pre-registered B10). The published maximum,
  0.429422 (scorecard, raw, cap 2, B8), is the true maximum, the first published endpoint in the
  whole programme to coincide with the true extreme. All 24 cells carry a positive drop, so the sign
  survives space-wide; the star reaches only 6 of the 24 cells and misses the true minimum by 0.083.
- **What changed.** The paper is retargeted from the European Journal of Operational Research to
  Decision Support Systems, confirmed directly against the workspace cover letter. This completes
  the reframe flagged as outstanding in batch 1: recourse invalidation is now reported as tracking
  out-of-time vintage displacement rather than the crisis boundary itself, see the load-bearing
  update above.
- **What remains open.**
  - The gate's twelve non-checks apply; `references/VERIFICATION-REPORT.md` was not re-run this
    pass, the reference list is unchanged.
  - Decision Support Systems has no entry yet in `03-journals/SUBMISSION-FACTS.md`; no caps are
    asserted anywhere in the manuscript, but publisher facts should be verified before actual
    submission.
  - The recourse arm remains B equal to 8 against a pre-registered 10, disclosed; the envelope
    covers both counts.
  - The mlp matched arm carries a possible crisis-specific component that is unquantified, stated
    in sections 5.3, 5.7 and 7.5.
  - The Figure 2 PNG suptitle still reads "the real regime retrain destabilises top-3 reasons beyond
    bootstrap noise", true descriptively but a candidate for softer wording.
  - `battery_spec.md` keeps its pre-correction European Central Bank pin pages with a legend note
    pointing to the manuscript's corrected pages; `NOVELTY-GATE.md` in the shared docs still carries
    an unsourced "adequately explainable" flag.
- **Journal target.** Decision Support Systems, retargeted from the European Journal of Operational
  Research. Confirmed directly against the workspace cover letter.

### UK-M4, UKM4-mortgage-multistate

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0: 8 of 8 checks PASS, 0 skipped, 0 findings. Envelope check active, 4 extremes
  harvested, all present with winning cells. Withdrawal swept from the explicit `WITHDRAWN.txt`, 15
  patterns, 0 live survivors (11 marker-exempt, 23 audit-trail).
- **Key finding.** The abstract's only positive result, an AUC of 0.745 to 0.843 "for every family
  across every regime" on the transition from current to early delinquency, is the extreme of the 10
  cells the manuscript's tables print, not of the 18 the sentence asserts. The space, derived from
  the paper's own code by `candidate_space.py` (3 families by 6 regimes by the (0,1) transition, 18
  cells, all 18 evaluated, 0 skipped), gives a true envelope on the paper's own released output of
  [0.74545, 0.87186], and a true full-cell envelope of [0.74344, 0.87210]; the minimum cell is gbm
  at COVID and the maximum is mlp_hazard at post-GFC in both readings. The upper endpoint fails by
  plus 0.029, in cells Table 4 omits (a boot95 interval of [0.8710, 0.8733] excludes 0.843
  decisively). The lower endpoint fails at three decimal places on the full-cell statistic, 0.743,
  in the very cell that produced the published 0.745, an artefact of an undisclosed reservoir
  subsample; that cell's own confidence interval, [0.7392, 0.7476], brackets 0.745, so this
  violation is marginal rather than decisive. The printed endpoints reproduce, to the digit, as the
  10-cell truncated-subset extremes, 0.74545 and 0.84337, confirming the portfolio's now-familiar
  truncated-factorial defect from the paper's own stored numbers. Honestly in the other direction:
  all 18 cells sit at or above 0.743, so the qualitative claim survives even though the published
  range does not.
- **What changed.** The abstract's discrimination range is corrected from the 10-cell truncated read
  to the full 18-cell envelope, with the winning cells named. Nothing else needed repair at the
  centre.
- **What remains open.**
  - The gate's twelve declared non-checks apply, notably claim truth and paraphrase; the
    `references/VERIFICATION.md` instrument was not re-run this pass.
  - `03-journals/SUBMISSION-FACTS.md` has no Journal of Forecasting entry, so no cap or publisher
    fact is asserted anywhere and the gate is clean on that count; add a sourced entry before actual
    submission.
  - The cover letter carries an editor-name placeholder.
  - The `ENVELOPE-CHECK.md` header rename (min_cell to min cell, values untouched) should be noted
    to the adjudicator: it made a vacuous check bite, the opposite of weakening, but it does edit an
    analyst file.
- **Journal target.** Journal of Forecasting, not the International Journal of Forecasting the
  tracking-copy README named; confirmed directly against the workspace cover letter. These are two
  distinct journals.

### UK-16, arrears-without-possessions

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0, all eight checks PASS (abstract, numbers, cross-references, withdrawal,
  envelope, subspace, docx, style) against the rebuilt `UK16.docx`. Withdrawal swept on 27 patterns,
  0 live survivors.
- **Key finding.** The reframe holds: the segment and perimeter claim, and the mix-standardised
  compression chain of 1.40 and 1.22 built on it, die against the 2016Q1 reporting-boundary move
  that UK-37's own input-data audit documented; the section-C aggregate finding survives. The
  envelope check, run against 102 published cells reproduced first, finds the E1 headline convention
  grid is the programme's first exactly confirmed published bound: 2.48 to 2.65 for 2025, across all
  years, both floor and ceiling. But the promoted flow-matched floor repeats the programme's
  signature defect on the data-derived grid: the true minimum is 1.259 (2025, window 1, lag 4; 1.395
  under window 4 or more at a never-evaluated lag 2) against a published 1.547. The sign survives
  everywhere regardless: 0 of 468 computable cells fall at or below parity.
- **What changed.** The paper's title and headline are reframed away from the regulatory-perimeter
  claim, to "Arrears Without Possessions: Measuring the Compression of the UK Mortgage Possession
  Pipeline, 2009 to 2025", following the 2016Q1 boundary defect. The promoted flow-matched floor
  statistic is corrected to reflect the true minimum of the data-derived grid rather than a single
  convention.
- **What remains open.**
  - Adjudicator sign-off on two implemented changes: the baseline-year dismissal (definitional;
    published sensitivity 0.87 to 2.86) and the duration-share floor restatement from 35.9 to 34.8.
    Both are already in the deliverables, awaiting sign-off rather than further work.
  - A dedicated reference-verification pass is needed; reference [4] carries its own to-be-confirmed
    flag and `references/VERIFICATION.md` predates the reframe.
  - The cover letter carries editor-name placeholders, to be filled before actual submission.
  - The gate's twelve not-performed checks remain unverified by machine; green is not full
    clearance.
- **Journal target.** International Journal of Housing Policy, not the Journal of Financial
  Stability ladder the tracking-copy README named. Confirmed directly against the workspace cover
  letter.

## Housekeeping found while filing batch 2

The tracking-copy staleness batch 1 flagged recurred exactly as predicted. `06-papers-by-status/2 To
revise/<paper>/` copies for all four papers in this batch were dated 20 to 23 July against workspace
sources dated 7 to 8 August, more than a fortnight stale in every case, confirmed by direct
modification-time comparison before this pass copied fresh files across for all four moves. The same
known, accepted design applies: each paper's own README names the workspace as the source of truth.

A further, larger staleness surfaced this batch, worse than the per-paper README cards batch 1
already flagged. The top-level folder index pages, `06-papers-by-status/1 To submit/README.md` and
`06-papers-by-status/2 To revise/README.md` themselves, predate even the cheapest-three move:
`1 To submit/README.md` still lists only four papers (UK-37, UK-1a, UK-2, UK-11) and is silent on
UK-M1, UK-7 and UK-8 from batch 1 and all four papers moved this batch; `2 To revise/README.md`
still counts "twenty-six papers" and lists UK-1a, UK-2, UK-7, UK-8 and UK-11 among its eighteen
"manuscript exists" papers, although all five had already left this folder before or during batch 1.
Not fixed here: this record keeper's mandate is the per-paper tracking copies and this document, not
the top-level index pages. Flagged for the same dedicated refresh pass batch 1 asked for on
`STATUS.md`, now widened to cover these two files as well.

## Folder moves made this batch

Moved from `2 To revise` to `1 To submit`, each with its docx, cover letter, response to reviewers
and visual abstract copied fresh from the workspace (the `2 To revise` copies were stale, see above),
plus its README carried across with a dated note appended rather than rewritten:

- UK-M2 (`UKM2.docx`), source `05-paper-workspaces/UKM2-creditshift-benchmark/`
- UK-M3 (`UKM3.docx`), source `05-paper-workspaces/UKM3-xai-battery/`
- UK-M4 (`UKM4.docx`), source `05-paper-workspaces/UKM4-mortgage-multistate/`
- UK-16 (`UK16.docx`), source `05-paper-workspaces/UK16-arrears-without-possessions/`

All four papers processed this batch moved; none was held.

`06-papers-by-status/STATUS.md` counts updated to match: `1 To submit` from 7 to 11 papers, `2 To
revise` from 20 to 16 papers plus the thesis. Total across all four folders is unchanged at 47,
since this batch only moves papers between two of them.

## Running tally, the 23 papers in `2 To revise` at the start of this programme

Batches 1 and 2 have together processed 8 of 23 papers, about 35 per cent. Of those 8: 7 moved to
`1 To submit` (UK-M1, UK-7, UK-8, UK-M2, UK-M3, UK-M4, UK-16), 1 stayed in `2 To revise` pending one
more step (UK-17). 15 papers have not been touched by this programme at all.

| Batch | Papers processed this batch | Moved to submit | Held, one step short | Still untouched after this batch |
|---|---|---|---|---|
| 1 of 6 (7 August 2026) | UK-M1, UK-7, UK-17, UK-8 | UK-M1, UK-7, UK-8 | UK-17 | 19 |
| 2 of 6 (8 August 2026) | UK-M2, UK-M3, UK-M4, UK-16 | UK-M2, UK-M3, UK-M4, UK-16 | none | 15 |
| 3 to 6 | not yet run | | | to be updated by the next batch |

### Manuscript exists, needs changes (8 remain in `2 To revise` of this category)

The category is the "manuscript exists, needs changes" set from `2 To revise/README.md`, 18 papers
originally, minus UK-1a, UK-2 and UK-11, already moved before this programme began, minus UK-M1,
UK-7 and UK-8, moved by batch 1, minus UK-M2, UK-M3, UK-M4 and UK-16, moved by batch 2.

| Paper | Status after batch 2 |
|---|---|
| UK-15 | Not yet started. Batch 3. |
| UK-17 | Processed, gate green, held pending independent repair-verification pass, see batch 1 above |
| UK-18 | Not yet started. Batch 3. |
| UK-19 | Not yet started. Batch 3. |
| UK-20 | Not yet started. Batch 3. |
| UK-22 | Not yet started |
| UK-26 | Not yet started |
| UK-29 | Not yet started |

UK-16 processed and moved by batch 2. UK-M2, UK-M3 and UK-M4 processed and moved by batch 2,
completing the methods quartet with UK-M1, see the load-bearing update above.

### Claim set certified, no manuscript yet (8, none touched by batches 1 or 2)

| Paper |
|---|
| UK-33 |
| UK-35 |
| UK-36 |
| UK-38 |
| UK-39 |
| UK-40 |
| UK-41 |
| UK-42 |

## Next session resume point

Batch 3 of 6 has not started. Papers: UK-15, UK-18, UK-19 and UK-20, continuing the "manuscript
exists, needs changes" category in order. This leaves, for a later batch, UK-17 (processed, held
pending only the independent repair-verification pass, not a fresh read from scratch), UK-22, UK-26
and UK-29, plus the 8 "claim set certified, no manuscript yet" papers (UK-33, UK-35, UK-36, UK-38,
UK-39, UK-40, UK-41, UK-42), untouched throughout batches 1 to 3.
