# UK-2 repair verification, adversarial protocol v2

VERIFIER, 2026-08-07. Did not make these repairs. Every check below was scripted against the
files on disk, not read for. Sources: `attacks/V2-ADJUDICATION.md` (required-changes list),
`manuscript/MANUSCRIPT.md`, `manuscript/UK02.docx` (unzipped and parsed run by run),
`manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`, `RESULTS.md`, `README.md`,
`audit/AUDIT.md`, `code/`, `code/v2/a1_out.json`, `data/raw/supplier_failures.csv`,
`figures/Figure_1..3.png`, `manuscript/visual_abstract.png`. Shared venv. No git commands,
no new estimation.

**Verdict: not submission ready. All eight required changes are made. Six defects block the
portal, two of them substantive.**

---

## 1. Required changes, one by one

All eight confirmed present in `MANUSCRIPT.md` **and** in the `.docx` body text. Each was
matched on a distinctive string in both files.

| # | Required change | MANUSCRIPT.md | UK02.docx |
|---|---|---|---|
| 1 | Cohort/frailty interpretation of the entrant-pool covariate withdrawn | made | made |
| 2 | "A precise zero" / "a precise null" deleted, MDE 2.98 reported | made | made |
| 3 | "Survives excluding the crisis window entirely" replaced by the family of 33 | made | made |
| 4 | Section 6.1 argmin sentence restated, corrected p over 7,260 reported | made | made |
| 5 | Table 4 caption corrected, matched-parameter race printed (7.6 / 11.0 AIC) | made | made |
| 6 | "Within 50 GBP/yr" corrected to 50.44, Table 5 column relabelled count | made | made |
| 7 | Section 8 carries the A5 discrimination limit | made | made |
| 8 | Withdrawal sweep of README, `01_download.py`, `AUDIT.md`, cover letter | made | n/a |

Detail worth recording.

**Change 1.** The withdrawal reaches further than the adjudication asked: abstract, Highlight 5,
Section 1 (fourth contribution), 3.4, 4.4, 5.4, 6.4, 7.1, 7.3, 8, 9, the Figure 3 caption and the
Table 5 caption all now state the covariate as `max(0, 1 - 40/N)`, the fit gain as a relaxation of
the offset's unit exposure elasticity and the interaction as margin-by-exposure. Section 6.4 states
the 2022 puzzle as unresolved and names the Companies House data that would resolve it. "The pool
was empty by 2022 Q1" appears nowhere in bare form; the restatement `N <= 40` in each of the sixteen
quarters from 2022 Q1 is in both files.

**Change 4.** Table 2 now carries both scan corrections as separate rows (114 windows at
1.7e-17, 7,260 windows at 1.1e-15), Methods 5.5 defines both spaces, and the abstract, Section 8
and the conclusion lead with the 7,260 figure. `p = 1.1 x 10^-15` is native OMML in four places.

**Change 8.** `code/v2/98_document_checks.py` re-run by me returns **0 surviving instances** for
all five v2 patterns. The cap-caused Rev-2 title survives at five lines in three files under
`manuscript/red-team/`, which are verbatim third-party referee reports; leaving them is correct,
altering them would falsify the audit trail.

---

## 2. Withdrawal sweep, repository-wide. ONE FAILURE.

Clean everywhere except one file. `MANUSCRIPT.md` and `UK02.docx` return zero hits on every
withdrawn phrase: "precise zero", "precise null", "no hazard signal", "crisis window entirely",
"pool was empty" (bare), "depletion of susceptibles", bare "6.4 AIC", bare "within 50 GBP",
"When the Spark Spread Kills", "kills unhedged", Energy Economics as target. `README.md`,
`RESULTS.md`, `cover-letter.md`, `code/01_download.py`, `code/02_clean.py`, `code/04_figures.py`,
`code/06_redteam_analysis.py`, `manuscript/visual-abstract.py`, `audit/AUDIT.md` are clean; the
surviving mentions in `RESULTS.md` at lines 135 and 211 are the statements forbidding the claims,
not the claims.

**FAILURE 1. `manuscript/response-to-reviewers.md` still asserts three withdrawn claims as live.**
This is a submission deliverable that travels with the revision. It is not the adjudication, a
register or a run report, so it is inside the sweep.

- **:5** (the opening summary, the first paragraph an editor reads) carries all three at once:
  "the allowance's regulatory-specific residual **carries no hazard signal**"; "The
  margin-versus-level result **survives every attack**, including exclusion of the **entire crisis
  window** (1.66 to 1.68, p < 0.001)"; "the **composition/frailty finding** is now a headline result
  that **resolves the 2022 counterexample**".
- **:28** (Referee 1, MAJOR 1) "the allowance's regulatory-specific residual **carries no hazard
  signal** (0.90, 0.51 to 1.57, p = 0.70)".
- **:115** "M2a excluding the **entire crisis window** is 1.66 to 1.68 (p < 0.001), now in the
  abstract, introduction and Section 6.2" — also now false as a description of the manuscript,
  which reports the family.
- **:143** (editor response) "the cap-specific residual **carries no signal**".

The addendum at :15-:21 withdraws all three correctly, but it does not touch the body, and it is
nested **under the `## Referee 1 (energy economist)` heading** rather than placed before the
referee sections, so it reads as part of the Referee 1 reply. The same line 5 still cites
"RESULTS.md Rev 3"; `RESULTS.md` is Rev 4.

---

## 3. No new claims. ONE UNLICENSED ASSERTION.

Checked clause by clause against the adjudication's Section 4 verdict table. The certified clause
(HR 2.73, margin over price level) is intact and unstrengthened. The abstract, Highlights,
Section 1, Sections 6.1 to 6.5, Section 7 and the conclusion assert nothing beyond what the
adjudication licenses, and every hedge the adjudication demanded is present.

**FAILURE 2. `MANUSCRIPT.md:327` (Section 7.1) and the same sentence in the `.docx` retain the
cohort claim in the paper's own voice.**

> "For well-capitalised, well-hedged suppliers this was absorbable; for the entry wave of the late
> 2010s it was not, and 26 of them failed within seven months."

"26 of them" attributes all 26 window failures to the late-2010s entry cohort. The paper cannot
support that. `data/raw/supplier_failures.csv` carries an entry year for **4 of those 26**
(People's Energy 2017, Avro 2015, Pure Planet 2015, Bulb 2013 — and Bulb is not a late-2010s
entrant). Section 4.5 says entry dates for the full population are unavailable; Section 6.4 says
"no covariate in the public data separates frailty from exposure, so this paper does not test it";
Section 7.3 says the composition covariate "carries no information about capitalisation". This is
exactly the content withdrawn under change 1, surviving in the policy discussion because its
neighbour was removed and this sentence was not. Lines 38, 40 and 88 make similar statements but
carry citations to NAO, Citizens Advice and Oxera and are reported consensus; line 327 does not.

Two further sentences got looser rather than stronger and are noted, not charged: Section 6.1's
"about fifteen orders of magnitude to spare" (p = 1.1e-15 against a 0.05 threshold is about 13.6),
and Section 7.1's "at the trough the realised failure rate reached about 12 per 100 supplier-months
(Table 2)", where 12.15 is the EOQ figure for the whole seven-month window, not the trough quarter.

---

## 4. Style and build

**Clean, and thoroughly so.**

- **Dashes.** Zero U+2014 and zero U+2013 in `UK02.docx`, `MANUSCRIPT.md`, `RESULTS.md`,
  `README.md`, `cover-letter.md`, `response-to-reviewers.md` and both figure scripts. The 61
  U+2212 in the `.docx` are minus signs in equations and negative margins, which is correct.
- **Font and colour.** Every run in the `.docx` is Times New Roman with colour `000000`. Only two
  run sizes exist: 24 half-points (12pt) and 32 (16pt).
- **Title.** Heading1, `jc=center`, `ind left=1134 right=1134` twips = 2cm, 16pt.
- **Abstract.** Heading centred; body `FirstParagraph`, `jc=both`, indent 567 twips = 1cm.
- **Headings.** 52 heading paragraphs. 50 are 12pt bold left aligned. The two exceptions are the
  title (16pt centred, as required) and the "Abstract" heading (centred with the abstract block).
- **Body.** 162 prose paragraphs, all `jc=both`.
- **Emphasis.** 0 italic runs in the whole document. 54 bold runs: 51 in headings, 3 in the author
  block. No bold or italic emphasis anywhere in body prose.
- **References.** 96 superscript runs, every one of the form `[n]` or `[n,m]` or `[n-m]`; no other
  superscript content. 54 entries, all cited, and the first-appearance order is exactly 1 to 54 in
  both `MANUSCRIPT.md` and the `.docx` (checked with range citations expanded; `[43-47]` at the
  data table is what puts 43 to 47 before 48). Reference list at `.docx` paragraph 334, Appendix A
  at 389, so the list precedes the appendices.
- **Footnotes.** 0 `footnoteReference` in the body; `word/footnotes.xml` holds only the separator
  and continuation-separator entries. The pandoc footnote trap did not fire. The counting-basis
  note is inline text.
- **Structure.** 125 native OMML equations, 12 native tables, 3 images, 16,122 words.
- **British spelling.** One slip: "artifacts" at `MANUSCRIPT.md:163` (Section 4.5), against
  "artefact" used twice elsewhere in the same manuscript.

**FAILURE 3. Duplicate author block in `UK02.docx`.** Paragraphs 1 to 3 carry the centred block
(Kieran Zhane / Independent Author / kieranzhane@gmail.com), and paragraph 4 repeats it as a
justified `BodyText` paragraph run together on one line: "Kieran Zhane Independent Author
kieranzhane@gmail.com". The three markdown lines added to `MANUSCRIPT.md` collapse into one pandoc
paragraph, and the build script injects the centred block separately, so the block renders twice.
Visible on page 1.

**FAILURE 4. `manuscript/cover-letter.md` has had every hyphen stripped.** The file contains zero
Pd-category characters of any kind, including U+002D. It therefore names the manuscript as
"Backward Priced Revenue Rigidity and Energy Supplier Failure in Great Britain: Evidence from a
Verified Census of 56 Failures, 2016 to 2025", which is not the manuscript's title, and reads
"stress tested", "price momentum benchmark", "regulation specific", "cap free" and "backward
priced" throughout. The dash sweep over-corrected this one file.

**FAILURE 5. Internal contradiction between Sections 3.4 and 6.4.** Section 6.4 states "Section
3.4's attribution of the 2022 calm to the cap resets is still wrong". Section 3.4 no longer makes
that attribution; it explicitly disavows it: "An earlier account of these events attributed the
absence of a second failure wave to the resets raising the allowance; that attribution is false for
2022 Q3". A referee following the cross-reference finds the paper convicting its own Section 3.4 of
an error Section 3.4 does not commit.

**FAILURE 6. The visual abstract inverts the certified claim in a panel title.**
`manuscript/visual-abstract.py:170` and the rendered `visual_abstract.png` title panel 3
"Hazard rises with the margin (SOQ)". The hazard rises as the margin **falls**: the certified
quantity is HR 2.73 per 500 GBP/yr of margin **decrease**, and the plotted curve descends from left
to right across the panel's own x-axis. Elsevier displays the graphical abstract on the article
page, so this is the most visible sentence the paper has and it states the headline backwards.

Minor, non-blocking:

- Abstract is 271 words counting each inline equation as one token (281 by raw whitespace split),
  above the 250 the Elsevier energy titles generally ask for.
- `MANUSCRIPT.md:252` (Section 6.2) has a misplaced closing parenthesis that leaves the sentence
  without a subject: "Under a gas-only data-generating process (M1 fitted to the data, the observed
  configuration of a below-one conditional gas coefficient and an above-one margin coefficient with
  both significant) appears in 0 of 2,000 draws". The parenthesis should close after "the data".
- The author block is bold in the `.docx`. Not body emphasis, but the house rule is absolute.
- `audit/AUDIT.md` (31 em, 16 en), `code/01_download.py` (2 em), `code/02_clean.py` (5 em) and
  `code/06_redteam_analysis.py` (4 em) still carry em dashes. All four were edited in this repair
  round, and the rule is zero dashes in any file written.

---

## 5. Arithmetic

Spot-checked about thirty-five figures against `attacks/V2-ADJUDICATION.md`,
`code/v2/a1_out.json`, `RESULTS.md` and the raw census. **Every one reproduces. There is no
abstract-versus-results contradiction of the UK-16 kind.**

Recomputed independently from `data/raw/supplier_failures.csv` and the quarterly census:

| Quantity | Manuscript | Recomputed |
|---|---|---|
| Domestic failures in window | 26/51, 51.0% | 26/51 |
| Supplier-months, SOQ | 282/5,067, 5.57% | 5.5654% |
| Rate in window / outside, SOQ | 9.22 / 0.52 | 9.22 / 0.5225 |
| Rate ratio, SOQ and EOQ | 17.6, 23.2 | 17.65, 23.25 |
| Table 5 hazards per 100 | 6.80, 10.61, 2.56, 1.39 | identical |
| Table 5 entrant shares | 18.4%, 9.1%, 0%, 0% | 9/49, 4/44, 0, 0 |
| Three-quarter margin spread | 50.44 | 50.44 on (-975.52, -975.17, -925.08) |
| Table 4, dummy in every model | 106.0 / 99.2 / 98.4 | 106.041 / 99.210 / 98.397 |
| Table 4, dummy in no model | 110.7 / 100.5 / 99.6 | 110.668 / 100.465 / 99.643 |
| Momentum advantage, matched | 7.6 and 11.0 AIC | 7.644 and 11.025 |
| Composition race gaps | 0.6 SOQ, 2.0 EOQ | 0.596, 1.973 |
| Cap-era race | 70.4 vs 76.1; 73.9 vs 82.9 | 70.412 / 76.077; 73.884 / 82.856 |
| Customer accounts transferred | "nearly six million" | 5,934,250 |

Table 3 (M1, M2a signed, clipped, split, M3, M4), the cap-era reparameterisation and Wald tests,
the lagged specifications, the power grid, the 33-member deletion family (minimum 1.6103, 21.2%
covering 1.0, the seven insignificant deletions and their intervals), and the 7,260-window scan
(argmin 2021-09 to 2021-11, 22/51, RR 27.3, corrected p 1.099e-15) all match the adjudication to
the digits printed.

---

## 6. What must happen before the portal

1. Rewrite `manuscript/response-to-reviewers.md` lines 5, 28, 115 and 143 so the body says what the
   addendum says, and move the addendum above the referee sections. Update the Rev 3 reference.
2. Cut the cohort attribution from `MANUSCRIPT.md:327`. "and 26 suppliers failed within seven
   months" costs the sentence nothing and is true.
3. Remove the duplicate author block from the `.docx` build (drop the three lines from
   `MANUSCRIPT.md` or stop the build script injecting the centred block).
4. Restore the hyphens in `manuscript/cover-letter.md`, starting with the manuscript title.
5. Reconcile Section 6.4's cross-reference with the repaired Section 3.4.
6. Retitle visual abstract panel 3 (for example "Hazard rises as the margin falls (SOQ)") and
   regenerate.
7. Optional but cheap: "artefacts" at :163, the parenthesis at :252, "fifteen orders of magnitude"
   at Section 6.1, and trimming the abstract to 250.

None of the seven requires estimation. Items 1 to 6 are text and build edits of under an hour.

**still_submission_ready: false.**


---

# Second pass, 2026-08-07

RE-VERIFIER, second pass. I made none of these repairs and none of the first-round repairs.
Every check below was scripted against the files on disk. Sources: this file's six failures,
`manuscript/MANUSCRIPT.md`, `manuscript/UK02.docx` (unzipped, every `word/*.xml` parsed run by
run), `manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`,
`manuscript/visual-abstract.py` and the rendered `visual_abstract.png`, `RESULTS.md`,
`README.md`, `code/`, `code/v2/a1_out.json`, `a3_out.json`, `a4_out.json`, `data/processed/`.
Shared venv. No git, no subagents, no new estimation.

**Verdict: not submission ready. All six blocking defects are fixed and all four minors are
fixed. One defect survives, in a submission deliverable, and it is a one line correction.**

## 1. The six defects, one by one

| # | Defect | MANUSCRIPT.md | UK02.docx | Other |
|---|---|---|---|---|
| 1 | response-to-reviewers asserts three withdrawn claims | n/a | n/a | FIXED |
| 2 | Section 7.1 cohort attribution of all 26 failures | FIXED | FIXED | |
| 3 | Duplicate author block | n/a | FIXED | |
| 4 | Cover letter hyphens stripped | n/a | n/a | FIXED |
| 5 | Section 6.4 convicts Section 3.4 of an error it does not commit | FIXED | FIXED | |
| 6 | Visual abstract panel 3 inverts the certified claim | n/a | n/a | FIXED |

**Defect 1.** The addendum is now at `:11`, above `## Referee 1` at `:23`, and opens "This
addendum governs everything below it." All four asserting lines are restated: `:5` now reads the
residual as 0.90 against a minimum detectable effect of 2.98 and "we do not read it as a null",
the deletion family as 33 with 7 at p >= 0.05, the entrant-pool covariate as exposure and not
cohort, and the 2022 counterexample as unresolved. The three body repeats are corrected at the
new `:30` (referee 1 MAJOR 1), `:117` (referee 2 MAJOR 3) and `:145` (referee 3 MAJOR 2). "RESULTS.md
Rev 3" is now Rev 4 at `:5` and `:135`.

**Defect 2.** `MANUSCRIPT.md:329` now reads "for others it was not, and 26 domestic suppliers
failed within seven months. Which suppliers sat on which side of that line is not identified by
the public data (Sections 4.5, 6.4)." Both sentences are in the `.docx`. "26 of them" and "for the
entry wave of the late 2010s" return zero hits in both files.

**Defect 3.** The `.docx` carries "Kieran Zhane" in paragraph 1 only, "Independent Author" in 2
only, the email in 3 only. All three are `BodyText`, `jc=center`, 24 half-points, and each run
carries an explicit `<w:b w:val="0"/>`, so the bold-author-block minor clears with it. No fourth
justified repeat.

**Defect 4.** The cover letter title is byte-identical to `MANUSCRIPT.md:1`, compared
programmatically. Ten hyphens are present and zero em or en dashes. I also took every hyphenated
compound type in the manuscript (276 of them) and looked for its de-hyphenated form in the cover
letter: every remaining plain form is one the manuscript itself uses plain in the same sense
(hazard ratio, price cap, crisis window, wholesale cost, matched parameter, supplier failure). No
residual stripping.

**Defect 5.** `MANUSCRIPT.md:293` now reads "Nothing above rehabilitates the attribution of the
2022 calm to the cap resets that Section 3.4 disavows". Section 3.4 at `:112` does disavow it
("An earlier account of these events attributed the absence of a second failure wave to the
resets raising the allowance; that attribution is false for 2022 Q3"). The cross-reference is now
accurate in both directions. "Section 3.4's attribution" returns zero hits.

**Defect 6.** `visual-abstract.py:170` reads "3  Hazard rises as the margin falls (SOQ)". The PNG
was regenerated at 10:47:43, seventeen seconds after the script edit at 10:47:26, and I opened the
rendered image and read the panel title off it. The plotted curve descends left to right, which
now agrees with its own title.

**The four minors are also done.** "artifacts" is gone (`:165` reads "artefacts"; zero occurrences
of "artifact" anywhere in either file). The Section 6.2 parenthesis now closes after "the data",
leaving the sentence a subject. Section 6.1 reads "about fourteen orders of magnitude to spare
against a 0.05 threshold", which is right for 1.1e-15 (the exact figure is 13.66). Section 7.1's
trough figure is restated on both conventions, "9.22 per 100 supplier-months on start-of-quarter
exposure, 12.15 on end-of-quarter (Table 2)". "composition result" is gone in favour of
"margin-by-exposure interaction".

## 2. Dashes and hyphens

**Clean in every deliverable.** Counted per character class, hyphen distinguished from dash.

- `UK02.docx`, over all of `word/*.xml`: 0 U+2014, 0 U+2013, 1,082 U+002D, 61 U+2212. The minus
  signs are equation and negative-margin content, correct.
- `MANUSCRIPT.md` 0/0 with 1,213 hyphens; `cover-letter.md` 0/0 with 10; `response-to-reviewers.md`
  0/0 with 213; `RESULTS.md` 0/0 with 493; `README.md` 0/0 with 43; `visual-abstract.py` 0/0 with 401.
- `code/` is now clean where it was not: `01_download.py`, `01b_compile_events.py`, `02_clean.py`,
  `03_analysis.py`, `05_palette_check.py`, `06_redteam_analysis.py` and `data/raw/MANIFEST.md` all
  return 0 em and 0 en. All 19 Python files in the workspace still compile, and the sweep left no
  artefacts: the double spaces that show up on a pattern scan are pre-existing docstring column
  alignment, not collapsed dashes.
- No file in the workspace has an anomalous hyphen density. I computed hyphens per thousand words
  for every `.md` and `.py` over 150 words; the minimum is above 20 per thousand, so no second file
  was over-swept the way the cover letter was.
- Em and en dashes remain in `BLOCKERS.md` (13/4), `audit/AUDIT.md` (31/16),
  `references/VERIFICATION-REPORT.md` (20/34), `references/verified.csv` (5/0) and the three
  `manuscript/red-team/*.md` reports (122/83 combined). None is journal-facing. One correction to
  the repair note: the red-team reports and the bibliographic page ranges are indeed verbatim
  third-party record, but `BLOCKERS.md` and `audit/AUDIT.md` are the paper's own working files, so
  the "would falsify the audit trail" rationale does not cover those two. They are not deliverables
  and I am not blocking on them, but the house rule does reach them.

## 3. Withdrawal sweep, whole workspace

**Clean.** Sixteen patterns over every `.md`, `.py`, `.csv`, `.json`, `.txt` and `.log` outside
`.venv`, plus the `.docx` body text reconstructed from `document.xml`.

No live assertion of a withdrawn claim survives in `MANUSCRIPT.md`, `UK02.docx`, `cover-letter.md`,
`response-to-reviewers.md`, `README.md`, `RESULTS.md`, `code/`, `data/processed/`, `results/` or
the figures. The surviving hits are all legitimate, and I checked each in context:

- archived referee reports under `manuscript/red-team/`, and the register, adjudication, run
  report and this file, which quote the claims in order to attack or record them;
- `code/v2/98_document_checks.py` with its log and JSON, where the phrases are the search patterns;
- `code/v2/a2_composition.py`, `a3_leaveout_windows.py`, `a4_residual_power.py`, whose docstrings
  quote the claim each script overturns. I agree with the repair note here: the quotation is the
  anchor of the attack, and the same rationale the first pass applied to `red-team/` applies;
- `RESULTS.md:135` and `:253`, and `MANUSCRIPT.md:268` and `:291`, which state the corrected or
  forbidden version, not the claim;
- `code/06_redteam_analysis.py`, now retitled at the docstring, the section index and the R4
  banner to "one admissible crisis window (one member of the 33-window family)", with a Rev 4 note
  recording the 33-member family and the exposure-not-cohort finding. The old "the strongest
  result" banner is gone.

`data/processed/` carries no withdrawn framing in any column header. Re-running the repository's
own `code/v2/98_document_checks.py` returns 0 surviving instances for five of its six patterns and
5 for the cap-caused title, all five in `manuscript/red-team/`.

## 4. Internal consistency. ONE FAILURE.

Title, keywords, JEL, the five highlights, the abstract, the introduction's four contributions,
Table 2, Sections 6.1 to 6.5, 7.1, 8 and the conclusion all agree with one another and with the
cover letter, the response to reviewers, `README.md` and the visual abstract. The title string is
byte-identical across `MANUSCRIPT.md`, the `.docx`, the cover letter, the response and `README.md`.
The certified quantities reproduce against the committed attack outputs: minimum detectable effect
2.98 against `a4_out.json` 2.9768; the 33-member family with minimum 1.6103 and 7 of 33 covering
1.0 against `a3_out.json` (0.21212); the paper's own deletion 1.66 (1.23 to 2.25), p = 8.9e-4
against 1.66459 (1.23249 to 2.24817), p = 8.8999e-4; the matched-parameter races 7.6 and 11.0 AIC
against `a1_out.json` 106.041 minus 98.397 and 110.668 minus 99.643; the residual 0.90 (0.51 to
1.57), p = 0.70 and auxiliary R-squared 0.51 against 0.8952 (0.5121 to 1.5649), p = 0.6976, 0.5128.

**FAILURE 7. `manuscript/response-to-reviewers.md:166` states a false abstract length to the
handling editor.**

> "The abstract is 246 words (within the 250 cap), leads with the census and SOQ, and moves
> referee-defence sentences to the body."

The abstract is 270 to 281 words depending on how the four inline equations are counted: 281 on a
raw whitespace split, 271 counting each equation as one token, 270 counting the rendered `.docx`
abstract paragraph with the maths excluded. It is not 246 under any convention, and it is not
within 250 under any convention. This sentence is referee 3's MINOR 3, so it is the direct answer
to a referee who raised abstract length specifically, in a document that travels with the revision,
and a handling editor can falsify it in ten seconds by pasting the abstract into a word counter.

The first pass grew the abstract legitimately, adding the minimum detectable effect, the 33-window
family and the exposure-not-cohort restatement. The second pass rewrote four other lines of this
same file and did not reach this one. The repair note's decision to leave the abstract at its
current length is defensible on its own terms, since recutting it is the edit most likely to
re-open a contradiction. What is not defensible is telling the editor it was recut. Either trim the
abstract to 250 and leave `:166` alone, or leave the abstract and change `:166` to the true count
and drop the "within the 250 cap" clause. The second is the smaller edit and cannot re-open
anything.

## 5. Build

**Clean.** `UK02.docx` re-parsed independently.

- **Author block.** Single, paragraphs 1 to 3, centred, 12pt, bold explicitly off. See defect 3.
- **Footnotes.** 0 `footnoteReference` in `document.xml`; `word/footnotes.xml` holds only ids 0 and
  -1, the separator and continuation separator. 0 literal `^[` sequences, so the pandoc footnote
  trap did not fire on the rebuild either.
- **References.** 96 superscript runs, every one matching `[n]`, `[n,m]` or `[n-m]` and nothing
  else. 54 list entries numbered 1 to 54 contiguously. First-appearance order in the body, with
  ranges expanded, is exactly 1 to 54 ascending. No cited-but-unlisted and no listed-but-uncited
  entries. The list starts at paragraph 334 and Appendix A at 388, so the list precedes the
  appendices.
- **Style.** 1,501 runs, every one Times New Roman and colour `000000`. Two sizes only, 32
  half-points for the title and 24 for everything else. 0 italic runs. 51 bold runs, all inside
  `Heading2` and `Heading3` paragraphs, none in body prose. Every heading other than the title and
  the centred "Abstract" heading is 12pt bold left.
- **Structure.** 127 OMML equations, 12 native tables, 3 images.

## 6. New defects from this pass

**None in the manuscript or the `.docx`.** Every string this pass introduced is present in both
files, every string it removed is absent from both, all 19 Python files compile, and the numbers
in the rewritten prose reproduce against the committed outputs.

Three residual staleness items, all pre-existing rather than introduced, none blocking:

- `manuscript/visual-abstract.py:12` still says the script reproduces "RESULTS.md Rev 3 values
  exactly". `RESULTS.md` is Rev 4. The plotted values themselves are correct; only the docstring
  is stale, and the same Rev 3 to Rev 4 correction was applied elsewhere in this pass.
- `MANUSCRIPT.md:373`, the data and code availability statement, names `a1_price_level_race.py`,
  `a3_leaveout_windows.py`, `a4_residual_power.py`, `a5_placebo_battery.py` and `a6_full_scan.py`
  but omits `code/v2/a2_composition.py`, which is the script behind the abstract's own
  exposure-not-cohort claim. Five of the six v2 scripts are named, so the omission reads as an
  oversight rather than a choice.
- `code/v2/98_document_checks.py` section 3 still tests the abstract for 1.66, 1.68, 0.70 and
  1.7e-17, which the adjudication removed from it, and duly reports them absent. A stale check,
  not a manuscript defect.

## 7. What must happen before the portal

1. Fix `manuscript/response-to-reviewers.md:166`. Either state the true abstract length and drop
   "within the 250 cap", or trim the abstract to 250 words and leave the line as it stands.

Optional and cheap, in the same edit: the Rev 3 docstring at `visual-abstract.py:12`, adding
`a2_composition.py` to the availability statement at `MANUSCRIPT.md:373`, and the em dashes in
`audit/AUDIT.md` and `BLOCKERS.md`.

Nothing requires estimation, a rebuild of the `.docx`, or a change to any certified number.

**still_submission_ready: false.**

---

# Third pass, 2026-08-07

FINAL VERIFIER, 2026-08-07. Made none of these repairs. Every check scripted against the files
on disk. Sources: `manuscript/MANUSCRIPT.md`, `manuscript/UK02.docx` (unzipped, parsed run by
run and paragraph by paragraph), `manuscript/response-to-reviewers.md`, `manuscript/cover-letter.md`,
`manuscript/visual-abstract.py`, `RESULTS.md`, `README.md`, `BLOCKERS.md`, `audit/AUDIT.md`,
`code/`, `code/v2/`, `data/processed/`, `03-journals/SUBMISSION-FACTS.md`. Shared venv, no git,
no subagents, no re-estimation.

**Verdict: 6 of 7 checks pass. NOT submission ready. Two surviving defects, both in
`manuscript/response-to-reviewers.md`, both the same class the pass was meant to close: a
described manuscript change that the named section does not contain.**

## 1. Abstract word count. PASS.

Counted three ways from `MANUSCRIPT.md` and from the rendered `.docx`.

| Convention | Count |
|---|---|
| Every whitespace-separated token, each symbol inside the three inline equations counted (strictest normal) | 249 |
| Each inline equation counted as one word | 239 |
| As rendered in `UK02.docx` (OMML equations are single objects) | 239 |
| Equations as one word, hyphenated compounds split at the hyphen | 251 |

Convention used for the verdict: whitespace tokens, hyphenated compounds as one word each
(11 of them), which is what Word and every Elsevier submission portal count. The fourth row is
not a convention any journal applies and is recorded only so the margin is visible.

`response-to-reviewers.md:166` states 249 and 239 and names the convention for each. Both figures
reproduce exactly. The `.docx` abstract and the `MANUSCRIPT.md` abstract are the same text:
word-level diff after normalising LaTeX to OMML and the curly apostrophe returns EQUAL.

Residual, not a defect in the paper: the "250 cap" is asserted in the letter but is not evidenced
anywhere in the repository. `03-journals/SUBMISSION-FACTS.md` records a full read of Energy
Policy's guide for authors for the fee question and carries no abstract word limit; the referee
who raised abstract length was reviewing for Energy Economics, which is no longer the target.
Direct fetch of the Energy Policy guide for authors returned HTTP 403 on both Elsevier hosts, so
the cap could not be confirmed at source. At 249 the abstract is under 250 on the strictest
convention any portal would apply, so the risk is that the letter names a cap it has not verified,
not that the abstract is over one.

## 2. Reference markers in both letters. PASS.

`MANUSCRIPT.md` reference list: 54 entries, `[1]` to `[54]`, no gaps, list sits before Appendix A.
All 54 are cited in the body before the list, and first-appearance order is strictly ascending
once the range form `^\[43-47\]^` (Table 1 and Section 4.1) is expanded. In the `.docx` the same
holds independently: 96 superscript runs, all of them citations, expanding to 1..54 ascending, and
the reference-list paragraphs run `[1]` to `[54]` in order ahead of the Appendix A heading.

`response-to-reviewers.md` carries 19 markers across lines 42, 43, 48, 178 and 193. Each was
resolved against the current list:

- `:42` EPG `[42]` -> HM Government (2022) Energy Price Guarantee. Correct.
- `:43` MSC `[41]` -> Ofgem (2022) Market Stabilisation Charge decision. Correct.
- `:48`, `:178` NAO `[1,2]`, BEIS `[5]`, PAC `[6]`, Citizens Advice `[7]`, Oxera `[8]`,
  Littlechild `[9]`. All correct.
- `:193` `[39]` -> Ofgem State of the market, and its URL is on the transparency-document path as
  the line claims; `[49]` -> Wikipedia, and the entry reads "29 spells from 28 distinct pages" as
  the line claims; `[36,37]` -> Holford, Laird and Olivier. All correct.

`cover-letter.md` contains zero reference markers.

## 3. Numbers in both letters against the manuscript. PASS.

Every numeric token in `response-to-reviewers.md` was extracted and matched against
`MANUSCRIPT.md` and `RESULTS.md` after normalising `$a \times 10^{b}$` to `aeb`. Two tokens do
not appear in the manuscript: 9.42 and 11.80. Both are correct absences, since the lines that
carry them say those figures are retired and never quoted as a gradient; 11.80 survives in
`RESULTS.md` as the audit record of the retired value.

Spot-verified at statement level, all exact: 2.73 (1.95 to 3.82); 3.03; 0.90 (0.51 to 1.57);
MDE 2.98; 33 deletions, above 1.6 in all, 7 at p >= 0.05; own deletion 1.66 (1.23 to 2.25,
p = 8.9e-4); 17.6 and 23.2; 51.0%; 5.57%; 113 remaining months; 1.1e-15 over 7,260 and 1.7e-17 /
2.6e-20 over 114; argmin September to November 2021 at rate ratio 27.3; AIC 91.3 against 106.0,
change 14.7; 2.73 to 5.69; interaction 1.65 (1.28 to 2.13, p = 1.2e-4); 70.4/76.1 and 73.9/82.9
cap-era; 7.6 AIC matched, 11.0 with the dummy nowhere; chi-square 8.63 p = 0.0033 and 9.85
p = 0.0017; mu-weighted correlation 0.97; 0 of 2,000 and 53.2%, median 3.15, joint range 6 to 24;
alpha 0.49, 2.79 to 3.18; HAC p = 7e-14; L1b 1.16 p = 0.42, L2b 1.18 p = 0.27, HAC p = 0.089,
bootstrap 1.09 to 9.04; lag-1 autocorrelation 0.17 to 0.18; HC0 coverage 91%; clipped 3.31/3.76,
split 2.53/2.88 and 0.25; margin range -4.21 to +1.95, negative in 22 of 40; R-squared 0.51 and
49%; Figure 3 2021 Q4 point 17.95 -> 10.61, quoted as about 18 to about 11; S(10y) knife-edge and
Solarplicity 10.12 years; 18/18 referee values agreeing; 975 / 976 / 925, 50.44, 7.6 and 12.4;
+499 and +1,316; 3,371 and 4,059.

`cover-letter.md` in full: every number reproduces, the title is byte-identical to
`MANUSCRIPT.md:1`, 10 hyphens, zero dashes.

## 4. Withdrawal sweep, whole workspace including code/ and data/processed/. PASS.

Independent sweep over every `.md`, `.py`, `.csv`, `.json`, `.txt` outside `.venv`, on sixteen
patterns drawn from the adjudication's withdrawal list. Every hit in a live pipeline file or a
submission deliverable is one of: a sentence recording that the claim is withdrawn, retired or not
licensed; a sweep-pattern definition inside `code/v2/98_document_checks.py` and its JSON output; a
literature reference to the journal *Energy Economics* in reference entries `[20]`, `[21]`, `[23]`;
or a coincidental float in a data column (`11.803353` in `data/processed/monthly_panel.csv`, a
computed value and not a claim). No live surviving instance of the withdrawn causal title,
"kills unhedged retailers", "a precise zero", "a precise null", "no hazard signal", "crisis window
entirely", the cohort or frailty reading, "pool was empty" bare, "depletion of susceptibles",
"not a collinearity artifact", "cap-squeeze" as live terminology, 9.42 or 1.66-to-1.68, bare
"6.4 AIC", bare "within 50 GBP/yr", or the early-warning proposal.

Adjudication item 8 is complete: `README.md:1` and `:3` carry the current title, `README.md:9`
discloses the withdrawn framing, `code/01_download.py:2` carries the current title,
`audit/AUDIT.md:83` marks the "kills" title withdrawn, `cover-letter.md` is clean.

`code/v2/98_document_checks.py` section 2 agrees: 0 surviving instances on every pattern except
"cap-caused title", whose 5 hits are the verbatim titles at the head of the three archived red-team
referee reports, which legitimately keep their original wording.

## 5. Internal agreement of title, keywords, abstract, results, discussion, conclusion. PASS.

Title, abstract opening and Highlight 1 all name the verified census of 56 (51 domestic). Keywords
match the mechanism the paper now claims. Abstract 17.6 / 51.0% / 5.57% / 113 months / 1.1e-15
match Table 2 and Section 6.1; the conclusion's "17.6 to 23.2-fold" is the dual convention both
rows of Table 2 carry, not a contradiction. HR 2.73 in the abstract matches Table 3, Section 6.2,
Section 7.1's "2.7 to 3.0-fold" and the conclusion. The 33-deletion family, the MDE 2.98, the
14.7 AIC exposure reading and p = 1.2e-4 are stated identically in the abstract, Highlights 4
and 5, Sections 6.2, 6.3, 6.4, 8 and 9. Section 7.5 and Section 8 bound the cap claim exactly as
Section 6.3 concludes. Adjudication items 5, 6 and 7 are all in place: matched-parameter 7.6 AIC
in Section 6.3, 50.44 in Section 6.4 and the Figure 3 caption, Table 5's caption stating the
column is a count, and the 2.0 AIC discrimination limit in Section 8.

## 6. The .docx. PASS.

Parsed from the XML, not from a converter. 865 paragraphs, 1502 runs.

| Invariant | Value |
|---|---|
| OMML `m:oMath` | 125 |
| Tables | 12 |
| Images | 3 |
| Superscript runs | 96, all citations, zero non-citation superscripts |
| `footnoteReference` / `endnoteReference` | 0 / 0; `footnotes.xml` and `comments.xml` hold no text |
| Author block | paragraphs 1 to 3 only, BodyText, centred, no duplicate |
| Italic runs | 0 |
| Bold runs | 51, headings only; 3 explicit bold-off |
| Fonts in `document.xml` | Times New Roman, 4506 of 4506 |
| Colours | 000000, 1502 of 1502 |
| Sizes | 32 once (title), 24 for the other 1501 |
| Em dashes / en dashes | 0 / 0, in both the text and the raw XML |
| Minus signs (U+2212) | 61 |
| Hyphens | 993 |

Title centred at `ind left=right=1134` twips, which is 2 cm; Abstract heading and body at 567
twips, 1 cm; body paragraphs justified (`jc=both`); headings 12 pt bold left. All 1502 runs carry
explicit rFonts, colour and size, so the 24 runs that inherit `VerbatimChar` are overridden to
Times New Roman 12 pt black and no monospace reaches the page; the residual pandoc highlight
colours in `styles.xml` are unused definitions.

Hyphens are preserved exactly. `MANUSCRIPT.md` carries 1216, of which 162 are markdown table
separator rows, 12 horizontal rules, 10 front matter, 39 inside `$...$` math. Prose hyphens
993 against the `.docx`'s 993, delta 0. Hyphenated-word inventories match; the three apparent
differences are the excluded front-matter token and two table-cell concatenations produced by
the extractor.

Content: word-level diff of `MANUSCRIPT.md` against the extracted `.docx` text gives a similarity
of 0.99855 with 25 diff blocks, every one of them a LaTeX-versus-OMML rendering artefact
(`max`, `log N`, `y_q`, `N_q`, `exp`). No prose difference, no duplicated long paragraph, one
`sectPr`. `a2_composition.py` is in the availability statement in both files.

## 7. No new defect from this pass, and two survivors. FAIL.

No defect was introduced by this pass. That breaks the run: pass 1 and pass 2 each introduced one,
this one introduced none, and the `.docx` rebuilt by surgical XML edit is intact on every
invariant. The seven fixes the close-out report claims at `:63`, `:69`, `:78`, `:113`, `:157`,
`:166` and `:169` were each re-checked against the manuscript and each is accurate, including the
Bulb line at `:78`, which now describes what Sections 3.3, 4.1 and the Table A1 caption actually
carry without asserting either range as the recorded one.

Two defects survive, neither of them new, neither previously flagged by any pass. Both are in
`manuscript/response-to-reviewers.md` and both are the class the third pass existed to close: a
described manuscript change that the named section does not contain.

**DEFECT 1. `response-to-reviewers.md:42`** (Referee 1, MAJOR 3) ends: "Section 7.1's incidence
statement is corrected to note the 2022 to 2023 transfer was substantially taxpayer-funded."
Section 7.1 is a single paragraph, `MANUSCRIPT.md:329`. It contains zero occurrences of "Energy
Price Guarantee", "subsidy", "reimburs" or "2022 to 2023". Its one "taxpayer" is the Bulb
administration, a different fact, and its incidence statement covers August 2021 to February 2022,
which closes eight months before the EPG begins. The EPG correction is real but lives entirely in
Section 3.5 (`MANUSCRIPT.md:116`), which is where the 3,371 and 4,059 GBP/yr totals are said never
to have been retail prices and where supplier revenue is described as the allowance topped up by
public subsidy. The only "2022 to 2023" anywhere in Section 7 is at `:339`, in Section 7.3, about
Ofgem's financial-resilience decisions. Fix: point the sentence at Section 3.5 and describe the
correction that is there, or drop the clause.

**DEFECT 2. `response-to-reviewers.md:44`** (Referee 1, MAJOR 3): "The April 2017 prepayment
safeguard cap is added as an institutional fact bounding the pre-cap baseline (Sections 3.5, 8)."
"prepayment" and "safeguard cap" occur exactly once in the whole manuscript, at
`MANUSCRIPT.md:116`, Section 3.5. Section 8 (`:349` to `:364`) contains no occurrence of
"prepayment", "safeguard", "April 2017" or "pre-cap". Fix: cite Section 3.5 alone, or add the
bounding sentence to Section 8 and leave the citation.

Neither defect touches a number, a certified claim, the `.docx`, the cover letter or the
manuscript itself. Both are one-line edits to a single file, with no rebuild required.

## 8. Also noted, not blocking

- `code/v2/98_document_checks.py` section 1 is stale in the same way the close-out report already
  recorded for section 3. Its hardcoded prints still assert that Table 4's caption claims
  "Single-covariate models" (it no longer does, and the script's own test returns False on the
  line above), that the race is not at matched parameter count (Section 6.3 now prints it at
  matched counts), that Table 5's caption calls the column a share (it now calls it a count), and
  that "within 50 GBP/yr" is false (the manuscript now says 50.44). Diagnostic staleness in an
  audit script, not a manuscript defect, but it will mislead the next reader who runs it.
- The internal manuscript inconsistency on the NAO Bulb count stands as the close-out report
  describes it: Section 3.3 attributes 1.5 million to the NAO, Section 4.1 and the Table A1
  caption attribute 1.5 to 1.6 million to the NAO. Certified manuscript content, left alone, and
  the response letter no longer asserts either range as the recorded one.
- Em and en dashes remain in `audit/AUDIT.md` and `BLOCKERS.md`. Not journal-facing.
- The Energy Policy abstract cap is unverified at source. See section 1 above.

## 9. What must happen before the portal

1. Fix `manuscript/response-to-reviewers.md:42` and `:44`. Two one-line edits, described above.
2. Optional, cheap: verify Energy Policy's abstract word limit and either keep or drop the
   "250 cap" wording at `:166`; refresh section 1 of `code/v2/98_document_checks.py`.

**still_submission_ready: false.** Closer than any previous pass: the abstract blocker is gone,
the `.docx` is clean on every invariant, the withdrawal sweep is clean, all 54 reference markers
resolve, every number in both letters reproduces, and this pass introduced nothing.

---

# Envelope pass, 2026-08-07

ENVELOPE VERIFIER. Made none of these repairs. Every check scripted against the files on disk;
no number below was read off a report. Sources: `attacks/ENVELOPE-CHECK.md`, `code/v2/a7.log`,
`code/v2/a7_out.json`, `manuscript/MANUSCRIPT.md`, `manuscript/UK02.docx` (unzipped, every
`word/*.xml` parsed run by run and paragraph by paragraph), `manuscript/response-to-reviewers.md`,
`manuscript/cover-letter.md`, `manuscript/visual-abstract.py` and the rendered
`visual_abstract.png`, `RESULTS.md`, `README.md`, `code/`, `code/v2/`, `data/processed/`,
`03-journals/SUBMISSION-FACTS.md`. Shared venv, no git, no subagents, no re-estimation.

**Verdict: 4 of 7 checks pass. NOT submission ready. Three new defects, one of them systemic
across the manuscript, the .docx, the response letter and the graphical abstract.**

## 1. The envelope finding in the manuscript and the .docx. FAIL.

Present, and mostly well done. The space is defined in a new Section 5.5 paragraph (6,640 product,
8 degenerate, 6,632 admissible, 6,393 computable, 168 and 71 skip reasons), Section 6.2 gives the
true extremes 0.16 and 3,469 each beside its winning cell and explicitly refuses both as bounds,
Section 8 and Section 9 carry the space, the Table C2 caption calls the 33 the deletion axis rather
than the family, and `a7_envelope_space.py` is in the availability statement. All of it is in the
`.docx`: `6,632`, `1.53 (1.16 to 2.02)`, `1.50 (1.02 to 2.22`, `106 of the 504`, `3,469`,
`0.16 (SOQ`, `a7_envelope_space.py` and the certified 2.73 clause all match on exact string.

**DEFECT 1. The 1.53 is attributed to the wrong space in eleven places, and the manuscript
contradicts itself.**

Ground truth, read out of `code/v2/a7.log` and `a7_out.json`, not out of the attack file:

| Sub-space | identified cells | least-favourable identified | winning cell |
|---|---:|---|---|
| Full 6,632-cell space | 6,039 | **1.5013** (1.02 to 2.22), p 0.041 | SOQ, signed, dummy **out**, Poisson, drop 2020Q4 to 2022Q1 |
| A3's 33 by every form, family, dummy, offset (504 fits) | 398 | **1.5013** (1.02 to 2.22), p 0.041 | the same cell |
| Dummy **in**, inside the 33 | 210 | **1.5281** (1.16 to 2.02), p 0.00276 | SOQ, clipped, dummy in, Poisson, drop 2021Q3 to 2022Q2 |

1.53 is the minimum of the third row only. It is quoted as the minimum of the first row in
`MANUSCRIPT.md:18` (abstract), `:25` (Highlight 4), `:46` (Section 1), `:258` (Section 6.2 closing
claim, "over the paper's own specification space"), `:357` (Section 8), `:373` (Section 9),
`response-to-reviewers.md:5`, `:119`, `:191`, and `visual-abstract.py:177` with the rendered PNG;
and as the minimum of the second row in `MANUSCRIPT.md:621` (Table C2 caption). Every one of those
is in the `.docx` where it belongs to the manuscript.

Only two sentences in the whole workspace state it correctly: `MANUSCRIPT.md:256` and the letter's
addendum item 4 at `:19`, both of which give 1.50 over the whole space and 1.53 under the dummy-in
restriction.

That makes Section 8 and Section 6.2 flatly inconsistent inside the same document, on the same
criterion, over the same named space:

> 6.2: "The decision-relevant statistic is the least-favourable estimate whose 95% interval still
> excludes 1.0. Over the whole space that is 1.50 (1.02 to 2.22, p = 0.041)"
> 8: "Over the 6,632-cell space ... the least-favourable estimate whose interval excludes 1.0 is
> 1.53 (1.16 to 2.02)"

There is no reading on which both are right, and the error runs in the favourable direction. Most
of the eleven name the winning cell, so an attentive referee can reconstruct the restriction, but
Highlight 4, the Section 9 sentence and the graphical-abstract annotation name no restriction at
all: the annotation reads "All 6,632 specifications: least-favourable identified estimate 1.53".
This is the same class of error the pass existed to remove, a sub-space statistic presented as the
space statistic, reintroduced one level down.

Fix, and it is a small one. Either quote 1.50 with its cell wherever the 6,632 is named and keep
1.53 for the dummy-in read as Section 6.2 already does, or write "under the cap dummy Section 5.1
requires" into each of the eleven. The Table C2 caption needs the 504 figure corrected to 1.50 the
same way. The abstract wording recommended by `ENVELOPE-CHECK.md` Section 5 carries this
imprecision itself, so the attack file's recommendation is not a defence.

Everything else in this check passes. No sentence quotes a single cell's interval as a bound over
specifications: 0.16 and 3,469 are printed with their cells and refused as bounds in the same
sentence, the star metric is left in the attack file as the repair report says, and the five
excluded joint refits (9.42, 2.53, 5.69, 1.19, 0.71) are printed in Section 6.2 and flagged in
Section 8, all five reproducing against `a7_out.json` to the digits printed.

## 2. Every defect from every dated pass still closed. PASS.

Scripted string checks over `MANUSCRIPT.md`, the reconstructed `.docx` body text, and both letters.

| Pass | Defect | State |
|---|---|---|
| 1 | response letter asserts three withdrawn claims | closed |
| 1 | Section 7.1 attributes all 26 failures to a cohort | closed, zero hits on either phrase |
| 1 | duplicate author block | closed, block is paragraphs 2 to 4 only |
| 1 | cover letter hyphens stripped | closed, 10 hyphens, title byte-identical |
| 1 | Section 6.4 convicts Section 3.4 | closed, zero hits |
| 1 | visual abstract panel 3 inverts the claim | closed, title reads "Hazard rises as the margin falls (SOQ)" and the curve descends |
| 1 | four minors (artifact, parenthesis, fifteen orders, trough rate) | all closed |
| 2 | false abstract length told to the editor | closed, see check 5 |
| 3 | letter `:42` cites Section 7.1 for an EPG correction not there | closed, and properly |
| 3 | letter `:44` cites Section 8 for the prepayment cap | closed |

Pass 3 defect 1 was closed by doing the work rather than by moving the citation. Section 7.1 now
contains "Energy Price Guarantee", "2022 to 2023", "taxpayer-funded" and a cross-reference to
Section 3.5, and the new sentence introduces no fact Section 3.5 and reference `[42]` do not
already carry. Pass 3 defect 2 was closed the cheap way: `response-to-reviewers.md:46` now cites
Section 3.5 alone, and Section 8 still contains no occurrence of "prepayment", "safeguard" or
"April 2017", which is now consistent. Nothing reopened.

## 3. Withdrawal sweep, whole workspace. FAIL.

Sixteen patterns plus nine envelope-specific ones over every `.md`, `.py`, `.csv`, `.json`, `.txt`
and `.log` outside `.venv`, plus the `.docx` body text reconstructed from `document.xml`, plus
`figures/` and `data/processed/`.

Clean in `MANUSCRIPT.md`, `UK02.docx`, `README.md`, `code/`, `data/processed/`, `results/` and the
figures. Every surviving hit was read in context and is legitimate: a phrase quoted in order to be
withdrawn (`response-to-reviewers.md` addendum items 1 and 2, and its quotation of its own
"within the 250 cap" in order to retract it), a verbatim referee heading (`depletion of
susceptibles`, `Not a collinearity artifact` as a MINOR title), a corrective sentence
(`MANUSCRIPT.md` on "the entrant pool was empty by 2022 Q1" restated as N <= 40, and on the
retired 6.4 AIC), or a search pattern inside `code/v2/98_document_checks.py`. The repository's own
sweep returns 0 surviving instances on five of six patterns and 5 on the cap-caused title, all
five in the archived `manuscript/red-team/` reports, which correctly keep their original wording.

**DEFECT 2. `manuscript/cover-letter.md` was not swept, and it still states the withdrawn scope.**

Line 10, the paragraph that carries the paper's headline to the handling editor:

> "That gradient was stress-tested by deleting the crisis window, and because there is no single
> such window the paper reports the whole family: across all 33 contiguous three to eight quarter
> deletions containing 2021 Q4 the point estimate stays above 1.6, and 7 of the 33 leave it
> insignificant, so the sign is stable outside the episode and the significance is not."

No mention of the covariate form, the count family, the cap dummy, the 6,632-cell space or the
1.53. "the whole family" is exactly the phrase the envelope check retired, and over those same 33
deletions 85 of 504 fits fall below 1.6 and 15 below 1.0. The file's mtime is 10:41; the abstract,
Sections 1, 5.5, 6.2, 7.1, 8, 9, the Table C2 caption, the response letter, the visual abstract and
the `.docx` were all rewritten between 14:04 and 14:10. The repair report's claim that "no unscoped
'stays above 1.6' claim survives anywhere in the letter" is true of
`manuscript/response-to-reviewers.md` and false of the cover letter, which is the first document
an editor opens.

Noted and not charged: `RESULTS.md:14` and `:123` carry the same unscoped statement. Rev 4 predates
the envelope work, the response letter now says so in terms at `:5`, and the repair report lists it
under not_fixed. A Rev 5 carrying the enumeration would close it properly.

## 4. Numbers and reference markers in both letters against the manuscript. FAIL.

Every numeric token in `response-to-reviewers.md` was extracted, normalised for `\times 10^{}`
notation and thousands separators, and matched against `MANUSCRIPT.md`. Seven do not appear there:
`249`, `250`, `303`, `315`, `93` and `11.80` and `3.6e-06`. Six are correct absences (the
self-referential abstract-length arithmetic at `:170`, and the retired joint value the same line
says is retired); `3.6e-06` is the manuscript's `$3.6 \times 10^{-6}$` under a different rendering.
`cover-letter.md` has zero unmatched tokens and zero reference markers, and its title is
byte-identical to `MANUSCRIPT.md:1`. Reference markers in the response letter resolve as the third
pass recorded, and `[42]` at `:44` now has a live consequence in Section 7.1 to point at.

The failure is not arithmetic. `response-to-reviewers.md:5`, `:119` and `:191` carry defect 1, and
`:5` and `:119` contradict the same letter's own addendum item 4 at `:19`, which states 1.50 over
the whole space correctly. `cover-letter.md:10` carries defect 2. A letter that disagrees with its
own addendum, and a cover letter that disagrees with the abstract it introduces, are both the class
of defect this file has recorded at every pass.

## 5. Abstract word count and the cap. PASS on its terms.

`response-to-reviewers.md:170` states 315 on the strictest convention (every whitespace-separated
token, each symbol inside the four inline equations counted) and 303 counting each inline equation
as one word. Recomputed from `MANUSCRIPT.md`: **315** and **303**. Exact, both conventions, and the
four inline equations and the 66-word growth attribution are correct. The `.docx` abstract is the
same text as the markdown abstract; the only word-level differences are the four OMML equations,
which carry no `w:t` runs.

No cap is asserted. The unsourced "within the 250 cap" is withdrawn in terms and the letter now
asks the editor for a limit rather than guessing one, which is the right branch. See check 7 for
what replaced it.

## 6. The .docx. PASS.

Parsed from the XML, not from a converter. 868 paragraphs, 1,538 runs.

| Invariant | Value |
|---|---|
| Fonts | Times New Roman, 1538 of 1538 |
| Colours | 000000, 1538 of 1538 |
| Sizes | 32 half-points once (title), 24 for the other 1537 |
| Superscript runs | 97, every one matching `[n]`, `[n,m]` or `[n-m]`; zero non-citation superscripts |
| `footnoteReference` / `endnoteReference` | 0 / 0; `footnotes.xml` holds only the two separators, no text |
| Author block | paragraphs 2 to 4 only, BodyText, centred, no duplicate |
| Italic runs | 0 |
| Bold runs | 51, all inside Heading2 (17) and Heading3 (34); none in body prose |
| References | 54 entries, contiguous `[1]` to `[54]`, first-appearance order strictly ascending 1 to 54 with ranges expanded, cited set equals listed set |
| Reference list position | paragraph 336, ahead of Appendix A at 391 |
| Title | Heading1, `jc=center`, `ind left=right=1134` twips = 2.00 cm, 16 pt |
| Abstract | heading and body at 567 twips = 1.00 cm, body `jc=both` |
| Headings | 52, all 12 pt bold left except the title and the centred Abstract heading |
| Body | 129 long prose paragraphs, all `jc=both`, none unjustified |
| OMML equations / tables / images / sectPr | 134 / 12 / 3 / 1 |
| Em dashes / en dashes | 0 / 0 in the text and 0 / 0 in the raw `word/*.xml` |
| Hyphens | 1,039 against 1,042 expected from manuscript prose; hyphenated-type inventory identical bar the excluded front matter |
| Minus signs U+2212 | 22 in text, 62 in raw XML, all equation and negative-margin content |

Word-level similarity of `MANUSCRIPT.md` against the extracted text is 0.98121 over 167 diff
blocks, only four of them longer than six words: the front-matter target-journal line, which is
correctly excluded, and three display equations that render as OMML. The superscript count rose 96
to 97 with the new `[42]` in Section 7.1; the OMML count rose 125 to 134 with the new inline
`p \geq 0.05` and `p = 0.0028` terms. The converter did raise the citations itself, confirmed after
the rebuild rather than assumed.

## 7. New defects from this pass. THREE.

Defects 1 and 2 above are both new and both introduced by this pass. The third:

**DEFECT 3. `response-to-reviewers.md:170` replaces one unsourced publisher claim with another.**

> "The journal's guide for authors was read in full and states no abstract word limit, and we found
> no other publisher record of one".

Nothing on disk supports the first clause. `03-journals/SUBMISSION-FACTS.md:127` records a full
read of Energy Policy's guide for authors (56,182 characters) but scoped to fee terms, and states
only that it found zero occurrences of "submission fee", "USD" and "non-refundable". No abstract
limit is recorded anywhere in `03-journals/`, no cached copy of the guide exists in the repository,
and a direct fetch of the guide returns HTTP 403, as it did for the third pass. The repair note is
candid about this internally ("I did not have a live publisher source in this pass"), but the
letter tells the editor the guide was read and says what it contains. An editor can check that
claim against their own instructions in one click, which is the same exposure the 250 cap created.
Fix: say what the repository can support, that no abstract limit could be sourced, and drop the
assertion about what the guide states.

Minor, not blocking. `attacks/ENVELOPE-CHECK.md`, written this round, carries 14 em dashes and 11
en dashes against a house rule of zero in any file written. It is an attack record rather than a
deliverable, so it sits with `audit/AUDIT.md` and `BLOCKERS.md` in the standing treatment, but it
is a new file, so the rule reached it when it was written. Its dated postscript is accurate: every
edit it lists is present in `MANUSCRIPT.md`, and no number in that file was altered.

Nothing else broke. All Python in `code/` and `manuscript/` compiles, the certified 2.73 clause is
present and unstrengthened in both files, 2.73 as "the least-favourable of the 16 full-sample
cells" reproduces (16 cells, min 2.7299, max 4.8343), and the three registered family statistics
(1.6103, 7 of 33, 21.2%) still reproduce to the digit.

## 8. What must happen before the portal

1. Correct the eleven 1.53 attributions. Quote 1.50 (1.02 to 2.22, p = 0.041) at SOQ, signed form,
   dummy out, Poisson, 2020 Q4 to 2022 Q1 deleted wherever the 6,632 is named, and keep 1.53 for
   the dummy-in read the way Section 6.2 already writes it. Table C2's caption needs the 504 figure
   corrected the same way. Rebuild the `.docx` and regenerate the visual abstract.
2. Sweep `manuscript/cover-letter.md`. Scope the 33-deletion sentence and add the space and the
   least-favourable identified estimate, so the cover letter and the abstract say the same thing.
3. Fix `response-to-reviewers.md:170`. State that no abstract limit could be sourced; drop the
   assertion about what the guide for authors says.

Optional and cheap: a RESULTS.md Rev 5 carrying the 6,632-cell enumeration, which would also close
the unscoped floor at `:14` and `:123`.

**still_submission_ready: false.**
