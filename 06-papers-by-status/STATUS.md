# Programme status index

A by-status view over the paper workspaces at `05-paper-workspaces/`. Where this
document and a workspace disagree, the workspace wins.

Current as of 13 August 2026 (batch 6, the final batch of the structured revision programme),
reorganised around what happens next to each paper.

## The four folders

| Folder | Papers | Meaning |
|---|---|---|
| 1 To submit | 27 | Verified under protocol v2 and cleared for a portal |
| 2 To revise | 0 plus thesis | Empty of papers; the structured revision programme is complete |
| 3 Not submitting, complete | 5 | Work finished, retired, discovery documented |
| 4 Not submitting, incomplete | 15 | Never finished, blocked, parked or queued |

Forty-seven papers, plus the doctoral integrative commentary.

## What the reverification found

All eighteen papers previously recorded as submission ready were reverified to
adversarial protocol v2. **None can go to a journal unchanged.** Across them: 266
claims, 87 certified, 82 untested because the attack could not discriminate, 97
withdrawn, 164 required changes.

The failures are not arithmetic. Seventeen of the eighteen carry one shared habit:
robustness explored one dimension at a time from a chosen base cell, with the
extremes of that star published as bounds over the whole product space. Every time an
adversary derived the product space programmatically, the true extreme sat outside the
published range and in the unfavourable direction. A second signature shares its root,
thresholds registered before the cut space is derived, which is why 82 of 266 claims
have no admissible test at all. This is a property of the method, not of individual
papers.

A real data defect surfaced in the same pass. In
`_shared-infrastructure/code/gazette_pull.py`, category code 2452 (winding-up orders)
returns zero Scottish company numbers across 8,124 numbered notices while returning
64 Northern Irish ones. Scotland is 278,480 of the 5,734,779 companies on the
register. Four papers read that slice and only UK-18 noticed.

## Repair status

**Corrected in batch 6 (13 August 2026): the two sections immediately below had gone stale.**
UK-1a, UK-2 and UK-11 completed their repair passes and moved to `1 To submit` before the structured
revision programme in `00-strategy/REVISION-PROGRESS.md` began; the paragraphs below describing them
as still outstanding were left unedited after that move and are superseded. They are correctly
described as already moved in `2 To revise/README.md`'s own historical-record section. Left in place
below rather than deleted, since the reproduction claim in the second paragraph is still a true
historical fact about how UK-1a was verified.

UK-1a, UK-2 and UK-11 have been through three repair passes. ~~All adjudicated changes are
made; none is submission ready. UK-1a is one sentence away, UK-2 needs its response
letter audited line by line, and UK-11 turned out to carry two pipeline defects rather
than prose ones.~~ All three are gate-green and in `1 To submit`. Detail in `2 To revise/README.md`.

## The cheapest three

UK-1a, UK-2 and UK-11 were the least work to repair and the only three that kept their
original target journal. UK-1a is also the first paper in the whole reverification
whose independent recomputation returned no substantive discrepancy: the adjudicator
rebuilt it with its own IRLS logit and CR1 sandwich and every table reproduced to the
printed digits.

## The structured revision programme, batches 1 to 6, 7 to 13 August 2026 -- complete

A separate, later effort from the cheapest-three repair above: six batches of about four papers
each, moving through the 23 papers that were in `2 To revise` once the cheapest three had already
moved out. All six batches are now run and all 23 papers have moved to `1 To submit`; `2 To revise`
holds no papers. Batch 1 processed UK-M1, UK-7, UK-17 and UK-8, all four gate green. UK-M1, UK-7 and UK-8
moved here to `1 To submit`; UK-17 stayed in `2 To revise` on its own record's stated precondition,
an independent repair-verification pass still to run. UK-M1's within-regime placebo result was
programme-relevant beyond its own paper: it is the third of three sibling papers in the
conformal-credit family to fail this test, and the record stated plainly that UK-M2, UK-M3 and
UK-M4's own repairs should reuse the same reframe.

Batch 2 processed UK-M2, UK-M3, UK-M4 and UK-16, again all four gate green, and all four moved here
to `1 To submit`. This completes the methods quartet: UK-M1, UK-M2, UK-M3 and UK-M4 have now all
been checked against a within-regime displacement placebo, or an equivalent structural caveat for
UK-M4, and the shared finding holds across all four. An apparent regime-boundary effect on this
Freddie Mac panel is ordinary out-of-time vintage displacement that a regime shift amplifies, not a
distinct effect of the boundary itself. UK-M3 is also retargeted, to Decision Support Systems, and
UK-16 is retitled and retargeted, to the International Journal of Housing Policy, after its own
regulatory-perimeter claim did not survive a reporting-boundary check.

UK-15, UK-19, UK-20, UK-18, UK-17 and UK-22 were then processed individually rather than as one
formally batched write-up, each in its own repair commit on 12 August 2026; all six gate green and
moved here to `1 To submit`, and UK-17's own stated precondition, an independent repair-verification
pass, was met once the submission gate was built and run against it. This closes the "manuscript
exists, needs changes" category the programme started with. UK-17 is also retargeted, to the Journal
of Banking and Finance, having previously been recorded for Fiscal Studies. Recorded as batch 3 in
`00-strategy/REVISION-PROGRESS.md`, compiled from the commit record since no record-keeper pass ran
at the time.

Batch 4 processed UK-26 and UK-29, the last two "manuscript exists" papers, plus UK-39 and UK-33,
the first two of the eight "claim set certified, no manuscript yet" papers to have a manuscript
written and gated. All four gate green and moved here to `1 To submit`. Twenty-one of the
programme's 23 papers were through at that point; six remained untouched, all from the "claim set
certified, no manuscript yet" category.

Batch 5 (13 August 2026) processed three of those six, UK-35, UK-36 and UK-38, each written to a
manuscript and gated for the first time, plus a repair revisit to UK-39: its envelope and subspace
checks had SKIPPED by design since batch 4 (no `ENVELOPE-CHECK.md` existed yet); this pass built
one, and both checks now RUN and PASS, 4 extremes harvested with winning cells. All four gate lines
were re-run live rather than taken from the repair agents' own reports, per this record keeper's
standing instruction to verify rather than trust; all four agreed with their reports exactly. UK-35,
UK-36 and UK-38 moved here to `1 To submit`; UK-39 was already here from batch 4 and stayed, with its
tracking copy (docx, response-to-reviewers) refreshed, since it had gone stale within the same
session that produced it. Twenty of the programme's 23 papers were through at that point; three
remained untouched: UK-40, UK-41 and UK-42, all three already carrying a substantial manuscript draft
and a `RESULTS.md` in their own workspace, missing only the docx build, cover letter and envelope
check that batch 5 had just run three times.

Batch 6 (13 August 2026), the sixth and final batch, processed exactly those three: UK-40, UK-41 and
UK-42, each on the same manuscript-to-gate path batch 5 used for UK-35, UK-36 and UK-38. All three
came back gate green (8 of 8, 0 findings, 0 skipped), independently re-verified live by this record
keeper rather than taken from the repair agents' own reports, and all three agreed with their reports
exactly. All three moved to `1 To submit`. This closes the structured revision programme: all 23
papers that were sitting in `2 To revise` on 7 August 2026 have now moved out, `2 To revise` holds no
papers, and the folder's programme-level README has been rewritten to record that rather than describe
papers no longer there. Filing batch 6 also surfaced a defect in an already-cleared paper's envelope
check (UK-22: a dead branch in `D_thin`'s comparison means the published minimum of 4.1676 is not the
true minimum, which is 1.8905) - found, confirmed independently, and left unrepaired, since UK-22 is
outside this batch's scope; the correction is the lead author's decision. Full detail, including the
closing summary for the whole six-batch programme, in `00-strategy/REVISION-PROGRESS.md`.

While rebuilding this folder's own index (`1 To submit/README.md`, last accurate at four papers),
seven of the twenty pre-existing tracking-copy READMEs were spot-checked against their workspace's
live cover letter. Five already carried a correcting postscript from an earlier batch; two (UK-15,
UK-17) had never been corrected and named the wrong journal outright (Ecological Economics instead
of Energy Policy; Journal of Banking and Finance instead of Fiscal Studies). Both now carry the same
postscript convention. This was a seven-paper sample, not a full audit of all 24; detail in
`00-strategy/REVISION-PROGRESS.md`'s batch 5 housekeeping note.

## The number that matters

Forty-seven papers, 27 finished manuscripts, **27 cleared for submission, and
zero submitted.** Exeter's PhD by Publication requires published works. Review cycles
run six to eighteen months before a first decision. The structured revision programme that ran
7 to 13 August 2026 is complete: every paper it started with has moved, none is held.

## Governing documents

- `00-strategy/REVISION-PROGRESS.md`, the batch-by-batch record of the six-batch structured
  revision programme, updated after every batch
- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, the four roles and the two-sided control requirement
- `00-strategy/V1-REVERIFY-BATCH-A.md` and `V1-REVERIFY-BATCH-B.md`, the eighteen reverifications
- `00-strategy/WAVE3-V2-OUTCOME.md`, the nine wave-3 adjudications
- `03-journals/SUBMISSION-FACTS.md`, verified fees, impact factors and portal links
- `00-strategy/WAVE3-VERIFICATION-FINDING.md`, the original nine-of-nine failure
