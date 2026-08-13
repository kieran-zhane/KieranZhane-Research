# 2. To revise

Empty of papers. Holds only the doctoral integrative commentary (`INTEGRATIVE-THESIS.docx`, not
tracked by the structured revision programme and not described further in this file). Current as of
batch 6 of the structured revision programme, 13 August 2026 - the batch that closed this folder out.
`00-strategy/REVISION-PROGRESS.md` is the running record and the authority behind everything in this
file.

## The programme that emptied this folder

This folder held 23 papers when the structured revision programme began (7 August 2026), all with
real certified findings that could not go to a journal as written. Six batches over seven days (7 to
13 August 2026) moved all 23 out to `1 To submit`, each independently gate-verified at 8 of 8 checks
before the move, never on a repair pass's own say-so:

| Batch | Date | Papers moved |
|---|---|---|
| 1 of 6 | 7 August | UK-M1, UK-7, UK-8 (UK-17 held one batch, moved in batch 3) |
| 2 of 6 | 8 August | UK-M2, UK-M3, UK-M4, UK-16 |
| 3 of 6 | 12 August | UK-15, UK-19, UK-20, UK-18, UK-17, UK-22 |
| 4 of 6 | 12 August | UK-26, UK-29, UK-39, UK-33 |
| 5 of 6 | 13 August | UK-35, UK-36, UK-38 |
| 6 of 6 | 13 August | UK-40, UK-41, UK-42 |

Two different starting situations closed in turn. MANUSCRIPT EXISTS, NEEDS CHANGES was 18 papers with
a finished docx and a v2 adjudication naming exactly what had to change; closed as of batch 4. CLAIM
SET CERTIFIED, NO MANUSCRIPT YET was 8 papers whose claims had cleared v2 but whose manuscript had
deliberately not been written yet, because writing before the claim set was settled was the most
expensive mistake made on UK-37; closed as of batch 6, the last three (UK-40, UK-41, UK-42) having
already carried a substantial `MANUSCRIPT.md` draft and `RESULTS.md` before their own repair pass, so
the remaining work was the docx build, the cover letter and the derived-space envelope check rather
than writing a manuscript from nothing.

ONE DEFECT EXPLAINED MOST OF WHAT PASSED THROUGH THIS FOLDER. Seventeen of the original eighteen
"manuscript exists" papers, and most of the "claim set certified" ones besides, explored robustness
one dimension at a time from a chosen base cell, then published the extremes of that star as bounds
over the whole product space. Every time an adversary derived the product space programmatically
instead, the true extreme sat outside the published range, almost always in the unfavourable
direction. The repair for that habit, a mechanical derived-space envelope check run against the
pipeline's own source rather than a hand-written robustness table, became standard practice across
every paper this programme touched. Quantified across every paper where a repair pass measured it:
`00-strategy/REVISION-PROGRESS.md`'s closing summary collects the shortfall figures paper by paper.

**A live loose end, found in the last batch and not yet repaired.** Filing batch 6 found that
UK-22's own envelope check (`UK22-zombie-queue/code/v2/envelope_check.py`) has a dead branch: its
`D_thin` dimension takes the values `TIER_A` and `THIN`, but the statistic compares against the
string `tier_A_only`, which neither value ever equals, so all 120 cells silently evaluate the THIN
definition regardless of the label printed against them. UK-22's published minimum of 4.1676 (labelled
`D_thin=TIER_A`) is not the space minimum; the corrected value is 1.8905. UK-22 is already in
`1 To submit` and this batch did not reopen it. See `00-strategy/REVISION-PROGRESS.md` batch 6 for
the full account and `1 To submit/UK-42/README.md`, where the defect was found.

## Repair progress on the cheapest three, for the historical record

UK-1a, UK-2 and UK-11 were repaired to gate-green and moved to `1 To submit` before the structured
revision programme began; they were never tracked in this file or in
`00-strategy/REVISION-PROGRESS.md`. `00-strategy/V1-REVERIFY-BATCH-A.md` and `V1-REVERIFY-BATCH-B.md`
carry that earlier work. (`06-papers-by-status/STATUS.md` carried stale prose describing these three
as still outstanding after they had already moved; corrected in batch 6's housekeeping, see
`00-strategy/REVISION-PROGRESS.md`.)
