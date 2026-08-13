# 1. To submit

Twenty-seven papers, each cleared by the mechanical submission gate at
`05-paper-workspaces/_shared-tools/submission_gate.py`, which exits non-zero on any failure. Current
as of batch 6 of the structured revision programme, 13 August 2026 - the final batch, closing the
programme out at all 23 of its original papers moved. `00-strategy/REVISION-PROGRESS.md`
is the running record and the authority behind every line below. Journal targets are verified directly
against each workspace's `manuscript/cover-letter.md`, not copied from any paper's own tracking-copy
README here, several of which have drifted from their workspace at various points, see the note at
the foot of this file.

| Paper | Journal |
|---|---|
| UK-1a | Data and Policy |
| UK-2 | Energy Policy |
| UK-7 | Energy Economics |
| UK-8 | Journal of Banking Regulation |
| UK-11 | Ecological Economics |
| UK-15 | Energy Policy |
| UK-16 | International Journal of Housing Policy |
| UK-17 | Fiscal Studies |
| UK-18 | Journal of Financial Stability * |
| UK-19 | Journal of Financial Stability |
| UK-20 | Ecological Economics * |
| UK-22 | Energy Policy |
| UK-26 | British Accounting Review |
| UK-29 | Journal of Banking Regulation |
| UK-33 | Utilities Policy |
| UK-35 | Energy Policy |
| UK-36 | Energy Policy |
| UK-37 | Statistical Journal of the IAOS |
| UK-38 | Journal of Financial Stability |
| UK-39 | Journal of Official Statistics |
| UK-40 | Journal of Risk and Insurance † |
| UK-41 | Data and Policy |
| UK-42 | Energy Policy |
| UK-M1 | Journal of the Operational Research Society |
| UK-M2 | International Journal of Forecasting |
| UK-M3 | Decision Support Systems |
| UK-M4 | Journal of Forecasting |

\* UK-18 and UK-20 carry no `cover-letter.md` in their workspace at all; their journal is read from
the workspace's own top-level README card instead, the same fallback batch 3's own record used for
these two. Not fixed here: writing the missing letter is authorship, not record-keeping.

† UK-40's journal, the Journal of Risk and Insurance, has no verified entry in
`03-journals/SUBMISSION-FACTS.md` (nor do Land Use Policy or Journal of Forecasting, the latter a
different title from the file's recorded "International Journal of Forecasting"). No word cap, fee,
APC or timeline is asserted anywhere in UK-40's submission set as a result, and its cover letter says
so. Climate Policy is the verified fallback recorded in its own README card.

**UK-22's envelope check carries a confirmed defect, found while filing batch 6, not yet repaired.**
`D_thin`'s two levels are `TIER_A` and `THIN`, but the statistic tests `cell["D_thin"] ==
"tier_A_only"`, a string neither level ever equals, so the TIER_A branch never runs and all 120 cells
silently evaluate the THIN definition instead. The published minimum in `UK-22/attacks/ENVELOPE-CHECK.md`
(4.1676, labelled `D_thin=TIER_A`) is therefore not the space minimum; the corrected value is 1.8905.
Confirmed by this record keeper by direct inspection of `UK22-zombie-queue/code/v2/envelope_check.py`
line 100 against its own `D_thin` dimension definition at line 44. UK-22 is not reopened by this batch;
see `00-strategy/REVISION-PROGRESS.md` batch 6 for the full account.

WHAT THE GATE DOES NOT CHECK, and these are the things a human still has to do before the portal. It
cannot see a withdrawn claim restated in different words, because the sweep is literal-string. It does
not judge whether an asserted word cap is correct, only that a source exists for it. It does not
decide whether the derived specification space is complete, which is candidate_space.py's job and is
the assumption every envelope finding rests on. It does not check that every referee point was
answered responsively, or that a reference exists and says what it is cited for. And it does not cover
journal-specific formatting: line numbering, anonymisation, title-page separation, figure resolution,
declarations, ORCID, CRediT. The full twelve-item list prints at the foot of every gate run.

Each paper's own folder here holds copies only (docx, cover letter, response-to-reviewers where one
exists, visual abstract, and a short README summarising the certified finding): the workspace under
`05-paper-workspaces/` is the source of truth for the pipeline, data, code and full manuscript history
behind every one of them, and wins whenever this index and a workspace disagree.

**On the per-paper README cards in this folder.** Several were written before a later repair pass
retargeted the journal or reframed the finding, and rather than silently rewrite the original card,
the convention this programme has settled on is to leave it in place and append a dated, clearly
marked correction below a rule. UK-M1, UK-M3, UK-M4, UK-16 and UK-8 all carry one; UK-15 and UK-17
gained theirs in batch 5, having been missed until a spot-check against the live cover letter caught
them. If a card here ever looks inconsistent with the table above, read to the foot of that card
before assuming an error: the correction is probably already there.
