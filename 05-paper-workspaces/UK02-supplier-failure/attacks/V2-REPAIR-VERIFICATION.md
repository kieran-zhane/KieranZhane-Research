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
