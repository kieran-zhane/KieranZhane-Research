# UK-1a, adversarial protocol v2: REPAIR VERIFICATION

Written 2026-08-07 by the VERIFIER, who made none of the repairs under review.
Target journal Data and Policy. Every check below was scripted rather than read for.

Objects checked: `manuscript/MANUSCRIPT.md`, `manuscript/UK01a.docx` (unpacked to
`word/document.xml` and text-extracted paragraph by paragraph), `README.md`,
`RESULTS.md`, `manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`,
`attacks/ATTACK-REGISTER-V2.md`, `code/*.py`, `code/v2/*.py`,
`manuscript/visual-abstract.py`, `figures/`, `results/v2_a3.json`, `results/v2_a5.json`,
`results/v2_a6.json`, `results/v2_a8.json`, `results/v2_a9.json`,
`results/v2_results.json`, `data/processed/03_analysis_stats.json`.

**Verdict: NOT submission ready.** All eleven required changes were made, in both the
markdown and the .docx, and the arithmetic reproduces. Three things block the portal: a
withdrawn claim survives in the pipeline the paper promises to archive with a DOI, the
title and keywords still assert a direction the repaired abstract now disclaims, and the
cover letter states the headline odds ratio against the wrong reference band.

---

## 1. Required changes (V2-ADJUDICATION section 10): 11 of 11 made

Each probe was run against the markdown and against the extracted .docx text
independently; both counts had to agree.

| # | Required | md | docx | Result |
|---|---|---|---|---|
| 1 | drop "precisely estimated" | 0 | 0 | MADE. Replaced by "a large and wrong-signed effect" |
| 2 | abstract "monotone" becomes an endpoint statement | 1 | 1 | MADE. "from band A to band F, rather than as a monotone ordering across every band" |
| 3 | IP label and migration direction restated, A3 substituted | 4 | 4 | MADE. "2.518 to 0.703" in abstract, impact statement, section 1, contribution 2, conclusion; "the direction of migration is not measured here" present; section 6.2 carries both limits; Figure 5 caption points to 6.2 |
| 4 | withdraw the three-address decomposition | 0 | 0 | MADE. No "M4x1" and no "three addresses out of 2.7 million" anywhere in the manuscript; the Table 7 row is gone; the withdrawal is recorded in place at the end of 6.4; A3 leave-self-out substituted in contribution 2 and the conclusion |
| 5 | withdraw "points away from an energy-operating-cost channel" | 0 | 0 | MADE. MDE 1.633 and band E 1.247 printed in 7.6, null called underpowered, echoed in the conclusion |
| 6 | 51-point grid, N = 4 row, band F maximal at N = 5, N = 1 least favourable | 1 | 1 | MADE. Table 12 N = 4 row 141,398 / 1,241 / 0.454 (0.007) / 1.875; "band F is at its maximum over all fifty-one grid points at exactly the chosen N = 5"; "p = 0.043" at N = 1; "evidence-based rather than tuned" gone |
| 7 | section 6: band A nowhere distinguishable from 1.0 | 1 | 1 | MADE. Section 6 opens with 2.518 (p 0.092) to 0.703 (p 0.357) and states the mechanism rests on point estimates against a placebo |
| 8 | README: remove Rev 1 numbers and stale status line | 0 | n/a | MADE. "G2 (results-real)" gone, status now G5 with v2 repairs; 2.62 / 0.53 / 1e-77 / 148,594 / "Attenuation is monotone" survive only inside an explicit "Withdrawn claims (do not reinstate)" section |
| 9 | new robustness rows: A5 vintage, A6 ladder and refilter, A3 screen | yes | yes | MADE. Table 13 rows M1v1/M1v2/M1v3/M1r; new Table 10 with nine clustering levels; section 6.4 carries the leave-self-out sweep and placebo |
| 10 | register amendment to A3's second trigger | yes | n/a | MADE. `ATTACK-REGISTER-V2.md` section 5, Amendment 1, re-specifies the trigger at the k minimising band A and excludes removals under 100 firms or zero events; verdict unchanged |
| 11 | Table 8 band A rate 0.705 | 2 | 2 | MADE. "0.706" appears nowhere outside the RESULTS.md correction note |

## 2. Withdrawal sweep: one failure

The whole workspace was walked for the distinctive numbers and phrases of every withdrawn
claim, the .docx included. Clean in `MANUSCRIPT.md`, `UK01a.docx`, `README.md`,
`RESULTS.md`, `cover-letter.md`, `response-to-reviewers.md`, `code/04_figures.py`,
`manuscript/visual-abstract.py` and both regenerated figures. Hits in
`manuscript/red-team/referee-*.md` are the historical referee reports quoting the draft
they reviewed, and hits in `code/v2/a2_monotone.py` are the docstring of the attack on the
claim: both are audit trail and pass.

**FAILURE. `code/03_analysis.py` asserts the untested label and the untested direction as
measured, with no withdrawal marker.**

- line 87: "the outcome moved the regressor (reverse causality), not the reverse."
- lines 496 to 502: "The corrected mechanism, **measured here**: ... (b) the peak stratum
  is insolvency practitioners' offices (reverse causality: failed firms' registered
  addresses migrate to the practitioner on appointment), not formation agents".
- lines 610 to 612 still fit `M4x1 open insolvency, ALL T1 minus the 3 largest band-A IP
  addresses` from a hand-written `top3_band_a` list, with no note that the row is
  withdrawn. `RESULTS.md` marks the row WITHDRAWN; the code that produces it does not.

This is the defect the adjudication raised against `README.md` in its section 7, in the
same words: withdrawal under protocol v2 is repository-wide, and the manuscript's Data and
code availability section promises "A versioned public archive of the code with a citable
DOI will accompany the submission". As things stand that archive contradicts the abstract.
No file in `code/` contains the string "withdrawn" in any case.

## 3. No new claims: two unlicensed assertions

The certified set is C1, C3's channel, C4, C5, C6, C7. C2 is WEAKENED. C3's institutional
label, C3's temporal order and C8 are UNTESTED.

**3a. The title and the keywords assert C3's temporal order, which the abstract now
disclaims.** Title: "how address concentration **and reverse causality** invert effect
estimates in firm-to-premises data linkage". Keywords: "registered office; **reverse
causality**; corporate insolvency". Nine lines below, the abstract says "the direction of
migration is not measured here", and section 6.2 says "the direction is not measured", and
the conclusion says "we do not claim it as measured". The register's own note on C3 reads:
the paper "may not say the direction was measured here". The repair created the
contradiction by adding the disclaimer without touching the title; the adjudication's
change list did not name the title, so this is a residual rather than a missed item, but a
referee reads the title first and the disclaimer fourth. The cover letter carries the same
title.

**3b. The placebo is quoted at its most favourable draw.** A3's event-matched placebo at
k = 6 is twenty draws running 2.77384 to 2.78880 (p05 2.77398, p95 2.78393,
`results/v2_a3.json`). Section 6.4 states this correctly: "leaves band A between 2.774 and
2.789". The abstract, the impact statement, section 1, contribution 2, the conclusion,
`README.md` and the cover letter instead say the placebo "moves it to **2.789**", which is
the maximum of the twenty draws stated as the value. The direction of the error is against
the paper's own interest in honesty and in favour of its contrast: the conservative
endpoint is 2.774. Five instances in the manuscript, one in README, one in the cover
letter.

Nothing else got stronger by losing a neighbour. The abstract was checked sentence by
sentence; sentences 2, 4, 7 and 8 are the repaired ones and each is inside its licence.
"We measure the channel" is C3's channel, certified. "The inversion is not driven by these
mega-agents" is Table 6, certified. "It collapses under address clustering while the
filtered model survives" is C4, certified.

## 4. Style and build: clean

- **Dashes.** Zero em dashes and zero en dashes in `MANUSCRIPT.md`, in the .docx text, in
  `README.md`, `cover-letter.md`, `response-to-reviewers.md`, `ATTACK-REGISTER-V2.md`,
  `visual-abstract.py` and `04_figures.py`. The thirteen U+2212 in the .docx are all
  mathematical minus signs inside exponents and OMML. `RESULTS.md` holds seven U+2212, five
  of them negative numbers in the composition table and two used as label separators; it is
  the audit trail, not a submission file.
- **Fonts and colour.** `word/document.xml` names exactly one font, Times New Roman, and
  exactly one colour, 000000.
- **Layout.** Title centred, 32 half-points (16pt), indent 1134 twips (2cm). Author block
  Kieran Zhane / Independent Author / kieranzhane@gmail.com, centred, 12pt. Abstract
  justified at indent 567 twips (1cm). Body 12pt justified throughout (174 justified
  paragraphs); every non-body size in the file is 24 half-points except the title.
- **Emphasis.** 55 bold runs in the .docx, all 55 of them headings, listed and checked one
  by one. 33 italic runs, all journal and book titles inside the reference list. Zero
  italic and zero bold spans in the markdown body.
- **References.** 46 entries, numbered 1 to 46 sequentially. 58 in-text bracket groups
  containing 68 individual markers over 46 distinct numbers, and first-appearance order
  verified with zero violations. No number cited and unlisted, none listed and uncited.
  The reference list precedes the appendix. 58 `vertAlign="superscript"` runs in the .docx,
  matching the 58 bracket groups exactly.
- **Footnotes.** Zero `footnoteReference` and zero `endnoteReference` in the document part;
  `word/footnotes.xml` carries separators only, no content.
- **Build parity.** 93 OMML equations, 5 images, 18 tables. All 55 markdown headings, all
  89 long body paragraphs and all 156 table rows are present in the .docx (the three
  apparent misses are LaTeX and list-marker rendering, checked individually). 15,672 words
  in the .docx body.
- **British spelling.** No American variants. The only flags a broad screen raised are
  "toward" (five times, acceptable in British usage though "towards" is the house
  preference) and "licence/license", which is used correctly in both parts of speech.

## 5. Arithmetic: no error found

Recomputed or matched against the results objects, not against the prose:

- Table 6, all six strata: rates 0.857, 0.916, 1.333, 1.795, 4.945, 0.250; event shares
  5.5, 6.6, 5.8, 14.9, 66.0, 1.1; A/B shares; IP-address event counts. All agree.
- Table 8, all eight rows recomputed from n and events. Band A 20 of 2,835 = 0.7055,
  printed 0.705, correct. n sums to 150,018 and events to 1,332, matching the stated
  sample.
- Table 9 (M1), Table 11 (M4) and all ten rows of Table 13 agree with
  `03_analysis_stats.json`, clustered p-values included.
- Table 10, nine clustering levels: odds ratios, intervals, p-values and cluster counts all
  agree with `v2_a6.json`. Band F standard errors run 0.19153 to 0.20231 against 0.18672
  iid, printed as "0.1915 and 0.2023 against 0.1867 iid". Correct. Refilter n 140,343, band
  F 1.90595 (1.24312 to 2.92221), p 0.003096, printed 1.906 (1.243 to 2.922), 0.0031.
- Table 12 against the 51-point sweep in `v2_a9.json`, including the new N = 4 row
  (141,398 firms, 1,241 events, band A 0.45367 p 0.0070289, band F 1.87473). Section 7.5's
  p-values at N = 6, 7, 8 and the first loss at N = 9 all agree; band F is in fact maximal
  at N = 5 over all 51 points; N = 1 is in fact the least favourable at p 0.043121.
- Section 6.4 against `v2_a3.json`: k = 6 removes 8,881 firms and 7,760 events, leaving
  476,231 and 3,195; band A 0.70278 at p 0.35677; k = 647 removes one firm and no events.
  All arithmetic consistent (485,112 minus 8,881; 10,955 minus 7,760).
- MDE 1.63259 and 1.24654 from `v2_a8.json`, printed 1.633 and 1.247.
- A5: 1.92669 / 2.71905 / 2.03490 and band by decade p 0.76506, printed 1.927 / 2.719 /
  2.035 / 0.765. n 106,436 and 922 events on the 2019-onward arm.
- Abstract's 60.5% is the complement of the 39.46% in the concentration descriptives.
- A/B tilt 23.5 against 20.1, printed as "about 3.4 percentage points". Correct.

No contradiction was found between the abstract and the results object. The one arithmetic
error in the repository is not in the manuscript; see 6a.

## 6. Other problems introduced or left standing

**6a. `cover-letter.md` line 11 states the headline against the wrong reference band.**
"firms at the most efficient premises appear 2.52 times more likely to be in an open
insolvency process than **firms at the least efficient**". 2.518 is band A against band C,
the reference, as the manuscript correctly says ("than firms at band C premises"). Band A
against band F is 2.518 / 0.643 = 3.92. This is the second sentence the editor reads.

**6b. `cover-letter.md` has had legitimate hyphens stripped along with the dashes.** "firm
to premises", "premises level", "mid sized", "wrong signed", "well known", "address
clustered", "office holder", "sole authored". The consequence is that the title as
enclosed, "The registered office artefact: ... in firm to premises data linkage", no longer
matches the manuscript title, "The registered-office artefact: ... in firm-to-premises data
linkage". The house rule bans em and en dashes, not hyphens.

**6c. The abstract is 313 words.** Flagged by the repairer and left. If the portal caps at
250 the cut will re-touch the two new disclaimers, which are the most load-bearing
sentences in the repair, so it should be done deliberately rather than at submission time.

**6d. Section 7.6 quotes iid p-values for the M6 interactions.** "band F by intensity odds
ratio 0.921, p = 0.621; band E 1.084, p = 0.311" are the iid values; the clustered ones are
0.636 and 0.303. Both are null and nothing turns on the difference, but this is a paper
whose thesis is that iid inference is the error, and the sentence does not say which
inference it is using. Two characters of prose fix it.

**6e. Section 2 has a subsection 2.2 with no 2.1.**

## 7. What has to happen before the portal

1. Strike the three assertions in `code/03_analysis.py` (lines 87 and 496 to 502) and mark
   the M4x1 fit withdrawn where it is computed, or delete it.
2. Decide the title. Either drop "reverse causality" from the title and keywords, or state
   in the abstract that it names the institutional reading rather than a measured
   direction. It cannot stand unqualified next to a disclaimer.
3. Replace "moves it to 2.789" with the range, "to between 2.774 and 2.789", in all seven
   places outside section 6.4.
4. Fix the cover letter's reference band, restore its hyphens, and align its title.
5. Optional and cheap: 6c, 6d, 6e.

Items 1 to 4 are text edits. No recomputation is required and no number in the paper
changes. On the evidence of section 5, the manuscript's arithmetic is sound and the
adjudicated repairs are real; what is missing is the last mile of the withdrawal.

---

# SECOND PASS: verification of the repair of the repair

Written 2026-08-07 by the RE-VERIFIER, who made none of the repairs under review.
Every check below was scripted. Objects checked: `manuscript/MANUSCRIPT.md`,
`manuscript/UK01a.docx` (unzipped; `word/document.xml`, `footnotes.xml`, `comments.xml`,
`docProps/*` read directly, and the body re-extracted paragraph by paragraph in run order
with OMML text interleaved), `manuscript/cover-letter.md`,
`manuscript/response-to-reviewers.md`, `manuscript/visual-abstract.py`, `README.md`,
`RESULTS.md`, `BLOCKERS.md`, `attacks/*.md`, `manuscript/red-team/*.md`, `code/*.py`,
`code/v2/*.py`, `data/processed/03_analysis_stats.json`, `results/v2_a3.json`, `figures/`.

**Verdict: NOT submission ready. One blocker.** The four items the first verification
required are all genuinely fixed, in the markdown and in the .docx, and so are the two
cheap residuals 6d and 6e. The withdrawal sweep now reaches `code/` and
`data/processed/`. But 6c was left, the repair made it worse, and it is not the cosmetic
item the previous pass took it for: a submission deliverable states the abstract's length
to the editor, and that statement is now false by 87 words.

## S1. The four required items: all four fixed

| # | Required | md | docx | Result |
|---|---|---|---|---|
| 1 | strike the assertions in `code/03_analysis.py`, mark M4x1 withdrawn | n/a | n/a | FIXED |
| 2 | decide the title and keywords | yes | yes | FIXED |
| 3 | placebo quoted as a range, all seven places | 5 | 5 | FIXED |
| 4 | cover letter reference band, hyphens, title | yes | n/a | FIXED |
| 5a | 6c abstract length | no | no | **NOT FIXED, and worse. See S4.** |
| 5b | 6d section 7.6 inference labelled | 1 | 1 | FIXED |
| 5c | 6e orphan subsection 2.2 | yes | yes | FIXED |

**1.** `code/03_analysis.py` lines 82 to 107 now carry an explicit UNTESTED/WITHDRAWN
block naming both statements: the institutional label (no occupier field on either side of
the join) and the temporal order (one snapshot, no address history). Lines 513 to 532
quote the old reading verbatim and mark it WITHDRAWN as an output of the pipeline. Line
407 repeats the label caveat where the flag is computed. Lines 600 to 613 and 647 to 663
mark `top3_band_a` and the M4x1 fit "WITHDRAWN, retained for reproducibility only", in the
comments and inside the emitted model label. `code/` now holds 9 occurrences of
"withdrawn", all in that file. No computation changed: `IP_MIN_COREGISTRANTS = 3`,
`IP_MIN_INSOLVENT_SHARE = 0.5`, `CONC_BINS` and every `fit_logit` call are untouched, and
all 24 Python files in the workspace parse.

`data/processed/03_analysis_stats.json` parses, holds 13 models, and `models[8]['model']`
is byte-identical to the label string now built in the code. The new
`three_largest_band_A_ip_addresses_note` is present in both. The edit cannot reach the
figures: `04_figures.py` and `visual-abstract.py` select models by the prefixes `"M1 "` and
`"M1 open insolvency"` only.

**2.** The title is identical in four places, character for character:
`MANUSCRIPT.md` line 1, the .docx first paragraph, `cover-letter.md` line 9,
`response-to-reviewers.md` line 3. Keyword is now "co-registrant screening". "reverse
causality" is absent from the title, the keywords, the abstract, the cover letter and
`README.md`. "co-registrants" is the paper's own term, used in the roadmap (line 53) and in
Box 1 item 5 (line 477), so the title introduces no new vocabulary.

**3.** Zero bare "2.789" survives in any deliverable. Every one of the eight placebo
statements now reads "between 2.774 and 2.789 over twenty draws": abstract, section 1,
contribution 2, section 6.4, conclusion, `README.md`, `cover-letter.md`,
`response-to-reviewers.md` (twice). The range reproduces from
`results/v2_a3.json`, `placebo/min_band_A/draws`, 20 values spanning 2.77384 to 2.78880.
The impact statement never carried the number; the first pass's list of five manuscript
instances counted it in error.

**4.** `cover-letter.md` line 11 now reads "2.52 times more likely ... than firms at the
band C reference, and firms at band F, the least efficient, appear protected at 0.64",
matching the manuscript. All eight hyphens the first pass listed are back, plus
`5,734,779-company`, `event-matched`, `Firm-level`, `mega-agent` and `non-domestic`. A
lexicon test, 73 hyphenated compounds of 8+ characters taken from the manuscript and
searched space-separated in every deliverable, returns for the cover letter only the five
noun-phrase forms the manuscript itself also uses unhyphenated. No strip damage remains.

**5b.** Section 7.6 now reads "band F by intensity odds ratio 0.921, address-clustered
p = 0.636 against p = 0.621 iid; band E 1.084, address-clustered p = 0.303 against
p = 0.311 iid". Verified against `03_analysis_stats.json` M6:
`clustered/premises_key/terms/band_F_x_intensity` p 0.6361 against `terms` p 0.6213, and
band E 0.3032 against 0.3105. Present in the .docx with the same labels.

**5c.** Section 2's subsection is now 2.1 Roadmap. Every `Section n.n` reference in
`MANUSCRIPT.md`, `README.md`, `cover-letter.md` and `response-to-reviewers.md` resolves to
a heading that exists: zero dangling references.

## S2. Dashes and hyphens: clean in every deliverable

Counted separately, U+2014 and U+2013 against intra-word U+002D:

| File | hyphens | em | en |
|---|---:|---:|---:|
| `MANUSCRIPT.md` | 605 | 0 | 0 |
| `UK01a.docx` (`document.xml`) | 601 | 0 | 0 |
| `cover-letter.md` | 16 | 0 | 0 |
| `response-to-reviewers.md` | 165 | 0 | 0 |
| `README.md` | 75 | 0 | 0 |

Per thousand words the cover letter now sits at 32, against 38 for the manuscript: in
range, not stripped. The 13 U+2212 in the .docx are the pre-existing OMML minus signs.
`RESULTS.md` holds 7 U+2212 and no em or en dash.

A whole-workspace scan finds em or en dashes only in files that are not deliverables and
that neither pass touched: `manuscript/red-team/referee-{1,2,3}.md` (archived third-party
referee reports, audit trail, correctly untouched), `BLOCKERS.md` (11 em, 8 en),
`references/VERIFICATION-REPORT.md` (31 em), `data/raw/MANIFEST.md` (6 em, 3 en),
`requirements.txt` (1 em). Pre-existing; worth a sweep at some point; not a portal issue.

## S3. Withdrawal sweep over the whole workspace: clean

Fourteen probes (precisely estimated; monotone attenuation; 2.62; 0.53; 1e-77; 148,594;
0.706; 0.522; three-address and M4x1; well-rated A/B agent buildings; points away from an
energy-operating-cost channel; insolvency practitioners' offices; reverse causality; bare
2.789) run over every text file in the workspace including `code/`, `code/v2/`,
`data/processed/`, `results/` and the extracted .docx body.

Every live hit is inside an explicit withdrawal or an audit trail. In `MANUSCRIPT.md` and
the .docx: 0.522 and the three-address decomposition appear only in the withdrawal
paragraph at the end of 6.4; the A/B-building account only in 6.3, which withdraws it, and
in 9.4, which reports it as a corrected error; 2.62 is the primary sample's 2.62% of the
register and the M4r1 row labelled "earlier specification". `README.md`'s hits are confined
to its "Withdrawn claims (do not reinstate)" section. `response-to-reviewers.md`'s are
inside replies that state the withdrawal. `code/03_analysis.py`'s are the new WITHDRAWN
markers. `data/processed/03_analysis_stats.json`'s n = 148,594 is the labelled superseded
Rev 1 spec model and its three-address entries carry the WITHDRAWN note.
`code/v2/a2_monotone.py` and `a4_token_lift.py` hits are attack docstrings stating the
falsification test, not the claim. `code/04_figures.py` line 326 now reads "the population
earlier drafts" rather than naming the title. No figure-generating string asserts a
withdrawn claim; Figure 5's on-image label is "majority-insolvent (IP-signature)", the
measured property, defined in 6.2.

`RESULTS.md` line 61's bare 2.789 sits inside the retained Rev 2 history block, which the
correction banner at lines 20 to 24 explicitly supersedes and dates. Audit trail, pass.

## S4. BLOCKER. The response to reviewers states the abstract's length, and it is wrong

`manuscript/response-to-reviewers.md` line 117:

> MINOR 6 (abstract over length). Fixed. The abstract is 232 words, within the 250-word
> limit, with the corrected mechanism and the clustering result stated once each.

The abstract is **319 words**, in `MANUSCRIPT.md` and in the built .docx alike. It was 313
before this repair; replacing the single placebo value with the range added six. So a
submission deliverable tells the editor that a referee's length objection was fixed, quotes
a figure 87 words below the truth, and asserts compliance with a limit the manuscript
exceeds by 28%.

This is the item both previous passes filed as optional. It is not. The 250-word cap is on
record in the paper's own correspondence and in `manuscript/red-team/referee-3-editor.md`
item 6, and the response to reviewers is read by the handling editor beside the abstract.
Two things have to happen together: cut the abstract to 250, protecting the two disclaimer
sentences the whole repair exists to protect ("rather than as a monotone ordering across
every band" and "the direction of migration is not measured here"), and correct line 117 to
the true count. Fixing either alone leaves the contradiction.

Nothing else contradicts anything. Title, keywords, abstract, impact statement, section 1,
contribution 2, sections 6, 6.2, 6.3, 6.4, 7.6, 9, the conclusion, `README.md`, the cover
letter and the response to reviewers were cross-checked on 22 headline quantities and agree
throughout, with rounded and precise variants (2.52 / 2.518, 0.64 / 0.643, 2.03 / 2.034)
used consistently in the same registers the manuscript uses them. There is no highlights
section; Data and Policy takes the impact statement, which carries no placebo number.

## S5. The .docx: clean

Zip intact (`testzip` returns None), all four XML parts well-formed.

- One author block: "Kieran Zhane" / "Independent Author" / "kieranzhane@gmail.com" each
  appear exactly once, centred, 24 half-points, immediately under the title.
- Title centred, 32 half-points, `w:ind w:left="1134"` (2cm). Abstract at
  `w:ind w:left="567"` (1cm), justified. Exactly two type sizes in the whole file: 32 once,
  24 everywhere else. One font (Times New Roman), one colour (000000).
- Zero `footnoteReference`, zero `endnoteReference`. `word/footnotes.xml` carries no text
  nodes at all. `word/comments.xml` carries zero comments.
- References: 58 `vertAlign="superscript"` runs, every one shaped `[n]` or `[n,m]`, over 46
  distinct numbers, **zero first-appearance-order violations**, none cited and unlisted,
  none listed and uncited. The 46 non-superscript `[n]` groups are all at character offset
  0 of their paragraph, numbered 1 to 46 sequentially: the reference-list entries. The
  reference list precedes the appendix.
- 55 bold runs, all headings. 33 italic runs, all journal and book titles in the reference
  list. The markdown body carries no emphasis span outside the reference list.
- 95 OMML equations, 5 images, 18 tables and 156 table rows, matching the markdown's 18
  table blocks and 156 rows exactly.
- Faithfulness: every markdown paragraph of 120 characters or more has an exact
  character-for-character twin in the .docx once LaTeX is resolved to OMML, list markers to
  Word numbering, and curly quotes normalised. The 23 apparent misses are the nine Box 1
  list items, the two display equations, the front-matter Status line (which the converter
  replaces with the author block, as it always has) and eleven paragraphs whose only
  difference is `$\times 10^{-4}$` rendered as `×10−4`. In particular **every
  citation-bearing paragraph matches exactly**, so the hand-written superscript pass split
  runs without dropping or duplicating a character.

## S6. New defects introduced by this pass: one

The abstract grew from 313 to 319 words. That is what turns the standing claim in
`response-to-reviewers.md` line 117 into a live falsehood in front of the editor, so it is
recorded here as introduced rather than inherited, even though the false sentence predates
both passes and the first verification missed it.

Nothing else. All 24 Python files parse; the hand-edited JSON parses and its M4x1 label is
byte-identical to the string the code now emits; the figure scripts cannot see the edit;
the .docx is a faithful render of the current markdown; no cross-reference was orphaned by
the 2.2 to 2.1 renumbering; no hyphen was lost anywhere.

## S7. Left standing, deliberately, and each defensible

- `MANUSCRIPT.md` line 45 keeps "Reverse causality induced by the linking variable is, to
  our knowledge, undocumented in the record-linkage literature." It is a claim about a gap
  in the literature, not about this paper's measurement, and the same sentence group ends
  "the direction is read from statute and guidance rather than estimated". Adjudication
  section 4 governs the abstract and does not reach it. Pass, with the note that a referee
  skimming topic sentences meets the phrase unhedged.
- `response-to-reviewers.md` line 27 keeps "the inversion is insolvency-practitioner reverse
  causality" inside the verbatim restatement of the referee's own MAJOR 1 heading, in the
  format used for all nineteen replies, and the reply qualifies both label and direction in
  its first clause. Pass.
- `RESULTS.md` line 3 and `README.md` line 1 carry short title variants. Neither asserts
  anything untested. Pass.

## S8. Raised at programme level, not a UK-1a defect

`manuscript/_superscript_citations.py` is now a required build step that exists in this
workspace only. A plain `_shared-tools/md_to_docx.py` rebuild drops all 58 superscript
citation runs silently, because the shared converter has no superscript handling and the
source cannot request it (`^[n]^` is pandoc inline-footnote syntax). Every paper in the
programme that uses numeric superscript citations loses them on its next rebuild. The gap
belongs in the shared converter. Until then, `Appendix A5` and the workspace README should
name the post-build pass, or the next rebuild of this paper will regress.

## S9. What has to happen before the portal

1. Cut the abstract from 319 words to 250 or fewer, keeping the two disclaimer sentences
   intact, and rebuild the .docx (including the superscript pass).
2. Correct `response-to-reviewers.md` line 117 to the true count.

That is the whole list. Items 1 to 4 and 6d and 6e of the previous pass are closed.

---

# Third-pass verification, 2026-08-07. Independent final verifier, no repairs made by this pass.

Every check below was scripted against `manuscript/MANUSCRIPT.md`, `manuscript/UK01a.docx`
(unzipped and parsed as XML), `manuscript/response-to-reviewers.md`,
`manuscript/cover-letter.md`, `README.md`, `RESULTS.md`, `code/`, `code/v2/`,
`data/processed/`, `results/` and `manuscript/red-team/`.

## T1. Abstract length: the close-out is correct

Convention used: whitespace-delimited tokens, the MS Word rule. A hyphenated compound
counts as one word (`premises-level` = 1); the abstract contains no equation, so no
equation convention was needed. Punctuation-only tokens: none.

- `MANUSCRIPT.md` abstract: **247** tokens, 1,687 characters.
- `UK01a.docx` abstract paragraph: **247** tokens, 1,687 characters.
- `response-to-reviewers.md` line 117: **247**. Cap (referee 3 item 6): 250. PASS.
- Alternative convention, hyphens split: 260. Still under no stated cap, and not the
  convention any portal counter uses.

The .docx abstract is not byte-identical to the markdown, as the close-out states: four
characters differ, all of them `'` U+0027 rendered as `’` U+2019 by the converter's smart
quotes, at `firm's`, `company's`, `practitioner's` and `model's`. The whole document is
converted the same way. Not a defect; the close-out's word "character-identical" is one
degree stronger than the file.

Both protected sentences survive verbatim: "rather than as a monotone ordering across every
band" and "the direction of migration is not measured here", along with "large and
wrong-signed", "from 2.518 to 0.703" and "between 2.774 and 2.789 over twenty draws".

## T2. Reference markers in both letters: all resolve

Reference list: 46 entries, numbered 1 to 46 with no gap. Body markers: 46 distinct, and
first-appearance order is exact, zero violations, in the markdown and independently in the
.docx body up to the References heading.

`response-to-reviewers.md` cites [3], [4], [5], [10], [11], [18], [19], [27], [28], [29],
[30], [44]. Each was resolved to its entry and checked for identity, not just existence:
[10] is Companies Act 2006 s.87, [11] the Companies House liquidation guidance, [18]
Bailey et al., [19] Neter et al., [27] Di Consiglio and Tuoto, [28] Crampton, Gilman and
Mari, [29] ONS, [30] Guin et al., [44] Heinze and Schemper. All match the use made of them.
`cover-letter.md` cites none. PASS.

## T3. Numbers in both letters: 233 tokens, two exceptions, both legitimate

Every numeric token in the two letters was extracted (reference markers, section, table,
figure and box numbers excluded) and matched against `MANUSCRIPT.md` and `RESULTS.md`. 231
of 233 trace. The two that do not:

- line 43, `0.761%`, inside the verbatim restatement of referee 1 MINOR 3. The source is
  `manuscript/red-team/referee-1-measurement-econometrician.md` line 94. The reply then
  gives the current figure, 0.888% (1 in 113).
- line 53, `81.9%`, twice, inside the verbatim restatement of referee 1 MINOR 8, source
  line 99 of the same file. The reply then gives the current figure, 81.88%.

Both are quotations of what the referee wrote, in the format used for all nineteen replies.
PASS.

Beyond existence, 70 section-scoped probes confirmed the quoted content sits in the named
section: the leave-self-out numbers in 6.4, the clustered p-values in 7.3 and 7.4, the
vintage row set in 7.6 and Table 13, the SIC retention arithmetic in 5.5, the multiplicity
figures in 5.4, the reconciliation of 75,522 / 11,849 / 88,424 / 85,000 in 5.2. Four probes
that failed on the literal string resolved on inspection: `s.87` sits in the reference entry
for the [10] marker carried by 3.1; `0.462` and `2.131` sit in Table 13, which is inside
7.6, one of the two sections named; `VOA` is spelled out in 9.3 as "the Valuation Office
Agency's non-domestic rating list"; `1 in 113` sits in 7.1, and what line 43 attributes to
5.5 is the sample-equality point, which 5.5 does state.

All Section n.n, Table n, Figure n and Box references in both letters resolve against the
44 sections, 14 tables, 5 figures and 5 appendix subsections that exist.

## T4. Withdrawal sweep: clean in every deliverable and every live pipeline file

Twenty-two probes over every `.md`, `.py`, `.json`, `.csv`, `.txt` and `.log` in the
workspace including `code/`, `code/v2/`, `data/processed/` and `results/`, plus the
extracted .docx body: precisely estimated; monotone attenuation; 148,594; 0.522; 0.706;
1e-77; 10^-77; well-rated A/B; A/B agent building; points away from an energy-operating-cost;
owner-occupied; insolvency practitioners' offices (both apostrophe forms); three-address;
top3_band_a; M4x1; enormous precision; explains every feature; 81.9%; testable pairs;
bounded rate; formation agents' buildings.

Every live hit is inside an explicit withdrawal or an audit trail. `code/03_analysis.py` now
carries the WITHDRAWN block the previous pass required, at lines 86 to 97 and 513 to 528, and
`M4x1` is labelled "[WITHDRAWN, retained for reproducibility only]" in both the code and
`data/processed/03_analysis_stats.json`. The `MANUSCRIPT.md` and .docx hits are confined to
6.3, the withdrawal paragraph at the end of 6.4, and 9.4's list of the study's own errors.
The `red-team/referee-*.md` hits are third-party reports quoting the draft they reviewed.

Two residues, neither in a deliverable and neither blocking:

- `RESULTS.md` line 319 still describes the estimand as "owner-occupied, premises-based small
  firms". `MANUSCRIPT.md` line 213 has the corrected wording ("owner-operated rather than
  owner-occupied"), and the response letter tells the editor the word is removed. The
  RESULTS.md line sits in the Rev 2 body, dated 2026-07-18, under a v2 banner that supersedes
  three claims but not this wording. It is an audit record, so it passes, but the banner does
  not cover it and a future reader of the archive will meet the old phrase unmarked.
- `code/03_analysis.py` line 531 comments the A/B tilt as "~3.5pp"; the adjudicated and
  published figure is 3.4 percentage points. A comment, not an output. Pre-existing.

## T5. Internal agreement: title, keywords, abstract, results, discussion, conclusion

Title character-identical in `MANUSCRIPT.md`, `response-to-reviewers.md`, `cover-letter.md`
and the .docx title paragraph. All seven keywords appear in the body. Every numeric token in
the abstract (1,302,387; 5,734,779; 60.5%; 75,522; 2.518; 0.703; 8,881; 7,760; 2.774; 2.789)
and every one in the conclusion (adding 0.47; 2.03; 63%) traces to the body and to
`RESULTS.md`. The endpoint qualification is used consistently in the abstract, 7.3, 7.5 and
the conclusion; the untested label and untested direction are hedged in the abstract, 1, 6.2
and the conclusion alike. PASS.

## T6. The .docx: clean, and the rebuild reproduces the previous inventory exactly

Zip intact. 20 entries. `word/document.xml` well formed.

- **58** runs with `vertAlign="superscript"`, every one shaped `[n]` or `[n,m]`. Zero
  superscript runs that are not citations.
- Zero `footnoteReference`, zero `endnoteReference`. `word/footnotes.xml` carries no text
  node at all. `word/comments.xml` carries zero comments. No content footnotes.
- One author block: "Kieran Zhane" / "Independent Author" / "kieranzhane@gmail.com", one
  occurrence each, centred, immediately under the title.
- References: 46 entries, sequential 1 to 46, zero first-appearance-order violations
  computed independently on the .docx body. The References heading is paragraph 198, the
  Appendix heading paragraph 245: the list precedes the appendix.
- House style: one font (Times New Roman) and one colour (000000) across all 240
  formatted paragraphs. Two type sizes only, 32 half-points once (the title) and 24
  everywhere else. Title centred at `w:ind w:left="1134"` (2cm); abstract at `w:left="567"`
  (1cm), justified. 174 paragraphs justified, 54 left (headings and table cells), 5 centred
  (title, three author-block lines, the Abstract label), 9 unset (7 empty spacers and the two
  display equations). 58 bold runs: 55 headings plus the 3 author-block lines. 33 italic
  runs, every one inside the reference list. **Zero bold or italic emphasis in body text.**
- Dashes: **zero** em dashes, zero en dashes, zero figure dashes, zero horizontal bars, in
  the .docx and in `MANUSCRIPT.md`, `response-to-reviewers.md`, `cover-letter.md` and
  `README.md`. The 13 U+2212 characters were each traced to an enclosing `m:oMath` element:
  exponents and a negated variable, correct mathematical typography, not dashes.
- Hyphens preserved: 609 U+002D in the .docx body. 315 hyphenated word types, and the 24
  markdown types absent from the .docx set are all table-cell strings whose neighbours
  concatenate on extraction, plus the front-matter Status line the converter replaces with
  the author block.
- 95 OMML equations, 2 `oMathPara`, 5 images, 18 tables, 156 table rows, matching the
  markdown's 18 table blocks and 156 non-separator rows exactly.
- Faithfulness: of 141 prose paragraphs in `MANUSCRIPT.md`, 140 appear verbatim in the .docx
  once smart quotes are normalised. The single miss is Box 1 item 1, whose "1. " prefix is
  Word list numbering rather than text.

## T7. New defects introduced by this pass: none found

The pass touched five things and each was checked in place.

1. Abstract 319 to 247 words. Both protected sentences verbatim, all headline numbers
   retained, both files agree, cap met.
2. `response-to-reviewers.md` line 117, 232 to 247. Now true.
3. .docx rebuild plus the superscript pass. The inventory matches the previous pass line for
   line: 58 superscripts, 46 references, 95 OMML, 5 images, 18 tables, 156 rows, one font,
   one colour, two type sizes, zero footnotes, zero comments. The apparent 55 to 58 bold-run
   change is a counting difference, not a document change: the previous pass counted headings
   and recorded the author block separately.
4. `MANUSCRIPT.md` line 47, "Section 9.4" to "Section 9.3". Correct. 9.3 is titled "The
   highest-value fix" and is the section that names the occupancy-based address source and
   the Valuation Office Agency list; 9.4 is "Reporting the traps". The manuscript no longer
   contradicts `response-to-reviewers.md` line 85.
5. `README.md` lines 116 to 126, the two-step manuscript build. Checked against
   `manuscript/_superscript_citations.py`: the script does exit with "document.xml already
   carries superscript runs; refusing to run twice" (line 86) and does report the run count
   (line 107), so the README's two claims about it are accurate.

## T8. BLOCKER, carried from the close-out's own not-fixed list

`manuscript/response-to-reviewers.md` line 89:

> MINOR 9 (Figure 4c is the best exhibit; advertise it). Addressed. The abstract and
> Section 1 foreground the threshold path and the clustering diagnostic, [...]

The abstract does not foreground the threshold path. It carries the single N <= 5 cut
("Restricting to registered addresses hosting at most five companies") and nothing about the
grid, the path, or Figure 4c. Its final sentence advertises the protocol alone: "We give a
concentration-audit protocol for any register-to-premises join." The clustering half of the
claim is true; the threshold-path half is not.

This matters more than its size because of what the referee actually asked. Referee 2 item 9,
`manuscript/red-team/referee-2-energy-economist.md` line 96, reads: "Figure 4 panel (c) is
the paper's best exhibit and should be advertised **in the abstract's final sentence**
alongside the checklist." The reply says "Addressed" and points at the one place the referee
named, and that place does not do it. Section 1.1 contribution four does report the threshold
path, so the Section 1 half stands.

Pre-existing, not introduced by this pass, and not reached by either previous verification,
which cross-checked quantities and never tested this sentence. But it is a live overstatement
in the deliverable the handling editor reads beside the abstract, and it is the same species
of defect as the 232-word claim the previous pass called a blocker: a statement in the
response letter about the abstract that the abstract does not support.

Two ways to close it, and the choice needs adjudication rather than a verifier's edit:
either reword line 89 to claim only what is true (Section 1 reports the path; the abstract
carries the clustering diagnostic and the protocol), or add the threshold path to the
abstract's final sentence, which costs words against a cap now met with 3 to spare and forces
another rebuild.

## T9. Observation, not a blocker

Box 1 item 7 (`MANUSCRIPT.md` line 479) instructs analysts to "State the estimand the
surviving sample supports. Report composition shifts against the register, as in Table 5, in
the abstract and not only in a limitations section." The 247-word abstract states no estimand
and no composition shift. Box 1 is prescriptive advice addressed to future analysts rather
than a claim about this paper, and the estimand is stated fully in 5.6, so this passes. It is
recorded because the referee who wrote MAJOR 5 on citability is the reader most likely to
check a protocol against the paper carrying it, and because the abstract cut is the change
that made the gap visible.

## T10. Verdict

Six of the seven checks hold outright: abstract length, reference resolution, numeric
agreement, the withdrawal sweep, internal agreement across title, keywords, abstract, results,
discussion and conclusion, and the .docx. No new defect was introduced; this is the first pass
in the sequence that introduced none.

**Not submission ready.** One item stands: `response-to-reviewers.md` line 89. It is one
sentence, it needs an adjudicated choice between rewording the reply and amending the
abstract, and nothing else in either deliverable is outstanding.

---

# CLOSE-OUT, 2026-08-07. Final verifier, no repairs made by this pass.

Every check scripted. The close-out report was treated as a claim to be tested, not as
evidence. Objects: `manuscript/MANUSCRIPT.md`, `manuscript/UK01a.docx` (unzipped, parsed as
XML, and independently rebuilt from source into a scratch path for comparison),
`manuscript/response-to-reviewers.md`, `manuscript/cover-letter.md`, `README.md`,
`RESULTS.md`, `BLOCKERS.md`, `manuscript/red-team/`, `attacks/`, `code/`, `code/v2/`,
`data/processed/`, `results/`, `_shared-tools/md_to_docx.py`.

## C0. Every defect recorded in the three previous passes is closed

| Pass | Item | State |
|---|---|---|
| 1 | §2 `code/03_analysis.py` asserts the untested label and direction | CLOSED. Explicit UNTESTED/WITHDRAWN block at lines 86 to 97; `M4x1` and `top3_band_a` marked WITHDRAWN at 601 to 613 and 649 to 662 |
| 1 | §3a title and keywords assert reverse causality | CLOSED. Title is "insolvent co-registrants"; keyword "co-registrant screening"; "reverse causality" absent from title, keywords, abstract and cover letter |
| 1 | §3b placebo quoted at its most favourable draw | CLOSED. Zero bare 2.789; every instance reads "between 2.774 and 2.789 over twenty draws" |
| 1 | 6a cover letter states the headline against the wrong band | CLOSED. Line 11 reads "than firms at the band C reference" |
| 1 | 6b cover letter hyphens stripped | CLOSED. 16 hyphens; title character-identical to the manuscript |
| 1 | 6c abstract over length | CLOSED. 250 words against a cap of 250 |
| 1 | 6d §7.6 quotes iid p-values unlabelled | CLOSED. "address-clustered $p = 0.636$ against $p = 0.621$ iid" |
| 1 | 6e orphan subsection 2.2 | CLOSED. 2.1 Roadmap; 49 numbered headings, zero dangling references |
| 2 | S4 line 117 states 232 words | CLOSED. States 250, which is the measured count |
| 2 | S6 abstract grew to 319 | CLOSED |
| 2 | S8 superscript pass exists only in this workspace | CLOSED at source. `_shared-tools/md_to_docx.py` now carries the pass and its self-check |
| 3 | T8 line 89 claims the abstract foregrounds the threshold path | CLOSED. See C1 |
| 3 | T4 residues: `RESULTS.md` L319 "owner-occupied"; `code/03_analysis.py` L531 "~3.5pp" | Unchanged, both re-inspected, both audit trail or comment rather than output, both pass as the third pass ruled |
| 3 | T9 Box 1 item 7 against the abstract | Observation, unchanged, not a blocker |

## C1. Line 89 is now true of the abstract as it stands

Read against the abstract rather than against the report. Every clause holds.

- The quoted sentence is present verbatim in `MANUSCRIPT.md` line 11 **and is the final
  sentence**, tested by sentence-splitting the abstract rather than by substring search.
  Present and final in the .docx abstract paragraph too.
- "takes the abstract to exactly 250 words": measured 250 in both files. C2.
- "the cap referee 3 set": `red-team/referee-3-editor.md` item 6 reads "Rewrite at ≤250 ...
  Keep the final checklist sentence." Both halves of that item are met; the protocol clause
  survives in the same sentence.
- "The clustering diagnostic is stated in the abstract and in Section 1": abstract carries
  "an artefact of unclustered standard errors, collapsing under address clustering while the
  filtered model survives"; Section 1 carries the cluster-robust paragraph and contribution
  three.
- "Section 1's fourth contribution reports the full path, which is Section 7.5, Table 12 and
  Figure 4c": contribution four reads "reports the full threshold path"; §7.5 is titled "The
  threshold path from M1 to M4"; Table 12 exists with the N = 4 row; Figure 4 panel (c) is
  the threshold path with band G shown.
- "The visual abstract has been regenerated to carry the clustered-inference message":
  `visual-abstract.py` reads premises-clustered terms and refuses to plot without them;
  line 131 of the same letter states it; manuscript line 19 describes it the same way.

Referee 2's MINOR 9 asked for panel 4c "in the abstract's final sentence alongside the
checklist". That is the slot the sentence occupies.

## C2. The stated word count equals the real count, in both files, and is within cap

- `MANUSCRIPT.md` abstract: **250** whitespace-delimited tokens, 1,709 characters.
- `UK01a.docx` abstract paragraph: **250** tokens, 1,709 characters, and identical to the
  markdown after normalising the converter's smart apostrophes.
- `response-to-reviewers.md` line 117 states 250. Cap 250. PASS, with zero headroom.

Independently confirmed that nothing else in the abstract moved: the third pass recorded 247
tokens / 1,687 characters; the sentence swap is +3 tokens and +22 characters exactly, giving
250 / 1,709. The arithmetic closes, so the edit reached one sentence and no other.

One correction to the close-out's own notes: on the alternative convention where hyphens
split, the abstract counts **263**, not 260. No cap is stated on that convention, and no
deliverable quotes it, so nothing turns on it, but the figure in the report is stale.

## C3. Both required disclaimer sentences present verbatim

"rather than as a monotone ordering across every band" and "the direction of migration is not
measured here" are present in the markdown abstract and in the .docx abstract paragraph.
"large and wrong-signed", "from 2.518 to 0.703" and "between 2.774 and 2.789 over twenty
draws" likewise.

## C4. The .docx

Zip intact (`testzip` returns None), 20 entries, all XML parts well formed.

- **58** runs carrying `w:vertAlign="superscript"`, parsed from `word/document.xml` rather
  than taken from the converter's self-report. All 58 match the `[n]` or `[n,m]` citation
  shape; zero non-citation superscript runs; 46 distinct numbers spanning 1 to 46 with no gap.
- Zero `footnoteReference`, zero `endnoteReference`; `word/footnotes.xml` and
  `word/comments.xml` contain no text node with content. No content footnotes.
- One author block: "Kieran Zhane" / "Independent Author" / "kieranzhane@gmail.com", each
  exactly once in the whole body, each its own centred paragraph directly under the title.
- References: 46 entries numbered 1 to 46 sequentially; first-appearance order recomputed on
  the .docx body alone, **zero violations**; none cited and unlisted, none listed and uncited;
  References heading precedes the Appendix heading.
- House style: one font (Times New Roman), one colour (000000), two type sizes (32
  half-points once for the title, 24 for everything else), title centred at 1134 twips (2 cm),
  abstract at 567 twips (1 cm) justified, 174 justified paragraphs. 58 bold runs (55 headings
  plus the 3 author-block lines), 33 italic runs, all in the reference list.
- Dashes: **zero** em, en, figure and horizontal-bar dashes in `document.xml` and in the
  extracted body. The 13 U+2212 were each traced to an enclosing `m:oMath`: mathematical
  minus signs, not dashes. Hyphens preserved, 609 U+002D in the body.
- 95 OMML equations, 2 `oMathPara`, 5 images, 18 tables, 156 rows.
- **Currency proved rather than assumed.** The documented one-step build was run from the
  current markdown into a scratch path and compared: 1,038 paragraphs, paragraph text
  **identical**, superscript run list **identical**. The shipped .docx is a faithful render of
  the current source. Of 165 markdown prose paragraphs, the 11 that do not appear verbatim are
  the front-matter Status line the converter replaces with the author block, the two display
  equations rendered as OMML, and the nine Box 1 items whose number prefix is Word list
  numbering; all nine and both equations were confirmed present once the prefix and the LaTeX
  are accounted for. Zero substantive .docx paragraphs are absent from the markdown.

## C5. Numbers and reference markers in both letters

- `response-to-reviewers.md` cites [3], [4], [5], [10], [11], [18], [19], [27], [28], [29],
  [30], [44]; all resolve to entries in the 46-entry list. `cover-letter.md` cites none.
- Every `Section n.n`, `Table n`, `Figure n` and `Box n` reference in both letters resolves
  against the 49 numbered headings, 14 tables, 5 figures and 1 box that exist. Zero dangling.
- Numeric tokens, reference and structural numbers excluded: 224 in the response letter, 10
  in the cover letter. **Every one is present in the current `MANUSCRIPT.md`** on the strict
  test, not merely somewhere in the audit trail. The two the third pass logged as referee
  quotations (0.761%, 81.9%) were re-inspected: both are inside verbatim restatements of
  referee 1's own items, each immediately followed by the current figure (0.888%, 81.88%).

## C6. No withdrawn claim outside an audit-trail document

Twenty-nine probes streamed line by line over every `.md`, `.py`, `.json`, `.csv`, `.txt` and
`.log` in the workspace, `code/`, `code/v2/`, `data/processed/` and `results/` included, plus
the extracted .docx body. Every hit outside the audit trail was opened and read in place:

- `README.md`: all 7 hits inside "Withdrawn claims (do not reinstate)".
- `code/03_analysis.py`: all 15 inside the UNTESTED/WITHDRAWN block or the WITHDRAWN M4x1
  and `top3_band_a` markers.
- `data/processed/03_analysis_stats.json`: the M4x1 label carries "[WITHDRAWN, retained for
  reproducibility only]"; the `n = 148594` model is labelled "Rev 1 spec: listwise SIC
  deletion; superseded".
- `MANUSCRIPT.md` and the .docx: 5 hits, being the literature-gap sentence at line 45 (which
  the same sentence group qualifies with "the direction is read from statute and guidance
  rather than estimated"), the corrected wording "owner-operated rather than owner-occupied"
  at 213, the §6.3 withdrawal of the A/B account, and the §6.4 withdrawal paragraph.
- `response-to-reviewers.md`: all 14 inside replies that state the withdrawal, or inside the
  verbatim restatement of a referee's own heading.

`RESULTS.md`, `attacks/*` and `red-team/*` hits are audit trail and pass.

## C7. New defects introduced by this pass: none found

The pass touched four things and each was checked in place.

1. Abstract final sentence. Both protected sentences verbatim, every headline number
   retained, both files agree, cap met exactly, and the character arithmetic proves no other
   sentence moved.
2. `response-to-reviewers.md` lines 89 and 117. Both now true of the file. Every other claim
   about the abstract in either letter (lines 37, 53, 97, 119) was re-tested and holds.
3. .docx rebuild. Identical to a fresh build of the current source; the full G4 inventory
   reproduces.
4. `README.md` build block. **This was the one change carrying real risk, and it is correct.**
   `_shared-tools/md_to_docx.py` does now carry a superscript pass (raise at line 411,
   self-check at 826) and its self-check emits exactly the string the README names, "58
   in-text citation group(s) superscripted". Running the documented one-step build reproduces
   the shipped document exactly and reports PASS on every G4 item. The retained local script
   does exit "document.xml already carries superscript runs; refusing to run twice" (line 95),
   which is what the README now describes it as. Had the README been left at two steps, the
   next rebuild would have halted on that guard and read as a build failure.

Also re-tested and clean: zero em and en dashes in all four deliverables; all 24 Python files
parse; `results/` carries only the eleven small v2 JSON objects, nothing added.

## C8. Verdict

All seven checks hold.

**SUBMISSION READY.** The blocker the third pass left is closed, and closed the harder way:
the paper answers referee 2 in the slot the referee named rather than narrowing the reply to
fit what the abstract already said. Every defect recorded across the three previous passes is
closed, and this is the second consecutive pass to introduce none.

This is the first paper in the programme to reach submission readiness by repair rather than
rebuild, and the claim is real: it was tested against the files, not against the report that
claimed it.

One operational note for whoever files it. The abstract sits at exactly 250 of 250. There is
no headroom. Any later addition breaks the cap, and the words will have to come out of an
unprotected sentence, because the two disclaimers and the placebo range are the repair.

---

# ENVELOPE PASS verification, 2026-08-07. Independent verifier, no repairs made by this pass.

Every check scripted. The repair report was treated as a claim to be tested. Objects:
`manuscript/MANUSCRIPT.md`, `manuscript/UK01a.docx` (unzipped, parsed as XML, and rebuilt
from the current source into a scratch path for comparison), `manuscript/response-to-reviewers.md`,
`manuscript/cover-letter.md`, `README.md`, `RESULTS.md`, `attacks/ENVELOPE-CHECK.md`,
`code/`, `code/v2/`, `code/v2/envelope/`, `data/processed/`, `figures/`, `results/`,
`manuscript/red-team/`.

## E1. The envelope finding is in the manuscript and in the .docx, with its winning cells

The 360-cell result stands as a new paragraph in Section 7.3 immediately after Table 9, not in
7.4. That placement is right: 7.4 is the unfiltered M4 model, and the paragraph is about the
Table 9 estimate.

Every quoted extreme was recomputed from `code/v2/envelope/cells.jsonl` rather than read from
either report. 360 rows, all `status: ok`, and every figure the manuscript prints reproduces:

| quoted | recomputed | cell |
|---|---|---|
| band F min 1.273 (0.644 to 2.519, p = 0.49) | 1.27337 (0.64366 to 2.51915), p = 0.48752 | N=1, open, SIC-missing, no intensity, no interaction, lodgement-year FE, `pc_primary_number` |
| band F max 2.133 (1.420 to 3.206, p = 2.7e-4) | 2.13341 (1.41958 to 3.20620), p = 2.667e-4 | N=5, open, intensity, no vintage FE, `reg_addr_key` |
| band A min 0.165 (0.044 to 0.613, p = 0.0071) | 0.16490 (0.04440 to 0.61256), p = 7.107e-3 | N=1, strict, intensity, interaction, transaction-type FE, `reg_addr_key` |
| band A max 0.726 (0.379 to 1.389, p = 0.33) | 0.72583 (0.37921 to 1.38904), p = 0.33321 | N=4, open, intensity, transaction-type FE, `pc_primary_number` |
| N = 5 least favourable 1.811 (1.148 to 2.858, p = 0.011) | 1.81131 (1.14814 to 2.85784), p = 0.01067 | N=5, strict, lodgement-year FE, `pc_primary_number` |

Counts likewise: band F above one in 360 of 360 and band A below one in 360 of 360; 153 band F
intervals and 125 band A intervals cover 1.0; five band F points below 1.380, all five carrying
lodgement-year fixed effects and all at N of 1 or 2; 20 cells above 2.034, so 2.034 sits at the
94.4th percentile; 72 cells at N = 5, none of whose band F intervals covers 1.0, 28 of whose
band A intervals do, and 4 of the 18 that also hold the paper's own SIC rule and
`reg_addr_key`. The 0.763 probe is entry 25 of `probe_outside.json` at 0.76291.

The evaluator was tested against the manuscript rather than trusted. Seven Table 13 and Table 9
rows that fall inside the enumerated space reproduce from the envelope cells to four decimals
and to the exact n and event counts, including M1s (2.0036, 0.3584, n = 150,018, 1,247 events),
M5 (2.1334, 0.5740, n = 145,567), M6 (2.0662, 0.5052), M1v1 (1.9267), M1v3 (2.0349) and M1r
(1.9060, n = 140,343, 1,126 events). The base cell returns 2.03384 and 0.46558 on 150,018 rows
and 1,332 events. The driver is running the paper's own estimator, as claimed.

The bound framing is withdrawn where it mattered. Section 7.3 now opens the paragraph with
"The interval in that band F row is one specification's interval and not a bound over
specifications". `response-to-reviewers.md` Major 2 scopes the old sentence to "those three
variants taken one at a time" and states plainly "what we withdraw is the implication that
1.380 bounds the estimate across specifications". Section 7.6 is narrowed to direction and
carries the least favourable lodgement-year cell. All of it is present in the .docx, verified
by extracting `w:t` and `m:t` together so the OMML-rendered maths is not missed.

No other sentence in the four deliverables presents a single cell's interval as a bound. The
1.380 to 2.999 interval survives only in the Table 9 row, the nine Table 10 clustering rows
(one fit, nine covariances) and the Figure 4 caption, each correctly attributed to its own fit.

## E2. Prior-pass defects: all still closed

Re-tested from the files, not carried forward from the close-out table.

| Pass | Item | State |
|---|---|---|
| 1 | 3b placebo quoted at its most favourable draw | CLOSED. Zero bare 2.789 in any of the five objects |
| 1 | 3a title and keywords assert reverse causality | CLOSED. Absent from title, keywords, abstract and cover letter |
| 1 | 6a cover letter states the headline against the wrong band | CLOSED |
| 1 | 6b cover letter hyphens stripped | CLOSED. 16 hyphens; title character-identical to the manuscript |
| 1 | 6c abstract over length | CLOSED. 250 words against a cap of 250 |
| 1 | 6d 7.6 quotes iid p-values unlabelled | CLOSED. Sentence intact after the 7.6 edit |
| 1 | 6e orphan subsection 2.2 | CLOSED. 49 numbered headings; zero dangling Section, Table or Figure references |
| 1 | 2 code/03_analysis.py asserts the untested label | CLOSED. WITHDRAWN markers intact at 603, 611, 649, 662 |
| 2 | S4 line 117 states the wrong abstract length | CLOSED. States 250, measured 250 |
| 2 | S8 superscript pass exists only in this workspace | CLOSED. `_shared-tools/md_to_docx.py` raises 58 groups and self-checks |
| 3 | T8 line 89 claims the abstract foregrounds the threshold path | CLOSED. Final sentence unchanged by this pass |
| 3 | T4 residues (`RESULTS.md` L319, `code/03_analysis.py` L531) | Unchanged, as ruled |

The envelope edits reached Sections 7.3, 7.6, the Table 13 caption, A5, the status line and one
paragraph of the response letter. Nothing they touched reopened anything above.

## E3. Withdrawal sweep: one failure, in RESULTS.md

Thirteen probes streamed line by line over every `.md`, `.py`, `.json`, `.jsonl`, `.csv`,
`.txt` and `.log` in the workspace, `code/`, `code/v2/`, `data/processed/`, `results/` and
`figures/` included, plus the extracted .docx body. Every hit outside the audit trail was
opened and read in place. `README.md` hits are inside "Withdrawn claims (do not reinstate)";
`code/03_analysis.py` hits are inside the WITHDRAWN blocks; `data/processed/03_analysis_stats.json`
carries its WITHDRAWN labels; `MANUSCRIPT.md` line 213 is the corrected "owner-operated rather
than owner-occupied"; the `1.380` hits in `code/v2/a5_vintage.py` and `code/v2/a9_threshold_sweep.py`
are pre-registered falsification criteria in docstrings, which are correctly left alone.

**FAILURE. `RESULTS.md` lines 767 to 768 still read, unqualified:** "Band x lodgement-decade
joint test p = 0.765. No interval covers 1.0; no point estimate falls below 1.380. The gradient
is not a certificate-vintage artefact."

That is the sentence `ENVELOPE-CHECK.md` section 3 names as the one falsified by the
measurement, and it is the sentence the manuscript and the response letter have both now
narrowed. `RESULTS.md` is not an archived third-party report: it is the live audit trail the
manuscript's own status line points a referee at, and it is updated whenever the pipeline is
re-run. Leaving the unnarrowed twin in it means the document the paper cites as its evidence
trail contradicts the paper. Line 778, "Inside the reported interval", is the same framing in
milder form. The repair report lists this under `not_fixed`; recording it does not close it.

## E4. Numbers and reference markers in both letters

- `response-to-reviewers.md` cites [3], [4], [5], [10], [11], [18], [19], [27], [28], [29],
  [30], [44]; `cover-letter.md` cites none. All twelve resolve inside the 46-entry list.
- Every numeric token in `cover-letter.md` is present in the current `MANUSCRIPT.md`. Zero
  exceptions.
- In `response-to-reviewers.md`, two exceptions, both legitimate: 81.9% inside the verbatim
  restatement of referee 1's own MINOR 8 heading, immediately followed by the current 81.88%;
  and "p = 0.09" at line 131 describing the visual abstract, a two-decimal rounding of the
  manuscript's 0.092 rather than a different number. Everything the envelope paragraph added to
  the letter (360, 153, five, 1.273, 0.644, 2.519, 0.49, 72, 1.811, 1.148, 2.858, 0.011) is
  present in `MANUSCRIPT.md` and reproduces from `cells.jsonl`.
- Every Section, Table and Figure reference in both letters resolves.

## E5. Abstract length and the cap

250 whitespace-delimited tokens in `MANUSCRIPT.md`, 1,709 characters; the .docx abstract
paragraph is the same text. `response-to-reviewers.md` line 117 states 250 and line 89 states
"exactly 250 words, the cap referee 3 set". The cap is sourced: `red-team/referee-3-editor.md`
item 6 reads "Rewrite at <= 250 with one number per sentence at most." The cover letter, the
only document addressed to the editor, asserts no cap at all. Both protected disclaimers are
present verbatim. The envelope pass did not touch the abstract, and the count confirms it.

## E6. The .docx

Rebuilt from the current markdown into a scratch path and compared object by object. 1,039
paragraphs in both, **paragraph text identical**, superscript run list **identical**, 108 OMML,
5 images, 18 tables in both. The shipped file is a faithful render of the current source.

- **58** runs carrying `w:vertAlign="superscript"`, parsed from `word/document.xml`. All 58
  match the `[n]` or `[n,m]` shape; 46 distinct numbers; first-appearance order is exactly
  1 to 46 with no gap and no violation. The converter's own self-check agrees, and the README's
  documented one-step build reproduces it.
- Zero `footnoteReference`, zero `endnoteReference`; `word/footnotes.xml` carries ids 0 and -1
  with no text node. No content footnotes.
- One author block: "Kieran Zhane", "Independent Author", "kieranzhane@gmail.com", each exactly
  once in the whole body and each its own centred paragraph under the title.
- References heading precedes the Appendix heading; 46 entries numbered 1 to 46 sequentially.
- House style: one font (Times New Roman), one colour (000000), two sizes (32 half-points for
  the title, 24 everywhere else), title centred at 1134 twips (2 cm), abstract at 567 twips
  (1 cm), 54 headings left-aligned 12 pt bold, 175 justified paragraphs. Zero bold runs in
  justified body text; the 33 italic runs are all journal titles in the reference list.
- Dashes: **zero** em, en, figure and horizontal-bar dashes in `document.xml` and in the
  extracted body. Hyphens preserved: 650 in the body, up from 609 because the new paragraph
  adds hyphenated compounds. The 14 U+2212 are inside `m:oMath` and are mathematical minus
  signs. British spelling holds; the five `licen*` hits are "licensed" and "license" as verb
  and participle, correct alongside the noun "licence" used elsewhere.

## E7. New defects introduced by this pass: two

**N1. The Table 13 caption asserts something false of band F.** The added sentence reads "the
range over the 360 admissible combinations of these dimensions is reported in Section 7.3 and
is wider than this table on both sides." Measured: Table 13's band F column spans 1.906 (M1r)
to 2.719 (M1v2); the 360-cell range is 1.273 to 2.133. It is wider below and **narrower above**,
by 0.586, against a value printed in the same table two rows up. Band A is the only column for
which the claim holds on both sides (table 0.358 to 0.574, space 0.165 to 0.726). Section 7.3's
own body is correct and explains why: M1v2's 2019-onward restriction is one of the three
on-off switches outside the enumerated space. The caption states as fact what the body
carefully qualifies, and a referee reading the caption against the table will catch it. The
same sentence also calls all of Table 13's rows "these dimensions" when three of the ten
(M4b, M1x, M1v2) are not dimensions of the space at all.

**N2. Four of the eight new envelope scripts cannot run outside this machine.**
`code/v2/envelope/evaluator.py:17`, `space.py:14`, `precompute.py:22` and `probe_space.py:6`
hardcode `Path("/Users/kieranzhane/Desktop/Desktop - Kieran's MacBook Air/Portfolio/Summer
2026 Research/...")`, and the paths are load-bearing: they carry the `sys.path.insert` that
imports `_v2design` and `candidate_space`, and the parquet reads. Every one of the 24
pre-existing pipeline files locates itself relatively, through
`ROOT = Path(__file__).resolve().parents[2]`. Appendix A5 now sends the reader to
`code/v2/envelope/` and the availability statement promises a versioned public archive that
"reproduces every number in this manuscript"; as committed, this driver reproduces nothing on
any checkout at a different path. The repair report's claim that "the new numbers reproduce
from the repository as the availability statement claims" is not true as written. The fix is
four lines and mechanical.

Neither defect touches a number. Both are in text or code the envelope pass added.

## E8. Observations, not defects

- Section 10 still describes the surviving estimand as "an association robust to certificate
  vintage and to nine levels of clustering", where 7.6 now narrows the vintage claim to
  direction. The conclusion's sentence is scoped to the primary estimand, where all three
  vintage variants do hold, so it is defensible; but it now reads more strongly than 7.6 does,
  and a referee who reads them together will ask.
- Section 7.3 uses "the defended cut of N <= 5" for the 72 cells at `D_threshold = 5`, while
  Section 7.5 uses "every integer N <= 5" for the five cuts. Both usages are the paper's own
  and the count of 72 disambiguates, but the two sit six hundred words apart.
- `RESULTS.md` carries no record of the envelope at all. The status line points a referee to
  `attacks/ENVELOPE-CHECK.md` instead, which works, but the audit trail the paper names first
  is now the one document that does not know about the measurement.

## E9. Verdict

Five of the seven checks hold. Check 3 fails on `RESULTS.md` lines 767 to 768. Check 7 fails on
two new defects, N1 and N2.

**NOT SUBMISSION READY.** The substantive repair is sound and was verified the hard way: the
360-cell result is correctly stated, its winning cells are named, it reaches the .docx, the
driver reproduces seven published rows exactly, and the bound-shaped sentence the envelope
falsified is withdrawn in both places a referee will look. What blocks the portal is three
small things, none of which requires a rerun: one false clause in a table caption, four
hardcoded paths in newly cited code, and the falsified sentence left standing in the live
audit trail. All three are text edits.
