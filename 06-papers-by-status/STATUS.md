# Programme status index

A by-status view over the paper workspaces at `05-paper-workspaces/`. Where this
document and a workspace disagree, the workspace wins.

Current as of 8 August 2026, reorganised around what happens next to each paper.

## The four folders

| Folder | Papers | Meaning |
|---|---|---|
| 1 To submit | 11 | Verified under protocol v2 and cleared for a portal |
| 2 To revise | 16 plus thesis | Real certified findings, cannot go as written |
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

UK-1a, UK-2 and UK-11 have been through three repair passes. All adjudicated changes are
made; none is submission ready. UK-1a is one sentence away, UK-2 needs its response
letter audited line by line, and UK-11 turned out to carry two pipeline defects rather
than prose ones. Detail in `2 To revise/README.md`.

## The cheapest three

UK-1a, UK-2 and UK-11 are the least work to repair and the only three that keep their
original target journal. UK-1a is also the first paper in the whole reverification
whose independent recomputation returned no substantive discrepancy: the adjudicator
rebuilt it with its own IRLS logit and CR1 sandwich and every table reproduced to the
printed digits.

## The structured revision programme, batches 1 and 2, 7 to 8 August 2026

A separate, later effort from the cheapest-three repair above: six batches of about four papers
each, moving through the 23 papers that were in `2 To revise` once the cheapest three had already
moved out. Batch 1 processed UK-M1, UK-7, UK-17 and UK-8, all four gate green. UK-M1, UK-7 and UK-8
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
regulatory-perimeter claim did not survive a reporting-boundary check. Eight of the programme's 23
papers are now through; 15 remain untouched. Full detail in `00-strategy/REVISION-PROGRESS.md`, now
the running record for this programme and worth reading before starting batch 3.

## The number that matters

Forty-seven papers, nineteen finished manuscripts, **eleven cleared for submission, and
zero submitted.** Exeter's PhD by Publication requires published works. Review cycles
run six to eighteen months before a first decision.

## Governing documents

- `00-strategy/REVISION-PROGRESS.md`, the batch-by-batch record of the six-batch structured
  revision programme, updated after every batch
- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, the four roles and the two-sided control requirement
- `00-strategy/V1-REVERIFY-BATCH-A.md` and `V1-REVERIFY-BATCH-B.md`, the eighteen reverifications
- `00-strategy/WAVE3-V2-OUTCOME.md`, the nine wave-3 adjudications
- `03-journals/SUBMISSION-FACTS.md`, verified fees, impact factors and portal links
- `00-strategy/WAVE3-VERIFICATION-FINDING.md`, the original nine-of-nine failure
