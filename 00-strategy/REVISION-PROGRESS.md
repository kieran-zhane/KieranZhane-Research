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

## Batch 3 of 6, 12 August 2026 (compiled from the commit record)

Papers: UK-15, UK-19, UK-20, UK-18, UK-17, UK-22, in the order each was committed. This batch grew
past the original four-paper plan of UK-15, UK-18, UK-19 and UK-20: UK-17, held since batch 1 on its
own stated precondition, and UK-22, originally scoped for a later batch, were both pulled forward
and cleared alongside the four. All six came back gate green and all six moved to `1 To submit`.
This closes the "manuscript exists, needs changes" category entirely; only UK-26 and UK-29 were left
in it going into batch 4.

A note on how this section was written, since it differs from batches 1, 2 and 4. No single
record-keeper pass recorded this batch at the time it happened: each paper was repaired and gated in
its own commit rather than handed to a record keeper as one batch, and this document's own record
fell behind as a result, its own foot still reading "Batch 3 of 6 has not started" while six more
papers had already cleared the gate and moved on disk. The entries below are compiled from those six
commits' own messages and from the README card each paper now carries in `1 To submit/`, both
primary sources, rather than from a structured hand-off in the shape batches 1, 2 and 4 received.
Gate mechanics and what changed are therefore well sourced below; a full "what remains open" list
was not handed down for these six papers and is not invented here. Each paper's own `attacks/` and
`RESULTS.md` in its workspace carry the complete picture.

### UK-15, UK15-heat-pump-incidence

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0, all eight checks PASS, 55 findings resolved to zero. The last four were proven
  as correct prose rather than repaired, the decisive case being Table 4: the citing sentence gives
  four block contributions that are products of the table's own share and C_IMD columns (0.475 x
  0.1235 = +0.0587, 0.369 x -0.1243 = -0.0459, 0.117 x -0.0117 = -0.0014, 0.039 x 0.1517 = +0.0059,
  summing to the printed +0.0173 aggregate index), which a literal-match check cannot see. This is
  also where the gate gained its recorded-exceptions mechanism: an exception lives in the paper's own
  `attacks/GATE-EXCEPTIONS.md`, must carry evidence or it is ignored, prints in full on every run,
  and is reported stale if its finding stops firing.
- **Key finding.** A well-powered null, not an underpowered one. Across 23.5 million England and
  Wales EPC certificates, the concentration index of Boiler Upgrade Scheme heat pump adoption by
  deprivation decile is +0.0173 (95 per cent bootstrap interval -0.0005 to +0.0357) against 80 per
  cent power to detect 0.0255 or larger. The null is the sum of two large, opposed components that
  cancel: owner-occupied adoption is pro-affluent (+0.1235) while social-rented retrofit is
  pro-deprived (-0.1243), and the adoption profile by decile is a non-monotone inverted U. The
  property-value concentration index, +0.1596, loses 80 to 90 per cent of its magnitude once
  mains-gas prevalence and rurality are conditioned on, so that gradient is the gas grid, not wealth.
  The deprivation-targeted ECO obligation scheme reaches -0.2484 on identical machinery, confirming
  the flat-grant null is a real absence of targeting.
- **What changed.** Nothing needed repair at the paper's centre; the last four findings were correct
  prose, proven rather than reworded. The title now states plainly what the paper is: a well-powered
  null, not a failure to detect one.
- **What remains open.** Not itemised beyond the above in this compiled entry; see
  `attacks/GATE-EXCEPTIONS.md` and `RESULTS.md` in the paper's own workspace for the full list.
- **Journal target.** Ecological Economics, ladder then Energy Policy, then Energy Economics.
  Confirmed against the workspace README card.

  **Correction added 13 August 2026 (batch 5, record keeper pass).** This is wrong. The workspace
  cover letter, checked directly rather than against the README card, opens "submitted for
  consideration as a research article in Energy Policy": the target is Energy Policy, not Ecological
  Economics. Batch 3 was compiled from the commit record rather than run as a live verification pass,
  which is how a README-card reading rather than a cover-letter reading got recorded as confirmed.
  The tracking-copy README at `1 To submit/UK-15/README.md` carried the same error and now carries
  its own corrective note alongside this one.

### UK-19, UK19-ifrs9-stage-discretion

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Green. Its seven cross-reference findings were all one relation, a sentence reporting a
  RESULT and citing a section for the METHOD behind it, verified target by target; a section cited
  for a method now counts as supporting the method rather than the figures. One finding ran the
  other way and is worth noting: the response letter reports what Table 4 was corrected to carry, so
  a superseded value is absent from the current table by construction, which a literal check cannot
  tell apart from a value that is simply missing.
- **Key finding.** How much of the IFRS 9 stage-2 share European banks report is a persistent bank
  trait rather than a shared response to common shocks. Unconditionally it is almost entirely a bank
  characteristic: quarter effects explain 0.38 per cent of its variance and the persistent
  between-bank style share is 0.865, holding at 0.842 out of time on a split at end-2022. Adding
  portfolio composition and observed credit quality removes 76.9 per cent of the persistent
  variance, and the style share falls to 0.551 (jackknife interval 0.379 to 0.724); because a bank's
  exposure-class and country mix barely varies within the bank, the true style share cannot be
  point-identified from public data and is reported as a bound, 0.551 to 0.865. Against three
  measures of the same loan books carrying no staging discretion, the stage-2 share's persistent
  component is proportionally smaller than the objective measures', not larger, reversing what an
  earlier draft claimed before each measure was properly scaled. Priced onto the 2025 book, the
  surviving style corresponds to a gross reallocation of EUR 357.5 billion of stage-2 stock across
  banks, 23.2 per cent of the total.
- **What changed.** Nothing needed repair at the centre; the cross-reference findings were verified
  as correct prose rather than corrected.
- **What remains open.** Not itemised beyond the above in this compiled entry; see the paper's own
  workspace for the full list.
- **Journal target.** Journal of Financial Stability, ladder then Journal of Banking and Finance,
  then Journal of Financial Intermediation. Confirmed against the workspace README card.

### UK-20, UK20-biodiversity-market

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Green. Two untraced letter figures were both real and are now fixed: a top-five
  importing share of 23.5 per cent that the paper itself never carries came out of the letter, and a
  derived "11.3 per cent written down" is now stated as one minus 0.887, a figure a reader can check
  against the manuscript directly. The stale-exception guard caught two genuine problems on this
  paper before the gate went green: one exception entry carrying two line numbers that matched
  neither finding, and two findings that shifted by a line after an edit and were correctly flagged
  stale rather than silently kept.
- **Key finding.** Mandatory Biodiversity Net Gain writes down off-site compensation by a spatial
  risk multiplier of 1.00, 0.75 or 0.50 depending on distance from the loss, but England's public
  register does not publish the multiplier. Recovered parcel by parcel from the register's own
  credited-units-per-conveyed-hectare arithmetic across 1,687 of 2,419 allocations, the realised
  market runs at a credited-unit-weighted mean multiplier of 0.887 (95 per cent interval 0.838 to
  0.931), falling to 0.834 on trades identified strictly within parcel and rising to 0.906 on the
  least favourable coverage cut. An earlier claim that developers are conveyed "at least 14.2 per
  cent" more gain-site value than they are credited with, stated as a hard floor, was withdrawn: that
  figure is the least favourable of three coverage cuts, not a bound across the paper's own
  assumption-free scenarios, under which over-delivery can be as low as about 9 per cent. The
  direction survives every cut and both bounds; only the magnitude is now a range rather than a
  floor. An abandoned first design, a biodiversity-unit-weighted deprivation-displacement headline
  that a rural-urban composition term dissolved entirely, is carried in full as a documented limit of
  what the register can support.
- **What changed.** The two letter figures above are corrected; the withdrawn floor claim is
  restated as a range.
- **What remains open.** Not itemised beyond the above in this compiled entry; see the paper's own
  workspace for the full list.
- **Journal target.** Ecological Economics, ladder then Land Use Policy, then Global Environmental
  Change, then People and Nature. Confirmed against the workspace README card.

### UK-18, UK18-petitioning-creditors

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0, 42 findings to nothing. The last letter defect was a recomputation whose
  denominators appear nowhere in the paper; the working now rests on the two percentages the paper
  does carry, 55.4 minus 35.5 is 19.9 either way. This paper also exposed a real bug in the
  exception-matching mechanism itself: a line carrying two distinct findings only matched the first
  exception entry, leaving the second reported stale for ever. Fixed by having the matcher skip
  already-consumed entries; the mutation suite and all eight hand-cleared papers were regression
  tested afterwards and still exit zero with no stale entries.
- **Key finding.** The first reproducible census of advertised UK winding-up petitions, 24,688 of
  them between January 2022 and July 2026, estimating petitioning-creditor identity by
  post-stratifying a labelled sample of parsed notices. HM Revenue and Customs is the petitioning
  creditor on 50.6 per cent of advertised petitions, but the paper's own standing rule takes the
  least favourable admissible estimator, 44.6 to 55.9 per cent, straddling one half, so a majority is
  explicitly not claimed. HMRC is the single largest petitioning creditor by a factor of 1.35 over
  the entire residual trade, landlord and individual category combined, while banks and asset-based
  lenders present only 4.5 per cent of petitions. An earlier claim that the least favourable
  admissible reading of the 2022 to 2025 rise is +17.1 percentage points was withdrawn: it
  multiplied a valid rebase by a firm-mix attenuation the paper's own attack had already invalidated,
  and is replaced by a base-dependent family running +7.7 to +31.0 points with no single headline
  number defensible. What survives every rebasing is the volume decomposition: HMRC accounts for
  87.4 per cent of the post-pandemic recovery in advertised-petition volume.
- **What changed.** The letter's recomputed percentage-point difference is corrected; the exception
  mechanism itself was fixed.
- **What remains open.** Not itemised beyond the above in this compiled entry; see the paper's own
  workspace for the full list.
- **Journal target.** Journal of Financial Stability, ladder then Journal of Banking and Finance,
  then Journal of Corporate Finance. Confirmed against the workspace README card.

### UK-17, UK17-dro-fresh-start (retargeted)

- **Verdict.** Ready. Gate green. Moved to `1 To submit`. This resolves the precondition batch 1
  left open: the submission gate, batch 1's own record notes, did not exist yet when UK-17 was first
  gated, and the precondition it named was an independent repair-verification pass. The submission
  gate is that independent mechanical check, built after batch 1's note was written, and UK-17
  passes every one of its eight checks with nothing skipped. The substantive finding is unchanged
  from batch 1 and is not restated here; see the batch 1 entry above.
- **Gate.** PASS, 8 of 8, no skips.
- **What changed since batch 1.** The journal target moved. Batch 1 recorded Fiscal Studies. The
  workspace cover letter now targets the Journal of Banking and Finance, ladder then Journal of
  Financial Stability, then Fiscal Studies, a genuine retarget rather than a restatement, confirmed
  directly against the workspace.
- **What remains open.** As batch 1 recorded: C1 placebo support, C3, C4 and C6 remain UNTESTED
  under v2; no Fiscal Studies (or now Journal of Banking and Finance) entry existed in
  `03-journals/SUBMISSION-FACTS.md` as of batch 1, not rechecked this pass.
- **Journal target.** Journal of Banking and Finance, retargeted from Fiscal Studies as recorded in
  batch 1. Ladder then Journal of Financial Stability, then Fiscal Studies.

### UK-22, UK22-zombie-queue

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Green. Its ten cross-reference findings are the same class now verified on five separate
  papers in this programme: a section cited for the method, detector or argument behind a figure the
  citing sentence itself reports, both targets checked directly against the manuscript's own section
  line ranges. Five papers carrying the same exception class is recorded as the argument for fixing
  the check itself rather than continuing to record individual exceptions against it.
- **Key finding.** How much of Great Britain's 691.37 GW contracted transmission connection queue,
  the NESO Transmission Entry Capacity Register on 17 July 2026, 2,070 projects, is held by
  developers whose latest Companies House filing shows negligible balance-sheet substance. The raw
  headline is 15.52 per cent of the queue, 107.28 GW. The post-attack, pre-specified headline is
  7.44 per cent, 51.43 GW, once every entity with a traceable capitalised group affiliate is carved
  out; the honest range across detectors runs from 4.17 per cent, which crosses the paper's own
  pre-specified one-third overturn threshold, to 12.87 per cent, so the statistic survives the
  attack weakened rather than overturned. A behavioural claim that thin-filing standalone developers
  exit the queue faster than capitalised ones was withdrawn in full: fourteen of its seventeen
  supporting exits belonged to a single developer, and excluding that one developer flips the rate
  ratio from 3.24 to 0.65. A related age-band robustness claim was also withdrawn as an artefact of
  measuring developer age at the end of the panel rather than at the time of risk. What remains
  solid: queue attrition is slow overall, 2.33 per cent of positions exit per year while the queue
  more than doubled since 2023; thin-filing capacity is disproportionately parked at the earliest
  planning stage; and the post-reform Gate 1 holding category carries roughly twice the thin share of
  unclassified capacity, 21.7 against 11.4 per cent.
- **What changed.** Two claims withdrawn in full (the exit-speed and age-band behavioural claims);
  the primary headline survives weakened rather than overturned.
- **What remains open.** Not itemised beyond the above in this compiled entry; see the paper's own
  workspace for the full list. The commit record also notes that UK-22, UK-26 and UK-29 all sat
  without an envelope check ever having been run, which batch 4 addresses for the latter two.
- **Journal target.** Energy Policy, ladder then Energy Economics, then Utilities Policy. Confirmed
  against the workspace README card.

## Housekeeping found while filing batch 3

The tracking-copy staleness batches 1 and 2 flagged recurred again. `06-papers-by-status/2 To
revise/<paper>/` copies for all six papers in this batch predated their workspace sources; fresh
files were copied across rather than the stale tracking copies, the same known and accepted design
as before. Unlike batches 1 and 2, this batch's moves used a freshly written README index card for
each paper rather than an old card carried across with a dated note appended; both are valid under
the same "workspace is the source of truth" rule, and the cards read cleanly either way.

The larger staleness batch 2 flagged, the top-level `1 To submit/README.md` and `2 To
revise/README.md` index pages themselves, has now grown by six more papers without those pages being
touched. Still not fixed here, for the same reason as before: this record keeper's mandate is the
per-paper tracking copies and this document, not the top-level index pages. Flagged again for the
dedicated refresh pass batches 1 and 2 both asked for.

## Folder moves made this batch

Moved from `2 To revise` to `1 To submit`, each with its docx, response to reviewers and visual
abstract copied fresh from the workspace, plus a freshly written README index card:

- UK-15 (`UK15.docx`), source `05-paper-workspaces/UK15-heat-pump-incidence/`
- UK-19 (`UK19.docx`), source `05-paper-workspaces/UK19-ifrs9-stage-discretion/`
- UK-20 (`UK20.docx`), source `05-paper-workspaces/UK20-biodiversity-market/`
- UK-18 (`UK18.docx`), source `05-paper-workspaces/UK18-petitioning-creditors/`
- UK-17 (`UK17.docx`), source `05-paper-workspaces/UK17-dro-fresh-start/`, released from hold
- UK-22 (`UK22.docx`), source `05-paper-workspaces/UK22-zombie-queue/`

All six papers processed this batch moved; none was held. This closes the "manuscript exists, needs
changes" category entirely; UK-26 and UK-29 are the only papers left with a manuscript still needing
changes, and batch 4 addresses both.

`06-papers-by-status/STATUS.md` counts, not updated at the time this batch actually ran, are
corrected as part of this record-keeper pass: `1 To submit` from 11 to 17 papers, `2 To revise` from
16 to 10 papers plus the thesis. Total across all four folders is unchanged at 47, since this batch
only moves papers between two of them.

## Batch 4 of 6, 12 August 2026

Papers: UK-26, UK-29, UK-39, UK-33. UK-26 and UK-29 are the last two "manuscript exists, needs
changes" papers, finished to green from their stage-1 envelope probes, the two papers the batch 3
commit record flagged as sitting without an envelope check ever having been run. UK-39 and UK-33 are
the first two of the eight "claim set certified, no manuscript yet" papers to have a manuscript
written and gated. All four came back with a green mechanical gate. All four moved to `1 To submit`.

### UK-26, UK26-payment-practices

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** Exit 0; 8 of 8 checks PASS (abstract, numbers, cross-references, withdrawal, envelope,
  subspace, docx, style); 0 findings, 0 skips, no `GATE-EXCEPTIONS.md` entries needed; withdrawal
  sweep found 0 live survivors against the explicit `WITHDRAWN.txt`.
- **Key finding.** The derived envelope (D_metric x D_cutoff, four cells) is degenerate for the
  surviving statistic: failed share 0.509, pooled control rate 0.273, pooled risk ratio 1.87,
  identical in all four cells (winning cell D_metric = avg_days, D_cutoff = event; 4 of 4 evaluated;
  the carrier cell re-proven against `redteam_fixes.json` to six decimal places), because the
  silence leg consumes neither construct. The four governing thresholds, SILENCE_DAYS 365,
  DUTY_ESTABLISHED_DAYS 550, COHORT_DAYS 366 and MIN_CONTROLS 5, are single constants outside every
  derivable space, so 28 of 55 and 0.273 are single-cell results with respect to them. The
  manuscript now says so plainly, and carries A4's 648-cell sweep range, pooled ratio 1.55 to 2.94,
  seven zero-covering corner cells, in place of the withdrawn "least favourable defensible cut"
  superlative.
- **What changed.** The abstract's superlative framing around the least favourable cut is withdrawn
  and replaced with the honest envelope range and an explicit statement that the four governing
  thresholds sit outside any derivable space.
- **What remains open.**
  - A7, the size-and-age comparator, is UNTESTED, a falsification control that could not be
    constructed; now disclosed in sections 6.2 and 6.4. Re-registering it per the adjudication is
    the route back up to the Journal of Financial Stability from the British Accounting Review.
  - A3's drift cut space, 1,152 cells, and the A8 recovery leg are UNTESTED; drift-cut spans remain
    scoped to the cuts actually reported.
  - Nothing bounds COHORT_DAYS 366 or MIN_CONTROLS 5; the paper states plainly that the design
    cannot bound them.
  - `references/VERIFICATION.md` flags reference [2]: construction-retention reporting came via the
    (No. 2) 2024 instrument, not SI 2024/444, and needs a primary-source check before that claim is
    edited.
- **Journal target.** British Accounting Review, ladder then International Review of Financial
  Analysis. Confirmed against the workspace cover letter.

### UK-29, UK29-complaints-lender-exit

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** PASS, exit 0: all eight checks green (abstract, numbers, cross-references, withdrawal,
  envelope, subspace, docx, style); four envelope extremes harvested and matched with winning cells;
  one verified exception consumed, none stale. No check weakened.
- **Key finding.** The envelope minimum over the space the code itself sweeps is an odds ratio of
  1.71 at the winning cell D_horizon = 5 (7 events, 2,558 rows; 95 per cent interval 0.97 to 3.00;
  Wald p = 0.063; below the 7-event detectability floor of 2.88), far below the 3.12 the abstract
  called "the least favourable pre-specified cut"; the maximum is 7.91 at D_horizon = 1. The
  published 3.12 is the minimum over the pre-specified ladder rungs, h = 0 to 4, only, a line rather
  than a product space (exit definition, intensity normalisation and risk-set construction were
  never swept), and the manuscript now says exactly that, printing both extremes with their machine
  cell descriptors. The five pipeline rungs reproduce `attack.json` to within 1e-6.
- **What changed.** The abstract's "least favourable pre-specified cut" framing around 3.12 is
  corrected to state plainly that this is the minimum over a pre-specified ladder, not the full
  derived space, and the true envelope minimum and maximum are both printed with their winning cells.
- **What remains open.**
  - Eight of nine v2-registered claims remain UNTESTED; the register's own controls failed at 12
    events. The size confound has no admissible test, which the adjudication says blocks a Journal
    of Banking and Finance upgrade but not the Journal of Banking Regulation target.
  - No Journal of Banking Regulation entry exists in `03-journals/SUBMISSION-FACTS.md`, so no word
    cap may ever be asserted to the editor; the cover letter asserts none for exactly this reason.
  - `figures/visual_abstract.png` was not rebuilt: its generating code was read and renders no
    withdrawn or least-favourable text, a pre-specified ladder with intervals only.
  - The references verification instrument was not re-run this pass; the reference list is
    untouched.
- **Journal target.** Journal of Banking Regulation. Confirmed against the workspace cover letter.

### UK-39, UK39-field-birthdays

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** `submission_gate.py` exits 0: abstract, numbers, cross-references, withdrawal, docx and
  style all PASS, 0 findings. Envelope and subspace SKIP, by design: no `ENVELOPE-CHECK.md` exists
  for this paper, because the v2 register's U9 amendment bound all extremes to programmatic
  enumeration inside the attacks themselves, and every manuscript extreme names its winning cell.
  Two verified exceptions consumed, printed with evidence, neither stale.
- **Key finding.** The manuscript asserts only the ten certified claims from the protocol v2
  adjudication. Three register demonstrations: a naive pooled shift of +71.21, +97.86 and +99.34
  percentage points at the documented event, against same-construct witnesses of -1.89, -1.51 and
  -1.33 points. The Freddie Mac 2014-01 onset is the calendar backfill horizon of the September 2020
  Release 25 (60 pre-2014 vintages, one first populated month, ages 3 to 180 months, 2.8 billion
  loan-months). Population history alone misdates events in two of four registers, the two
  backfilled ones. Sup-F permutation degeneracy: r = 1.000000 in the three step-from-zero series,
  0.65 in the mortgage series. A well-powered forecasting null: DM statistic 1.19, minimum
  detectable effect 14.78 per cent at 80 per cent power. HMDA carries at least 68 new names under
  rule N-c. The Dutch undocumented-movement set is empty. The union series is flat, -1.51 points,
  while failing same-construct validation, rel_med 0.305, worst month 2021-08.
- **What changed.** Full manuscript written from the certified claim set, replacing an earlier
  version whose silent-birth, retirement-completeness, union-repair and mechanised-lifecycle claims
  failed adjudication; those are withdrawn and listed in section 6 rather than restated.
- **What remains open.**
  - Envelope and subspace checks SKIP by design; no `ENVELOPE-CHECK.md` exists. Building one would
    mean re-running the pipeline over a derived product space via `candidate_space.py`, not
    commissioned here.
  - The day of the EPC go-live, 8 December 2014, has no retrieved primary release document; the
    manuscript says so plainly and uses month precision, which the register itself certifies.
  - The Freddie Mac Release Notes host blocks plain fetches, so that citation carries document
    identity and parse-verification dates, not a verbatim quote, stated in the manuscript.
  - `figures/fig_forecasting_demo.png`, superseded and unreferenced, is left in place as a dated
    artefact.
  - The break-coincidence census rate for RQ2 remains uncomputed and unclaimed.
- **Journal target.** Journal of Official Statistics, alternative Data and Policy. Confirmed against
  the workspace cover letter.

### UK-33, UK33-eu-supplier-failures

- **Verdict.** Ready. Gate green. Moved to `1 To submit`.
- **Gate.** `submission_gate.py` exit 0: all eight checks PASS, 0 skipped (envelope harvested six
  extremes with winning cells; withdrawal sweep found 0 live survivors, 10 marker-exempt, 166
  audit-trail; docx invariants and style clean). No `GATE-EXCEPTIONS.md` needed.
- **Key finding.** Written to the certified claim set as a measurement note. A 191-event,
  seven-jurisdiction registry published with its measured recall of 0.60 against the European
  Commission's tally (misses named), plus three certified warnings. The supplier-population
  denominator dominates the cross-regime ordering (s_P 0.6766, tau -0.6000 against -0.0667 for
  rigidity exposure). Exposure is nested in the three-level hand-coded lag code, tau-b 0.8563, the
  maximum attainable, so the permutation p-floor is 0.0167 rather than the 0.00139 six distinct
  values would give. The most favourable of 368 admissible specifications reaches only 0.5774, a
  64-cell degenerate tie, or 0.4667 on the eight non-degenerate cells, below the 0.600 the design
  requires; the sign splits 50.5 against 49.5 per cent across specifications. Limitations name every
  overturned, withdrawn and untested claim.
- **What changed.** Full manuscript written from the certified claim set as a measurement note
  rather than a cross-regime comparison paper.
- **What remains open.**
  - Live re-capture of the ERU, VREG and Legifrance Wayback sources is a standing obligation,
    documented in manuscript section 2.1.
  - `response-to-reviewers.md` was not written; no referee reports exist yet for this fresh
    submission.
  - `references/VERIFICATION.md` documents the v1 numbering; all 30 reused entries were
    individually verified there, but a re-verification pass against the new numbered order would be
    tidy.
  - Recall work order names the still-missing suppliers: Anode Energie, EnergyXS, A-Plus Energie and
    Energiemaatschappij are absent, and the German named list is still 13 of 38 press-grade.
  - A permission-blocked `rm` of stale sync duplicates means `attacks/` still holds "V2-RUN 2.md"
    and "ATTACK-REGISTER-V2 2.md" (an audit directory, so this passes by rule) and superseded files
    live under `attacks/superseded/` rather than being deleted.
- **Journal target.** Utilities Policy. Confirmed against the workspace cover letter.

## Housekeeping found while filing batch 4

The `2 To revise` tracking copies for UK-26 and UK-29 were dated 23 July against workspace sources
dated 12 August, more than a fortnight stale, the same known and accepted pattern flagged in batches
1, 2 and 3: each paper's own workspace is the source of truth, and fresh files were copied across
rather than the stale tracking copies. UK-33 and UK-39 carried no prior tracking copy beyond a
README, since neither had a manuscript before this batch; nothing was stale there so much as absent.

The top-level `1 To submit/README.md` and `2 To revise/README.md` index pages are now ten papers
further behind than when batch 2 first flagged them (UK-15, UK-17, UK-18, UK-19, UK-20 and UK-22
from batch 3, plus UK-26, UK-29, UK-33 and UK-39 from this batch). Still not fixed here, for the
same reason recorded in batches 2 and 3.

## Folder moves made this batch

Moved from `2 To revise` to `1 To submit`, each with its docx, cover letter and visual abstract
copied fresh from the workspace, plus a freshly written README index card:

- UK-26 (`UK26.docx`), source `05-paper-workspaces/UK26-payment-practices/`
- UK-29 (`UK29.docx`), source `05-paper-workspaces/UK29-complaints-lender-exit/`
- UK-39 (`UK39.docx`), source `05-paper-workspaces/UK39-field-birthdays/`
- UK-33 (`UK33.docx`), source `05-paper-workspaces/UK33-eu-supplier-failures/`

UK-26 and UK-39 also carry a `response-to-reviewers.md`, copied fresh. UK-29 carries both a
`response-to-reviewers.md` and its cover letter. UK-33 carries a `cover-letter.md` but no
`response-to-reviewers.md`, because no referee reports exist yet for this fresh submission, noted
above rather than fabricated.

All four papers processed this batch moved; none was held. This closes the batch's mixed pair: the
last two "manuscript exists, needs changes" papers (UK-26, UK-29) and the first two "claim set
certified, no manuscript yet" papers to reach a gated manuscript (UK-39, UK-33).

`06-papers-by-status/STATUS.md` counts updated to match: `1 To submit` from 17 to 21 papers, `2 To
revise` from 10 to 6 papers plus the thesis. Total across all four folders is unchanged at 47, since
this batch only moves papers between two of them.

## Batch 5 of 6, 13 August 2026

Papers: UK-39 (repair revisit; already moved to `1 To submit` in batch 4), UK-35, UK-36, UK-38. Four
repair agents ran in parallel outside this record-keeper pass; this entry is the independent
verification of their reports, run against the actual gate rather than the reports' own claims, per
this session's own governing instruction. Every TOTAL line below is a live re-run, not a copy of an
agent's stated result. All four agree with their reports exactly: no repair agent's claimed gate
result was found to overstate what the gate actually returns.

UK-35, UK-36 and UK-38 are three of the six "claim set certified, no manuscript yet" papers untouched
at the close of batch 4; this is their first manuscript, docx and gate pass, following the same
certified-claim-set-to-manuscript path UK-39 and UK-33 opened in batch 4. UK-39 is different in kind:
it already had a gated manuscript and was already sitting in `1 To submit`, and this pass repaired two
things a prior pass had left short rather than writing anything from scratch. Both are recorded below
because both bear on whether UK-39 belongs where it currently sits.

### UK-39, UK39-field-birthdays (repair revisit)

- **Verdict.** Ready, and correctly already in `1 To submit` (moved batch 4). Its own tracking copy
  was stale, however: `UK39.docx` and `response-to-reviewers.md` in `1 To submit/UK-39/` predated this
  pass's edits (md5 mismatch against the workspace on both), while `cover-letter.md` and
  `visual_abstract.png` were already byte-identical. Both stale files refreshed by copy from the
  workspace this pass; `README.md` rewritten to match, see housekeeping below.
- **Gate, verified independently.** `python3 05-paper-workspaces/_shared-tools/submission_gate.py
  05-paper-workspaces/UK39-field-birthdays` run directly, live output:
  `TOTAL        PASS        0  0 check(s) failed, 0 skipped, 8 passed`. This is the material change
  from UK-39's batch 4 state: envelope and subspace previously SKIPPED by design (no
  `ENVELOPE-CHECK.md` existed); both now RUN and PASS. The gate's own `VERIFIED EXCEPTIONS` block
  lists two, both against the string "59 fields born" surviving in `results/v2_results.json` at lines
  112 and 253, both pre-existing entries in `attacks/GATE-EXCEPTIONS.md` unrelated to this pass's own
  work, re-checked and neither stale.
- **Key finding, the envelope this pass built.** Headline is A1's manufactured shift D1 and its
  registered gap G = |D1 field| − |D1 witness|. Space derived from `a01.py`, `a03.py`, `lib.py`,
  `prep_epc.py`: D_register x D_measure x D_split x D_half (162 runtime-derived levels), 3,888
  product, 2,592 admissible, all 2,592 evaluated, coverage 1.000.

  | statistic | extreme | value | winning cell |
  |---|---|---:|---|
  | D1 | min | 67.9561 pp | D_register=certificate, D_measure=mains_gas_flag_Y_by_month, D_split=documented, D_half=89 |
  | D1 | max | 99.6387 pp | D_register=dutch, D_measure=populated_by_month, D_split=documented, D_half=66 |
  | G | min | 62.7885 pp | D_register=certificate, D_measure=mains_gas_flag_Y_by_month, D_split=documented, D_half=89 |
  | G | max | 98.0643 pp | D_register=dutch, D_measure=populated_by_month, D_split=documented, D_half=65 |

  A1's SURVIVES band holds at 2,592 of 2,592 cells (largest witness movement anywhere 5.1676 pp
  against a 20 pp overturn threshold); the three published cells reproduce exactly (71.2102 / 97.8606
  / 99.3376 pp; G 69.3187 / 96.3473 / 98.0064 pp). The one-at-a-time star through A1's base cell
  touches 166 cells (6.40 per cent) and contains both minima but neither maximum, understating them by
  15.2469 pp (D1) and 15.564 pp (G). Both extremes now print in the manuscript with their winning
  cells: a paragraph at the end of Section 3.1, an abstract clause, and a Section 6.4 pointer.
- **What changed, dates.** The MHCLG change log was re-fetched directly; its Publishing changes
  section carries exactly three dated entries (UPRNs added November 2021; EPC data migrated to a new
  register September 2020; certificate numbers added March 2026). November 2021 is confirmed against
  the primary source; nothing falls in November 2020. Withdrawn as unsourced: the claim that a
  November 2020 error conflated the UPRN addition with assessors populating UPRNs from AddressBase in
  September 2020. No retrievable source existed anywhere in the workspace for that sentence; it is
  removed from MANUSCRIPT.md Section 2.2, `response-to-reviewers.md`, `SPEC.md`, `STAGE0.md` and
  RESULTS.md, replaced by the change log's own September 2020 entry quoted verbatim plus a plain
  statement that no account of how the error arose can be sourced. Separately, the certificate
  register's go-live date is now stated at month precision only (December 2014): no primary release
  document dates the go-live to a day or, it turns out, even reliably to a month: Section 2.2, the
  Table 1 caption, Section 6.2 and RESULTS.md all now say so and name the two secondary sources the
  month rests on.
- **What remains open, deliberately.** The AddressBase attribution survives in two v1 artefacts,
  `code/07_attack_chronology.py:140` and `results/schema_chronology.json:111` (frozen record of a
  chronology the adjudication already withdrew as a citable appendix). This pass added the pattern to
  `attacks/WITHDRAWN.txt`, watched it fire on exactly those two files, and reverted the addition: what
  is established is that the statement cannot be sourced, not that it is false, and listing it as
  withdrawn would assert more than the evidence supports. If a repo-wide sweep is wanted regardless,
  the pattern is `populating UPRNs from AddressBase` and the two files above are what it will hit.
- **Journal target.** Journal of Official Statistics (alternative: Data and Policy). Confirmed against
  the workspace cover letter, unchanged from batch 4.

### UK-35, UK35-epc-test-retest

- **Verdict.** Ready. Gate green. Moved to `1 To submit` (from a placeholder-README-only folder; see
  housekeeping).
- **Gate, verified independently.** Live run: `TOTAL        PASS        0  0 check(s) failed, 0
  skipped, 8 passed`. No `GATE-EXCEPTIONS.md` exists for this paper and none was needed.
- **Journal.** Energy Policy, not Energy and Buildings. `03-journals/SUBMISSION-FACTS.md` gives Energy
  Policy JIF 9.3, no submission fee, hybrid, 78 days to decision; Energy and Buildings is faster (46
  days) but its stated subject areas are engineering-leaning and, after the cuts below, this paper has
  no building-physics content left. Energy Policy also published both nearest priors (Hardy and Glew
  2019; Semple and Jenkins 2020) and Yuan and Choudhary 2023. No abstract word cap is recorded for
  either journal, so none is asserted; the abstract was cut from 512 to 221 words on the Elsevier
  norm, and the gate confirms the .md and .docx counts agree.
- **Key finding, the envelope.** Statistic: the stock-basis same-dwelling band-disagreement rate.
  `candidate_space.for_loop_levels` refused all four factorial loops in both audited sources (runtime
  boolean-mask tuple elements), so levels enter via `data_derived` calling the paper's own AST
  extractor; ten constructs dismissed by key with written reasons. Base cell reproduces the pipeline
  exactly (31.4699 and 17.4123 per cent).

  | register | cells | true min | winning cell | true max | winning cell |
  |---|---:|---:|---|---:|---|
  | England and Wales | 240 | 22.3966% | `interval_1_90d; fabric_strict; rental_second_cert_only; reweight_band` (n 24,983, Kish 18,463) | 63.4738% | `interval_366_730d; no_characteristics_match; marketed_sale_second_cert_only; unweighted` (n 73,936) |
  | France | 270 | 12.1637% | `interval_1_90d; characteristics_plus_same_version; appartement_only; unweighted` (n 70,760) | 63.4006% | `interval_366_730d; no_characteristics_match; maison_only; unweighted` (n 18,085) |

  The one-at-a-time star reaches 13 of 240 and 14 of 270 cells and misses both ends in both registers
  (running 24.0544 to 50.5849 and 13.9905 to 37.4706). The published "least favourable defensible cut"
  (25.60 and 15.06) sat 3.20 and 2.90 points above the true minima. All 240 E&W cells and 196 of 270
  French cells clear the pipeline's own floors, so the floors bind on nothing.
- **What changed, withdrawn.** 28 literal patterns in `attacks/WITHDRAWN.txt`, repository-wide sweep 0
  live hits. Five claims overturned: the Dutch instrument-release contrast and the whole Netherlands
  leg built on it (K1); the characteristics restriction as a renovation filter and any bound built on
  it (K4); the least-favourable-cut figures (K5); Scotland's structural absence of repeats (K9); the
  assessor-identifier absence claim (K12). One weakened: the method-break claim now holds in France
  only (1.1569, lo 1.1180), reported as not clearing in England and Wales (1.0233, lo 0.9918). One
  untestable and not asserted: the Dutch replay method claim (K8). Figures regenerated with confirmed
  byte changes (`9f_hero_figure.py` and `9v_visual_abstract.py`, both re-run byte-identical
  afterwards; the envelope JSON re-runs byte-identical too). Trim: 23,552 words to 8,324; ten results
  subsections to seven; two register legs and the renovation-probe apparatus removed.
- **What remains open.**
  - Three references new to this draft are unverified by the programme's reference-verification
    instrument: Newey and West 1987, Mantel and Haenszel 1959, Robins, Breslow and Greenland 1986.
    Canonical, DOIs as written, but unverified.
  - `candidate_space` limitations L1, L3, L4 all bite: two files audited, all eight dimensions
    runtime-derived, the interval window enumerated only at the five values the code names, so the
    published range is a lower bound on the true range. Stated in Appendix C and ENVELOPE-CHECK.md
    section 5.
  - A stale duplicate `attacks/ATTACK-REGISTER-V2 2.md` sits in the audit directory, identical in
    substance to the live register; left in place rather than deleted.
- **Journal target.** Energy Policy, retargeted from an earlier Nature Energy framing recorded in this
  paper's own pre-programme stage-0 scoping note (now superseded; see housekeeping). Confirmed against
  the workspace cover letter.

### UK-36, UK36-label-credit-gradient

- **Verdict.** Ready. Gate green. Moved to `1 To submit` (from a placeholder-README-only folder; see
  housekeeping).
- **Gate, verified independently.** Live run: `TOTAL        PASS        0  0 check(s) failed, 0
  skipped, 8 passed`. No `GATE-EXCEPTIONS.md` needed.
- **Journal.** Energy Policy, confirmed against `03-journals/SUBMISSION-FACTS.md`: Elsevier, JIF 9.3
  (JCR 2025), CiteScore 19.3, hybrid, no submission fee, 30 days to first decision. Energy Economics
  has the higher JIF (13.5) but charges a USD 100 non-refundable submission fee, and the repaired
  paper is a bound plus a reporting discipline about a priced instrument rather than a "gradient
  replicates" result, so the fee is no longer worth paying for the marginal JIF. Energy Policy was
  already the agreed second rung.
- **Key finding, the envelope.** `candidate_space.py` parsed `07_g2_attack.py` and
  `11_nl_g2_leg.py`; five dimensions (jurisdiction 4, rung 7, window/subset 6, conditioner 9, base
  control 2) = 3,024 combinations, 194 admissible under eight closed-vocabulary exclusion rules, 189
  computable. The tool refused eleven unclaimed varying constructs before it would build; each
  refusal resolved in writing in `_envelope.json`. Reproduction check passes exactly (1.1140 / 1.1176
  / 1.0519 / 1.1068 against published 1.114 / 1.118 / 1.052 / 1.107).

  - **MIN 0.5994** at `D_country=scotland | D_rung=A1s_within_gas_expo | D_cut=ew_2022plus_S3 |
    D_conditioner=(mean_rank_pct,) | D_base=()` (95% 0.3950–0.9097, 90 area-years, 30 councils).
  - **MAX 1.5718** at `D_country=ew | D_rung=A1s_within_gas_expo | D_cut=ew_pre2022_S3 |
    D_conditioner=(depriv_pctile,) | D_base=()` (95% 1.4499–1.7039, 2,177 authority-years).

  The one-at-a-time star through the paper's own base cell reaches 24 of 194 admissible cells (11 of
  189 evaluated, 5.8 per cent) and would have published 0.9494 to 1.4805; both true extremes lie
  outside it, the minimum by 0.3500 and the maximum by 0.0912. Per jurisdiction: E&W [0.9014, 1.5718]
  with the interval above one in 28 of 63 cells; Scotland [0.5994, 1.2036], 0 of 47; France [0.9982,
  1.0764], 8 of 39; Netherlands [0.8910, 1.3112], 0 of 40. Each of the four hand-chosen
  "least-favourable cuts" sat above its own jurisdiction's true minimum, by 0.1221, 0.0750, 0.0491 and
  0.0503: four of four.
- **What changed, withdrawn.** 21 patterns in `attacks/WITHDRAWN.txt`: the least-favourable-cut device
  outright; every pooled and heterogeneity figure; the "replicates in one jurisdiction of four" count;
  the audited Irish absence (CSO HSQ13 and Local Authority Loan Arrears exist and were found); the
  fuel-specific attribution (kept the movement, dropped the attribution); the dose-response reading;
  the crisis-acts-on-the-gradient framing; the Dutch "agrees with the null"; the Scottish positive
  control; the "not a portable physical fact" interpretation; the 99.9977 gemeente-vintage
  near-identity. Sweep: 0 live survivors, 9 marker-exempt, 46 audit-trail hits. A repository-wide arm
  over 2,063 files outside the workspace found one survivor and closed it.
- **What remains open.**
  - One file outside this workspace was edited: `05-paper-workspaces/_shared-infrastructure/docs/
    EP-ONLINE-ACCESS.md` carried the withdrawn 99.9977 audit; annotated in place with the withdrawal
    and reason, not deleted. Flagged here in case the lead author would rather it stayed as written.
  - The envelope is a lower bound: only two analysis scripts are audited (L1), the Scottish
    known-fuel denominator, French implied-dossier construction and E&W register aggregation are
    conventions it cannot see, and the 100-certificate gas floor is a continuous parameter fixed at
    one named value (L4). Three of five dimensions are runtime-derived (L3). Printed in
    `code/v2/envelope.log` and restated in the manuscript's Limits.
  - Nine of the 21 withdrawn patterns are generic device vocabulary other papers use for their own
    claims; the repository-wide sweep ran only the twelve UK-36-specific patterns, a judgement stated
    in `ENVELOPE-CHECK.md` section 1 rather than hidden.
  - `results/attack.json` and `results/nl_g2_leg.json` still carry unused `pooled` objects as machine
    output; no withdrawn pattern fires on them and they were not hand-edited.
- **Journal target.** Energy Policy, retargeted from an earlier Nature Energy framing recorded in this
  paper's own pre-programme stage-0 scoping note (now superseded; see housekeeping). Confirmed against
  the workspace cover letter.

### UK-38, UK38-esrb-warnings-backtest

- **Verdict.** Ready. Gate green. Moved to `1 To submit` (from a placeholder-README-only folder; see
  housekeeping).
- **Gate, verified independently.** Live run: `TOTAL        PASS        0  0 check(s) failed, 0
  skipped, 8 passed`. No `GATE-EXCEPTIONS.md` needed.
- **Journal.** Journal of Financial Stability, confirmed against `03-journals/SUBMISSION-FACTS.md`:
  Elsevier, JIF 4.1 (JCR 2025), CiteScore 7.3, Q1 Finance SJR, 8 days to first decision, no submission
  fee found (high confidence). No abstract word cap listed for this journal, so none is asserted in
  either letter.
- **Key finding, the envelope.** Statistic: the warned coefficient on the change in the EBA IRB
  residential defaulted share. Four dimensions derived by AST from `02_panel.py`, `04_attack.py`,
  `03_headline.py`, `g2_common.py`: conditioner subset (176), base quarter (8), end quarter (22),
  reporting-bank floor (4). Product 123,904; admissible 39,704 after five exclusions; 23,744
  computable. A one-at-a-time star reaches 207 cells, 0.52 per cent.
  - **min −0.9235 pp** (se 0.3238, n 23, perm p 0.01057) at conditioners `eba_pre_share_pct, d_pre_pp,
    silc_2021`, base 2020Q2, end 2022Q2, bank floor 2.
  - **max +5.0839 pp** (se 2.6294, n 24, perm p 0.01602) at conditioner `hh_debt_gdp_2021` alone, base
    2020Q2, end 2022Q4, bank floor 2.
  - Published-window sub-space (247 cells): −0.5962 (p 0.04294) to +1.5519 (p 0.00524). Both-attacks
    sub-space (3,456 cells): −0.6938 to +1.0937. Rank scale, a separate space in different units:
    −3.2744 to +13.8344. Base cell reproduces the pipeline exactly (−0.0200, se 0.2076, p 0.92427), as
    does the unconditional cell (+1.0038, 0.4312, 0.02195).

  The window, horizon and pre-window were module-level literals (`P0, P1, PPRE` in `02_panel.py:59`)
  that no robustness cut in the paper ever varied; they are now three of the four dimensions above,
  plus the thin-cell exclusion as the fourth. Holding the window fixed and sweeping only what the
  paper swept already gives [−0.5962, +1.5519] against an old published [−0.236, +0.278]. The +5.08
  corner is Greece's −28.13 pp legacy wind-down entering unconditioned at bank floor 2.
- **What changed, withdrawn.** 17 strings in `attacks/WITHDRAWN.txt`, sweep clean. Killed: the
  MDE-as-informativeness construction and the 2.802 identity, "the null is informative", the rank
  residual "flagged, not claimed", the self-defeating-prophecy arm, the intensity design, the binary
  contingency arm, all first-ness claims, the Berger transfer as a general proposition, the
  Rose-Spiegel power comparison, the vintage assertion. The conditioned null is gone: its attack was
  inadmissible and the envelope shows the coefficient is not identified. C2, C3, C5, C7 reported as
  untestable with the computation that explains each; C8 dropped. What is certified and reported: the
  register is exact (A1 survives); the unconditional contrast is +0.895 pp on a constant-composition
  bank panel, p 0.00908, with the arrears system at +0.579, p 0.10179 (A4 survives); the design
  recovers 0.58 pp at 81.5 per cent power, size 0.072 (A6 survives). `figures/visual_abstract.png`
  regenerated from `results/envelope.json`, panel D marked withdrawn.
- **What remains open.**
  - No scipy or matplotlib on any interpreter available to this pass; every pipeline number is read
    from frozen JSONs, and the envelope was written numpy-only, calling the pipeline's own
    `derived_indicator_set` and `subsets_upto` through a scipy stub, so the conditioner space is
    genuinely the pipeline's own rather than a copy. Nothing was pip installed.
  - Three new references are unverified: Leamer 1983, Simonsohn/Simmons/Nelson 2020, Holm 1979.
    Recorded as pending in an addendum to `references/VERIFICATION.md`.
  - Frozen transcripts and v2 machine output moved to a new `audit/` directory (`g2_run.log`,
    `stage0_run.log`, `v2_results*.json`, `v2_parts/`, the two withdrawal-sweep scripts). They carry
    the withdrawn language as it was computed and are audit trail, not live claims; nothing in them
    was edited, and `audit/README.md` says so.
  - Finder duplicates (`code/v2/a*_*" 2".py`, `attacks/*" 2".md`) are byte-identical copies, re-synced
    to their originals rather than deleted; still repo litter.
- **Journal target.** Journal of Financial Stability. Confirmed against the workspace cover letter,
  matching this paper's original stage-0 primary target.

## Housekeeping found while filing batch 5

**UK-39's tracking copy had gone stale within this same session.** `1 To submit/UK-39/UK39.docx` and
`response-to-reviewers.md` predated the repair agent's edits (md5 differs from the workspace on both;
`UK39.docx` was 38,947 bytes in the tracking copy against 40,254 in the workspace). `cover-letter.md`
and `visual_abstract.png` were already identical (confirmed by md5, not just size) and left alone.
Both stale files refreshed by copy from the workspace; this is the same pattern flagged in every prior
batch's housekeeping note, now caught within a single session rather than across sessions.

**UK-35, UK-36 and UK-38's `2 To revise` entries held nothing but a placeholder README each**,
1,830 to 2,278 bytes, dated 23 July, written when these three were still Stage-0 scoping notes: UK-35
under the working title "The Unstable Label" for Nature Energy, UK-36 as "The Gradient, Replicated"
also for Nature Energy, UK-38 as a narrower "Backtesting the ESRB's residential real estate warnings"
also for Journal of Financial Stability's ladder but a different subtitle. None carried a docx, cover
letter, or manuscript; nothing was stale so much as absent, the same situation UK-39 and UK-33 were in
before batch 4. Fresh README index cards written from each paper's now-certified manuscript rather
than patched.

**Seven of the twenty pre-existing `1 To submit` tracking-copy READMEs were spot-checked against their
workspace's live cover letter rather than assumed correct, on the strength of the "how to read a batch
entry" warning already in this file that the tracking copy is not always current.** Five (UK-M1, UK-M3,
UK-M4, UK-16, UK-8) turned out to already carry a correcting postscript from an earlier batch's own
record keeper, dated and appended below a rule rather than edited in place; those were left exactly as
found; their corrected values are the ones used in this entry and would be the ones used in any future
index rebuild. Two (UK-17, UK-15) had never been corrected at all: UK-17's tracking README still names
the Journal of Banking and Finance ladder rather than Fiscal Studies, and UK-15's still names Ecological
Economics rather than Energy Policy. Both now carry the same dated postscript convention the other five
already had. UK-15's error was not confined to the tracking copy: this file's own batch 3 entry for
UK-15 (compiled from the commit record, sourced there to "the workspace README card" rather than the
cover letter directly) carried the same wrong journal, and now carries an inline correction alongside
it rather than a silent edit. The other seventeen pre-existing papers' tracking-copy journals were not
individually re-checked against their cover letters this pass; this is a sample, not a full audit, and
is reported as one.

**The top-level `1 To submit/README.md` and `2 To revise/README.md` index pages were four papers more
stale than batch 4 left them** (batch 4 itself had left them ten papers behind batches 2 and 3's own
flags, "not fixed here, for the same reason recorded in batches 2 and 3"). This time they are rebuilt
in full rather than flagged again: `1 To submit/README.md` now carries all 24 papers with a
cover-letter-verified journal column (noting the two, UK-18 and UK-20, whose workspaces carry no
cover-letter.md at all, a pre-existing gap this pass did not fill), and `2 To revise/README.md` now
describes only the three papers actually left in it. Detail in "Folder moves made this batch" below
and reflected directly in both rebuilt files.

**UK-18 and UK-20 have no `cover-letter.md` in their workspaces**, discovered while spot-checking
journal targets for the master index rebuild above. Both moved to `1 To submit` in batch 3 on the
strength of a "workspace README card" reading rather than a cover letter, which is presumably why
batch 3's own record (compiled from the commit record, not a live pass) used that weaker source for
exactly these two papers rather than flagging the gap. Their tracking-copy READMEs carry no
cover-letter.md either. Not fixed here: writing a cover letter means naming an editor and a specific
appeal to that journal's readership, which is authorship, not record-keeping.

## Folder moves made this batch

Moved from `2 To revise` to `1 To submit` by `mv`, each populated fresh from the workspace afterwards
(`cp`, not `mv`, for the docx, cover letter, response-to-reviewers and visual abstract, since the
`2 To revise` source held none of these) and given a freshly written README index card:

- UK-35 (`UK35.docx`, `cover-letter.md`, `response-to-reviewers.md`, `visual_abstract.png`), source
  `05-paper-workspaces/UK35-epc-test-retest/`. Its workspace also carries a
  `response-to-reviewers-round1.md`, explicitly headed "SUPERSEDED, HISTORICAL RECORD ONLY" in its own
  first line; left in the workspace and not copied here, since only the live letter belongs in a
  copies-only folder.
- UK-36 (`UK36.docx`, `cover-letter.md`, `response-to-reviewers.md`, `visual_abstract.png`), source
  `05-paper-workspaces/UK36-label-credit-gradient/`.
- UK-38 (`UK38.docx`, `cover-letter.md`, `response-to-reviewers.md`, `visual_abstract.png`), source
  `05-paper-workspaces/UK38-esrb-warnings-backtest/`.

UK-39 was not moved (already in `1 To submit` since batch 4) but had its tracking copy refreshed in
place: fresh `UK39.docx` and `response-to-reviewers.md` copied over the stale versions, `README.md`
rewritten to state the envelope and subspace checks now RUN rather than SKIP.

All four papers processed this batch are now correctly placed. None was held short of `1 To submit`
on the gate's own evidence; none was moved on an agent's claim without a live gate re-run confirming
it first.

`06-papers-by-status/STATUS.md` counts updated to match: `1 To submit` from 21 to 24 papers, `2 To
revise` from 6 to 3 papers plus the thesis. Total across all four folders unchanged at 47.

## Running tally, the 23 papers in `2 To revise` at the start of this programme

Batches 1 to 5 have together processed 20 of 23 papers, about 87 per cent. All 20 moved to `1 To
submit`; none is held. 3 papers have not been touched by this programme at all.

| Batch | Papers processed this batch | Moved to submit | Held, one step short | Still untouched after this batch |
|---|---|---|---|---|
| 1 of 6 (7 August 2026) | UK-M1, UK-7, UK-17, UK-8 | UK-M1, UK-7, UK-8 | UK-17 | 19 |
| 2 of 6 (8 August 2026) | UK-M2, UK-M3, UK-M4, UK-16 | UK-M2, UK-M3, UK-M4, UK-16 | none | 15 |
| 3 of 6 (12 August 2026, compiled from the commit record) | UK-15, UK-19, UK-20, UK-18, UK-22 newly processed, plus UK-17 moved out of hold | all six, including UK-17 | none | 10 |
| 4 of 6 (12 August 2026) | UK-26, UK-29, UK-39, UK-33 | all four | none | 6 |
| 5 of 6 (13 August 2026) | UK-35, UK-36, UK-38 newly processed, plus UK-39 repaired further (already moved, batch 4) | UK-35, UK-36, UK-38 | none | 3 |
| 6 | not yet run | | | to be updated by the next batch |

### Manuscript exists, needs changes (category closed as of batch 4)

The category was the "manuscript exists, needs changes" set from `2 To revise/README.md`, 18 papers
originally: UK-1a, UK-2, UK-7, UK-8, UK-11, UK-15, UK-16, UK-17, UK-18, UK-19, UK-20, UK-22, UK-26,
UK-29, UK-M1, UK-M2, UK-M3, UK-M4. Batches 1 to 4 have now moved all 18: UK-1a, UK-2 and UK-11 before
this programme began, UK-M1, UK-7 and UK-8 by batch 1, UK-M2, UK-M3, UK-M4 and UK-16 by batch 2,
UK-15, UK-19, UK-20, UK-18, UK-17 and UK-22 by batch 3, and UK-26 and UK-29 by batch 4. Nothing
remains in this category; it is retired from this table.

### Claim set certified, no manuscript yet (3 remain, of 8 originally; UK-39 and UK-33 moved by batch 4, UK-35, UK-36 and UK-38 by batch 5)

| Paper | Status after batch 5 |
|---|---|
| UK-40 | Not yet started by this programme. Workspace already carries a 466-line `MANUSCRIPT.md` draft (Journal of Financial Stability, ladder Journal of Banking and Finance then Climate Policy) and a `RESULTS.md`, further along than UK-35/36/38/39/33 were before their own first pass, but no docx, no cover letter, and no `ENVELOPE-CHECK.md` yet. |
| UK-41 | Not yet started by this programme. Workspace carries a 407-line `MANUSCRIPT.md` draft whose own status line names four pre-submission items still open in its Section 6.5, plus a `RESULTS.md`. No docx, cover letter or envelope check yet. Its own title line records a reframe: the pre-specified substantive claim was attacked first and overturned to a precise null, and the measurement arm (the seat-versus-establishment address wedge) is now the contribution. |
| UK-42 | Not yet started by this programme. Workspace carries a 377-line `MANUSCRIPT.md` marked "G3 draft" with two named pre-submission verification items open in its own Section 2, plus a `RESULTS.md`; a second end-to-end pipeline run is recorded as having reproduced all seven results files byte-identically. No docx, cover letter or envelope check yet. Its own status line records that the result does not support the journal the ladder began at (Joule) and the paper is written for Energy Policy instead. |

UK-39 and UK-33 processed and moved by batch 4; UK-35, UK-36 and UK-38 processed and moved by batch 5.
All eight papers that started this category are now through except the three above.

## Next session resume point

Batch 6 has not started. Papers: UK-40, UK-41 and UK-42, the last 3 of the original 23 and the last 3
of the "claim set certified, no manuscript yet" category. Every "manuscript exists, needs changes"
paper is through as of batch 4; every other "claim set certified" paper is through as of batch 5; no
paper anywhere in the 23 is held pending a further step. Unlike UK-35/36/38/39/33's starting state,
all three remaining papers already carry a substantial `MANUSCRIPT.md` draft and a `RESULTS.md` (see
the table above); what is missing uniformly across all three is the docx build, the cover letter, and
the envelope/subspace check, i.e. the same manuscript-to-gate path batch 5 just ran three times, not a
claim set to write from scratch. Each of the three drafts also names its own open pre-submission items
in its own text (UK-41 in Section 6.5, UK-42 in Section 2); read those before starting the repair
pass rather than rediscovering them. Batch 6 can process all three together; nothing about the
remaining set forces a split.
