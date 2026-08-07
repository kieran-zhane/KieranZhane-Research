# 2. To revise

Twenty-six papers, plus the doctoral integrative commentary. Everything here has real
certified findings and cannot go to a journal as written.

Two different situations sit in this folder and it is worth knowing which is which.

MANUSCRIPT EXISTS, NEEDS CHANGES. Eighteen papers: UK-1a, UK-2, UK-7, UK-8, UK-11,
UK-15, UK-16, UK-17, UK-18, UK-19, UK-20, UK-22, UK-26, UK-29, UK-M1, UK-M2, UK-M3,
UK-M4. Each has a finished .docx and a v2 adjudication naming exactly what must
change, file and claim. Across the eighteen: 266 claims, 87 certified, 82 untested
because the attack could not discriminate, 97 withdrawn, 164 required changes.

CLAIM SET CERTIFIED, NO MANUSCRIPT YET. Eight papers: UK-33, UK-35, UK-36, UK-39,
UK-40, UK-42, and the two salvage cases UK-38 and UK-41. Their claims have been
through v2 and a manuscript has deliberately not been written, because writing before
the claim set is settled was the most expensive mistake made on UK-37.

THE CHEAPEST THREE, and the only three that keep their original target journal after
repair: UK-1a for Data and Policy, UK-2 for Energy Policy, UK-11 for Ecological
Economics. Start there.

ONE DEFECT EXPLAINS MOST OF THIS FOLDER. Seventeen of the eighteen finished papers
explore robustness one dimension at a time from a chosen base cell, then publish the
extremes of that star as bounds over the whole product space. Every time an adversary
derived the product space programmatically, the true extreme sat outside the published
range and in the unfavourable direction. Fixing that habit once fixes most of these
papers, and 00-strategy/V1-REVERIFY-BATCH-B.md sets out the protocol change.

## Repair progress, 7 August 2026

Three passes on the three cheapest papers. Every change the adjudications required has
been made. None is submission ready yet, and each pass has been smaller than the last.

**UK-1a is one sentence away.** Its abstract is cut to 247 words with both required
disclaimers kept verbatim, its code archive now matches its abstract, and pass 3
introduced no new defect, the first pass in the sequence to manage that. What remains
is a single line in response-to-reviewers.md promising the editor that the abstract
foregrounds the threshold path, when it foregrounds only the concentration cut. That is
a decision about what to promise, not a typo, and there are three words of headroom
under the cap.

**UK-2 needs its response letter checked line by line.** Its abstract is now 249 words
against a stated 250 cap, but the same letter tells the editor that section 7.1 was
corrected in a way it was not (that correction is in 3.5) and cites section 8 for a
prepayment cap that appears only in 3.5. That file has produced a defect in all three
passes, and nothing was checking it until now.

**UK-11 is no longer the cheap repair it looked.** Two blockers are pipeline problems
rather than prose: Figure 4 still carries the withdrawn axis label "(published
headline)", embedded byte-identical in the .docx and hard-coded in code/04_figures.py so
a re-run reproduces it, and its .docx carries zero superscript citation runs against 105
plain markers, where UK-1a has 58 and UK-2 has 96.

One thing worth settling before the next pass: UK-2 and UK-11 both assert a 250-word
abstract cap that is not sourced to any publisher record in this repository, and the
journal-facts pass found no stated limit for Energy Policy. That may be a constraint the
papers imposed on themselves.

A programme-level bug was fixed on the way through. A plain rebuild through
_shared-tools/md_to_docx.py silently dropped every superscript citation run, because the
converter had no superscript handling at all. All 30 manuscripts now build and pass. The
guard matters: a naive version would have superscripted UK-M3's probability range [0, 1]
and eighteen count intervals in UK-17.
