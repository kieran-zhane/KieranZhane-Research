# Programme status index

A by-status view over the paper workspaces at `05-paper-workspaces/`. It copies
finished deliverables and adds pointers; it moves no pipeline and duplicates no
analysis. Where this document and a workspace disagree, the workspace wins.

Current as of 6 August 2026. This replaces the 23 July version, which sorted papers
into Completed, Discontinued and Active Development. That split no longer carries
the distinction that matters most.

## Why the folders changed

The old structure asked whether a paper was finished. The useful question now is
whether its claims were verified, and to which standard.

In late July all ten wave-3 papers were verified independently and all ten failed.
Across them, thirty-nine attacks were found to be structurally incapable of
producing a result that contradicted the claim they were said to test. Every one had
been pre-specified. Pre-specification was never the binding constraint; the defect
was that a single process owned both a result and the attack on it.
`00-strategy/ADVERSARIAL-PROTOCOL-V2.md` is the fix: it separates four roles and
requires that every attack be shown capable of failing before its result is
admitted.

That finding does not distinguish a paper verified to the current standard from one
that has not been, and the old folder names hid the difference. These do not.

## The six tiers

| Tier | Papers | What it means |
|---|---|---|
| 1 Submission Ready, v2 certified | 1 | Verified to the current standard, end to end |
| 2 Submission Ready, v1 not reverified | 18 plus thesis | Passed the old gates; not known to be wrong, not verified to v2 |
| 3 Claim Set Certified, manuscript pending | 6 | v2 certified claims, no manuscript written yet |
| 4 Salvage Pending | 2 | Real certified findings, no publishable whole |
| 5 Discontinued | 5 | Retired, each with its discovery documented |
| 6 Blocked, Parked or Queued | 15 | Not in development and not close |

Forty-seven papers in total, plus the doctoral integrative commentary.

## Tier 1. Submission ready, v2 certified

**UK-37**, a measurement paper for the Statistical Journal of the IAOS. It reports
that a published FCA and Bank of England table carries a regulated against
non-regulated compression contrast of 5.6965 that cannot be read as it appears, the
binding constraint being dispersion at 280.05 against an allowance of 18.13 rather
than thin counts. It reaches no conclusion about conduct regulation in either
direction and says so in the introduction.

It arrived here by losing a four-jurisdiction comparison, an interpretive reading, a
second application, and a panel generalisation that turned out to point the opposite
way from the thesis it was supporting. Two items remain before submission: four
publisher sources named in text without citations, and nine references with no
observed DOI.

## Tier 2. Submission ready under v1, not reverified

UK-1a, UK-2, UK-7, UK-8, UK-11, UK-15, UK-16, UK-17, UK-18, UK-19, UK-20, UK-22,
UK-26, UK-29, UK-M1, UK-M2, UK-M3, UK-M4, plus INTEGRATIVE-THESIS.docx.

All eighteen are complete, red-teamed and delivered as journal-formatted .docx.
None is known to be wrong. None has been verified to v2, and the wave-3 finding is
why that matters. UK-15, UK-17, UK-19 and UK-22 carry a further caveat: they never
had an independent red team at all.

Two are worth a second look on their merits rather than on process. UK-16's
possession-compression comparison is the same MLAR contrast UK-37 has since found
unreadable across the 2016 perimeter move. UK-M2 ships as a licence-compliant build
recipe and cannot be submitted honestly while the repository is private.

## Tier 3. Claim set certified, manuscript pending

| Paper | What it now is | Honest ladder |
|---|---|---|
| UK-33 | A 191-event seven-jurisdiction failure registry published with its 0.60 recall disclosed, plus three arithmetic warnings for anyone comparing European supplier-failure rates | Utilities Policy. Not Energy Economics |
| UK-35 | A measurement-properties paper on the England and Wales EPC register: disagreement non-stationary and rising, between-month dispersion at least 6.4 times binomial, and the statutory band-C line the most exposed of six boundaries at 3.4 times the mean | Energy Policy, then Energy and Buildings |
| UK-36 | A demonstration that cross-country replication counts in the energy-label credit literature are power statements rather than effect-size statements | ERSS, then Energy Policy. Two rungs down |
| UK-39 | Register demonstrations that a naive pooled read manufactures a 71 to 99 point level shift at a documented schema event while a same-construct witness moves under 2 points, across 2.8 billion loan-months | Journal of Official Statistics. Not IJF |
| UK-40 | What an open claims register can and cannot establish about a deployed modelled price | Climate Policy. Not JFS |
| UK-42 | The LBNL interconnection agreement date is missing on 56.9 per cent of projects known to have executed one | ERSS or Energy Strategy Reviews, as a short communication |

Two are blocked before drafting. UK-39 asserts event dates without retrievable
sources and contradicts itself on the UPRN date. UK-36 has eight untested claims
needing a repaired adversary pass.

## Tier 4. Salvage pending

**UK-38**, whose central proposition had no attack capable of failing it, but which
carries a recomposition-robust deterioration contrast of about 0.9 percentage points
on a constant-composition bank panel. **UK-41**, a well-powered null on 367,048
establishments plus a quantified geocoding hazard, blocked on a withdrawal sweep
that has not been run.

## Tier 5. Discontinued

UK-4, UK-5, UK-12, UK-27 and UK-34, each with its DISCOVERY.md.

UK-34 is the newest and carries the most useful discovery of wave 3: no
first-generation supervisory climate exercise publishes projection nodes arm by arm,
and CBES publishes none, so the index the paper rested on could never have been
built.

## Tier 6. Blocked, parked or queued

UK-1b blocked by design until 2027 or 2028. UK-3 and UK-24 blocked on user-side
registrations that cannot be completed from this side. UK-6, UK-9 and UK-10 queued
or in pipeline. Nine parked at a MARGINAL Stage-0 verdict: UK-13, UK-14, UK-21,
UK-23, UK-25, UK-28, UK-30, UK-31, UK-32. See PARKED.md and WAVE3-BENCH.md.

## The number that matters

Forty-seven papers, nineteen finished manuscripts, and zero submitted. Exeter's PhD
by Publication requires published works, not submission-ready files. Review cycles
run six to eighteen months before a first decision. Every week a finished paper sits
unsubmitted is subtracted from the only clock that counts, and no amount of further
verification changes that arithmetic.

## Governing documents

- `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`, the four roles and the two-sided control requirement
- `00-strategy/WAVE3-VERIFICATION-FINDING.md`, the nine-of-nine failure and the thirty-nine unfailable attacks
- `00-strategy/WAVE3-V2-OUTCOME.md`, the nine wave-3 adjudications and what each paper now is
- `00-strategy/SUBMISSION-READINESS.md`, per-paper submission packs for tier 2
- `00-strategy/PROGRAMME-REPORT.md`, what the programme learned and must not repeat
- `05-paper-workspaces/PAPER-PROTOCOL.md`, stage gates and the manuscript standard
