# UK-11 v2 repair verification

Verified 2026-08-07 by the VERIFIER, who made none of these repairs. Every check below was
scripted against `manuscript/MANUSCRIPT.md`, the extracted XML and text of
`manuscript/UK11.docx`, the results objects in `results/`, and a grep of the whole workspace.
`code/v2/a4_a5_ceiling.py` was re-executed.

**Verdict: NOT submission ready.** Nine of nine required changes are made and no required change
was refused. Four defects block: two are assertions in the repaired manuscript that its own
adjacent numbers contradict, one is a withdrawn claim surviving in a live pipeline artefact, one
is a house-style violation in the reference numbering. All four are cheap. None reopens a finding.

---

## 1. Required changes, item by item

| # | Target | In MANUSCRIPT.md | In UK11.docx | Verified against |
|---|---|---|---|---|
| 1 | conventional-magnitude simulation | **yes**, 10 instances of "conventional magnitude", 10 of "−1.759" | **yes**, 10 and 10, identical | `results/v2_a3.json`: homogeneous 1.759 full-battery means −1.7693, −1.7658, −1.7708, −1.7647 across the four confounder structures, `share_inside_observed_interval` 0.0 on all four. Paper says "−1.76 to −1.77". Correct. `a3_monte_carlo.py` SEED 0, NREP 200, matching the §5.6 disclosure. |
| 2 | band exclusion on the interval | **yes**. "excludes the entire band" 0 instances. The three surviving "999" mentions are the bootstrap's design (B = 999, seed 11) and the covariance check, never a draw count offered as exclusion | **yes**, same three | `results/v2_a1.json`: `B_star` 0.29956 (paper 0.300), `full_battery_L_analytic` −0.16418 (paper 0.164), boot se 0.18321 vs analytic 0.19134 (paper 0.183 vs 0.191), 0.17500 vs 0.17320 (paper 0.175 vs 0.173). All four correct. |
| 3 | A4 withdrawal | **yes**. §6.5 retains infeasibility for s.21 at 7.35 only and withdraws it for pooled landlord (2.47) and mortgage (1.73) on the 3x baseline; Table A5 relabels those two "unexplained" | **yes** | Ratios recomputed: 0.41884/0.16965 = 2.470; 0.34361/0.046778 = 7.346; 0.06437/0.037175 = 1.732. Ceilings 0.0581 x 2.92, x 0.81, x 0.64. All correct. |
| 4 | "a sixth" | **yes**. 0 instances of "a sixth"; 3 of "a fifth" | **yes**, 0 and 3 | 0.29956 / 1.759 = 1/5.87. "A fifth" is the honest rounding. |
| 5 | unpublished-input disclosure | **yes**. "published inputs" 0 instances; the abstract and §1 both now name the pre-treatment share as published at no geography | **yes** | `BLOCKERS.md` item 8; §6.4 was already explicit. |
| 6 | flow versus stock | **yes**, new §6.4 paragraph carrying −1.012, −0.979, −0.928, −0.899, coefficients −0.24 to −0.40, se 0.29 to 0.35 against 0.19 | **yes** | Matches the adjudication §2 item 4 exactly. |
| 7 | A7 power demonstration | **yes**, §6.5 | **yes** | `results/v2_a7.json`: induced 0.34399 (paper +0.3440), observed 0.34361 (paper +0.3436), absorbed residual 0.00039 (paper +0.0004), real movement 0.00132 (paper 0.0013), `lambda_star` −157.525 (paper −157.5), max other-category real movement 0.02204 (paper "at most 0.022"). `a7_tenure.py` SEED 0, NREP 200. All correct. |
| 8 | V2-RUN denominator | n/a | n/a | `attacks/V2-RUN.md` now prints 2,536,586; 5,073,272 survives only as the correction note. Re-ran `a4_a5_ceiling.py`: prints "known tenure 2,536,586". Column slice is `slice(2, 15)`. Correct. |
| 9 | TS054 England only | n/a | n/a | Re-ran. England filter on `GEOGRAPHY_CODE` startswith "E"; output renter 0.3755, PRS 0.2046, owned 0.6131; m\* 3.08, 0.77, 10.55, 1.52, reproducing the V2-RUN table to the digit. No verdict moves. |

Nothing on the list was skipped or softened. The two deferrals in the repairer's report are correct:
the round-2 referee report is a record of what a referee wrote, and the A5 and A6 claims are
UNTESTED rather than overturned, so no required change touches them.

## 2. Withdrawal sweep

Grepped the whole workspace, including the docx, `RESULTS.md`, `README.md`, `BLOCKERS.md`, the
figure and pipeline scripts and the results objects.

- **"infeasible as treatment effects" for landlord and mortgage.** Clean in the submission package.
  `manuscript/response-to-reviewers.md` carries it in four places, all four explicitly retaining
  s.21 and withdrawing the other two. `BLOCKERS.md` item 12 withdraws. `RESULTS.md` §P, P1, T
  withdraw. Surviving instances sit in the attack register, the run report, the adjudication, the
  attack code that encodes the claim under test, the results objects it writes, and the historical
  referee report. All audit trail. **Pass.**
- **"a sixth".** Zero in the manuscript and the docx. Survivors are the register, the run report,
  the adjudication and a comment in `code/v2/a4_robustness.py` quoting the pre-repair wording.
  Audit trail. **Pass.**
- **"calibrated from published inputs".** Zero outside two historical referee reports. **Pass.**
- **`visual_abstract.png`.** Regenerated. Panel 3 now reads "The deepest effect the null's interval
  admits is 0.300 pp, below the 0.87 pp floor." No draw count anywhere on the figure. **Pass.**
- **"0 of 999" as an exclusion test. FAIL, one live survivor.** `code/06_round2.py` lines 608 to
  617 still writes, and `data/processed/round2_summary.json` line 311 still carries:
  "The data REJECT the hypothesis that the published local rate registers even the MINIMUM
  mechanical reclassification from local delivery: zero of 999 pairs-cluster bootstrap draws reach
  the band's floor." That is the withdrawn test stated as the reason, in a regenerated pipeline
  output, not an audit-trail document. The adjacent flag `ci_excludes_entire_band` was correctly
  re-based on the analytic interval, so only the prose string was missed. `RESULTS.md` §S retains
  the draw count under an explicit not-a-test label, which is fine.

## 3. New or strengthened claims

Two, both created by the repair, both findable without any attack.

1. **The abstract, Highlight 4 and §1 state a two-sided magnitude bound the interval does not
   support.** Abstract: "Its interval admits effects no larger in magnitude than 0.300 pp".
   Highlight 4: "The null admits effects to 0.300 pp only". §1: "admits effects no larger in
   magnitude than 0.300 pp". The clean-controls interval is [−0.2996, +0.4505], printed in the same
   abstract sentence. It admits +0.45, whose magnitude is 0.45. §6.4, §7.1, §9 and Figure 5 all say
   "the deepest effect its interval admits", which is correct and is what `v2_a1.json`
   `interval_supported_statement` licenses. This wording replaced the withdrawn "excludes the entire
   band", so it is repair-introduced. Fix: "no deeper than 0.300 pp" in the three places.
2. **§6.5: "The one that clears significance, the mortgage ATT, is 3.5 times its own feasibility
   ceiling."** Two of the three group-time ATTs clear five per cent, and both p-values are printed
   in the same sentence: arrears −0.248, boot se 0.122, **p = 0.041**; mortgage −0.131, p < 0.001.
   Mirrored at `RESULTS.md` line 936. The ratio itself is right (0.1308 / 0.037175 = 3.52, above the
   3x rule Table A5 adopts), so only the "the one" is wrong. Note also that this newly applies the
   ceiling disposal at a margin where the paper had not applied it, in the round that withdrew it
   elsewhere; the asymmetry is defensible on the 3x rule but a referee will ask.

Nothing else got stronger. The manuscript nowhere claims the paper has been adversarially tested,
which is right: six of seven registered claims are UNTESTED.

## 4. Style and build

Clean except for the reference order.

- **Dashes.** MANUSCRIPT.md and UK11.docx: **zero** em dashes, **zero** en dashes. The 125 and 126
  U+2212 characters are mathematical minus signs on negative coefficients, not dashes.
- **Fonts and colour.** Every run is Times New Roman; every colour value is 000000.
- **Layout.** Title 16pt centred with a 1134 twip (2cm) indent; author block Kieran Zhane /
  Independent Author / kieranzhane@gmail.com, centred; abstract at 567 twip (1cm); body 12pt
  justified (129 of 133 long paragraphs `jc=both`, the four exceptions being table cells); 41 of 42
  headings 12pt bold, the exception being the title itself.
- **Emphasis.** Zero bold or italic runs in any non-heading, non-table paragraph of the docx. Zero
  markdown italics anywhere before the reference list; the 54 in the file are all journal and report
  titles inside references.
- **References. One violation.** List at line 408, Appendix at line 538, so the list precedes the
  appendix. 64 entries, contiguous [1] to [64], every entry cited, nothing cited that is missing.
  85 in-text markers, 85 superscript runs in the docx, none of them anything but an [n] marker.
  **But the numbering is not in first-appearance order:** in the §4 data table [63] appears at line
  89 and [64] at line 91, both before [60] at line 92, [61] at line 109 and [62] at line 393. Five
  of 64 out of order, all traceable to one table's row order. Pre-existing rather than
  repair-introduced, and fixed by renumbering 60 to 64.
- **Build.** 111 OMML equations, 16 native tables, 5 embedded images, 62 URLs against 62 in the
  markdown. `word/footnotes.xml` carries only the separator and continuation separator, so **no
  content footnotes**; `word/comments.xml` is empty. Docx text tracks the repaired markdown: every
  changed passage checked in this document was found in both, character for character.
- **British spelling.** The only American forms are "behavior" in the Robinson 1950 title and
  "Program" in three proper nouns. Legitimate.
- **House-style leak outside the submission package.** The repair's new `RESULTS.md` text uses en
  dashes (the standard-error range and the year range at line 899, the required-fall range at line
  137), and `code/06_round2.py`
  carries 31 em dashes, one of them inside the string it writes into `round2_summary.json`. Neither
  reaches the manuscript or the docx.

## 5. Arithmetic

Spot-checked against the results objects and by hand. Everything reproduces.

Band: 0.87 = 5.807 x 0.3 x 0.5; 3.88 = 5.807 x 0.742 x 0.9; every other Table 8 cell checks.
Table 9: MDE 0.415 = 2.8 x 0.148; required fall 7.14 = 0.415 / 0.0581; 245% = 7.14 / 2.92; 82% at
3x; 49% at 5x; 212%, 541% and 217% on the other three margins. Ceilings 0.170, 0.047, 0.037 =
0.0581 x the respective means. Effective treated shares 1.75% = 5.807% x 0.3013 and 4.06% =
5.807% x 0.6987. Abstract: 3.64 million measures against 3,641,293 in §1; r = 0.70 against a rebuilt
0.6967; −1.76 against −1.7587; +0.08, p = 0.69, CI [−0.30, +0.45] against +0.0755, 0.6942,
[−0.2996, +0.4505]. Table A5's s.21 row is significant in all four columns as claimed.

The only abstract-versus-results contradiction is defect 1 in section 3 above, and it is a
directional wording fault rather than a wrong number.

## 6. What has to happen before this goes to a portal

1. Abstract, Highlight 4 and §1: "no larger in magnitude than 0.300 pp" to "no deeper than
   0.300 pp", or the equivalent. Three edits, then rebuild the docx.
2. §6.5 and `RESULTS.md` line 936: "the one that clears significance" is false; the arrears ATT
   clears at p = 0.041. Rewrite as "the mortgage ATT, the one whose ceiling ratio matters here" or
   state both.
3. `code/06_round2.py` `S_band_exclusion_verdict`: strike "zero of 999 pairs-cluster bootstrap draws
   reach the band's floor" and state the analytic interval, then regenerate
   `data/processed/round2_summary.json`.
4. Renumber references 60 to 64 into first-appearance order.

None of these touches a finding, a target journal or a results object. Ecological Economics remains
the honest target on the adjudication's own ladder note, once they are done.

---

# UK-11 second-pass re-verification

Re-verified 2026-08-07 by the RE-VERIFIER, who made none of these repairs and made no edit to
the paper. Every check below was scripted against `manuscript/MANUSCRIPT.md`, the extracted
`word/document.xml`, `word/footnotes.xml` and `word/comments.xml` of `manuscript/UK11.docx`,
`manuscript/cover-letter.md`, `manuscript/response-to-reviewers.md`, `RESULTS.md`, the results
objects, and an os.walk of the whole workspace. The second-pass report was treated as a claim,
not as evidence.

**Verdict: NOT submission ready.** All four blockers of the first pass are genuinely fixed, and
the seven self-swept items are real. One new defect was introduced, in the same class the first
pass was warned about: fixing one end of a cross-reference without the other. One pre-existing
numeric defect that both passes walked past is recorded so it is not walked past a third time.

## A. The four blockers

1. **Two-sided magnitude bound. FIXED.** "no larger in magnitude", "0.300 pp only" and
   "rules out all but": 0 instances in MANUSCRIPT.md and 0 in the docx. Seven instances of
   "the deepest effect ... admits is 0.300", at abstract L5, Highlight 4 L14, section 1 L33,
   6.4 L294, Figure 5 L300, 7.1 L351 and 9 L399, plus "rules out any reduction deeper than"
   twice in 6.2 (L221, L225) and "admits nothing deeper than" at L302. Counts identical in the
   docx. The bound is arithmetically right: clean-controls CI [-0.29956, +0.45051] from
   coef 0.0754788, se 0.1913440, so the deepest reduction admitted is 0.300 pp and the full
   battery's is 0.164 pp (0.16418).
2. **Section 6.5 group-time sentence. FIXED.** "the one that clears significance" is gone.
   L331 now reads "Two of the three clear five per cent". Recomputed from
   `redteam_summary.json` K5 and `round2_summary.json` P: landlord pooled -0.22261 / 0.14661,
   z 1.518, p 0.129, does not clear; arrears -0.24845 / 0.12151, z 2.045, p 0.041, clears;
   mortgage -0.13081 / 0.025893, z 5.05, p < 0.001, clears. Ceiling ratios 0.24845/0.12289 =
   2.02 (inside 3x) and 0.13081/0.0371746 = 3.52 (outside 3x). Both stated figures are right,
   and L331 explicitly distinguishes the CS ATTs from the full-battery coefficients at 2.47,
   7.35 and 1.73, so it does not contradict L329. Mirrored at `RESULTS.md` line 936.
3. **Live pipeline artefact. FIXED, and verified the hard way.** The amended
   `S_band_exclusion_verdict` expression was extracted from `code/06_round2.py` and evaluated
   against the stored `S_band_exclusion` values and band floor 0.871064. The result is
   byte-identical to `data/processed/round2_summary.json` line 311: 823 characters, equal on
   ==, 0 em dashes, 0 "999", 0 "draws", 0 "zero of". The hand patch is exactly what a re-run
   would write. `code/04_figures.py` line 325 onward now prints the analytic interval and no
   draw count. All 18 Python files in `code/`, `code/v2/` and `manuscript/` parse; all three
   processed JSON objects load.
4. **Reference order. FIXED.** 64 entries, contiguous [1] to [64], list at L409 and Appendix at
   L539 in the markdown, paragraphs 451 and 516 in the docx. 85 in-text bracket groups,
   105 individual markers, first-appearance sequence is exactly 1, 2, 3, ..., 64 with zero
   descents in both the markdown and the docx. Nothing cited that is unlisted, nothing listed
   that is uncited. The five moved entries land on their citation contexts: [60] TS054 at
   L89 and L327, [61] Family Spending at L91 and L341, [62] Green Homes Grant voucher release
   at L92, [63] Robinson 1950 at L109, L167 and L383, [64] Understanding Society at L393.

## B. Dashes and hyphens

Counted per character class, not by eye.

| Deliverable | em U+2014 | en U+2013 | other dash forms | hyphen | per 1k words |
|---|---|---|---|---|---|
| MANUSCRIPT.md | 0 | 0 | 0 | 1004 | 59.1 |
| UK11.docx (w:t and m:t) | 0 | 0 | 0 | 773 | 33.2 |
| cover-letter.md | 0 | 0 | 0 | 9 | 24.9 |
| response-to-reviewers.md | 0 | 0 | 0 | 180 | 56.8 |

Checked U+2011, U+2012, U+2015, U+2043, U+2053, U+2E3A, U+2E3B, U+FE58, U+FE63 and U+FF0D as
well; all zero. The U+2212 characters (125 in the markdown, 139 in the docx, 18 in the response)
are mathematical minus signs. The markdown's 1004 hyphens are 213 in table separator rows,
11 inside inline maths and 780 in prose; the docx's 773 is the same prose population, so nothing
was stripped in the rebuild. The cover letter's nine hyphens are all restored compounds and the
letter reads correctly without further ones. The en-dash-to-"to" conversion in the response did
not damage any compound: every " to " in that file is either a numeric range or ordinary English,
and "region to year", "Callaway to", "two to way" and similar return zero.

## C. Withdrawal sweep, whole workspace

os.walk over every .md, .py, .json, .csv, .txt and the docx, excluding only .venv and
__pycache__, for eight withdrawn or superseded strings.

- "excludes the entire band": 0 in the submission package, 0 in `code/06_round2.py`,
  `code/04_figures.py`, `data/processed/`, `figures/`, `RESULTS.md`, `README.md`, `BLOCKERS.md`.
  Survivors are `attacks/ATTACK-REGISTER-V2.md`, `attacks/V2-ADJUDICATION.md`, this file, and
  `manuscript/red-team/round2-referee-2-econometrician.md`. Audit trail.
- "0 of 999" or "zero of 999" as an exclusion test: 0 in the submission package and 0 in every
  live pipeline file. `code/v2/99_collect.py` and `results/v2_results.json` carry it inside the
  claim-under-test label, which is the attack register's own wording. `RESULTS.md` keeps the
  count under an explicit not-a-test label. Audit trail.
- "a sixth": 0 in the manuscript and docx. Survivors are the register, the run report, the
  adjudication, a docstring in `code/v2/a4_robustness.py`, the objects it writes, one archived
  referee report, and `README.md` describing the correction itself. Audit trail.
- "calibrated from published inputs": 0 outside two archived referee reports and the adjudication.
- "infeasible as treatment effects" for landlord and mortgage: 0 in the manuscript and docx.
  `response-to-reviewers.md` carries it four times, each retaining s.21 and withdrawing the other
  two. `RESULTS.md` withdraws. Survivors are the v2 attack scripts and their outputs.
- "above the band's floor" and "well above the reclassification floor": 0 everywhere.
  Figure 5's caption keeps "lies entirely above the reclassification band", which is the
  coefficient axis and is disambiguated in the same caption by "sign-flipped to the coefficient's
  scale" and "shallower than the band's 0.87 pp floor". Not a contradiction.
- `figures/Figure_5.png` carries only the band label "pure-reclassification band (0.87 to 3.88 pp,
  sign-flipped)". `manuscript/visual_abstract.png` and `visual-abstract.py` render "The deepest
  effect the null's interval admits is 0.300 pp, below the 0.87 pp floor", which is the abstract's
  current wording, so the figure did not need a rebuild.

## D. Cross-section consistency

Title, keywords, JEL codes, abstract, five highlights, section 1, 6.2, 6.4, Figure 5, 6.5, 7.1, 9,
the cover letter and the response all state one thing: the deepest effect the interval admits is
0.300 pp, shallower than the 0.87 pp floor. The cover letter's title string matches the manuscript
title character for character. The cover letter's spec label is now correct: "On controls fixed
before delivery began" against the clean-controls interval, not "a full battery", whose
coefficient is +0.175.

## E. Docx build

- `word/footnotes.xml` carries ids 0 and -1 only; 0 `w:footnoteReference` and 0
  `w:endnoteReference` in the body; `word/comments.xml` holds 0 comments. No content footnotes.
- Author block appears exactly once: one "Kieran Zhane", one "Independent Author", one
  "kieranzhane@gmail.com".
- Every `w:rFonts` is Times New Roman; every `w:color` is 000000. Title 16pt (sz 32), centred,
  `w:ind w:left="1134"` (2cm). Abstract `w:ind w:left="567"` (1cm). 674 body paragraphs, of which
  zero long non-table paragraphs are anything but `jc=both`. 42 headings; the two that are not
  12pt bold left are the title and the centred "Abstract", both pre-existing.
- 85 superscript runs, 0 of them anything but an [n] or [n,m] marker, and the sequence of the 85
  runs is identical to the sequence of the 85 markdown bracket groups. All 64 reference-list
  labels are plain.
- 111 OMML equations, 16 native tables, 5 embedded images.
- Fidelity: every markdown prose line of 80 or more alphanumeric characters appears verbatim in
  the docx text, and no long docx paragraph is duplicated.

## F. New defect introduced by this pass

**The reference renumbering was not carried into `manuscript/response-to-reviewers.md`, which is
a submission deliverable and was correct before the renumbering.** Four stale numbers:

| line | text | now points at | should be |
|---|---|---|---|
| 32 | "ONS Family Spending decile tables ... added as reference [64]" | Understanding Society | [61] |
| 108 | "(Census 2021 TS054, reference [63])" | Robinson 1950 | [60] |
| 123 | "- [63] ONS Census 2021 table TS054 (Tenure)" | Robinson 1950 | [60] |
| 124 | "- [64] ONS Family Spending workbook 1 (FYE 2025), Table 3.1" | Understanding Society | [61] |

Before the renumbering, TS054 was [63] and Family Spending was [64], exactly as the response
states; the first-pass report records them at markdown lines 89 and 91 under those numbers. So
the response was right and this pass made it wrong. Four edits, no rebuild needed, the docx is
not affected.

## G. Pre-existing, still open

1. **The clean-controls coefficient is printed one unit too high in the last digit.** The stored
   value is 0.0754788 (`round2_summary.json` `/O_clean_controls_headline/coef`, and identically
   in `/S_band_exclusion/clean_controls/analytic_coef`, `/Q_treatment_variance_retained/...`,
   and `results/v2_a1.json`), which is +0.075 at three decimals. MANUSCRIPT.md prints **+0.076**
   at section 1 L33, section 6.2 L202 and Table 4 L212, and the docx and
   `response-to-reviewers.md` follow it. `cover-letter.md` prints +0.075. The abstract's +0.08
   and the CI [-0.300, +0.451] are both right, and L598's +0.076 is a different quantity
   (arrears full battery, 0.075784) and is right. This is present in the pre-second-pass docx
   build, so it is not repair-introduced, but a deliverable disagrees with its own archived
   results object and with its own cover letter at the precision printed.
2. `references/verified.csv` still lists TS054 as ref 63 and Family Spending as ref 64, and its
   numbering has never matched the manuscript's for the other data sources (45 to 50 against 57
   to 64). Internal register, pre-existing drift, now stale for those two as well.
3. `code/06_round2.py` still carries about 30 em dashes in comments and in three strings
   (`S_falsifiability_note`, `R_disagreement_with_r2`, `R_verdict`), `code/04_figures.py` one in
   a comment, and `RESULTS.md` its en and em dashes. Internal pipeline records, none reaching a
   deliverable. Same ruling as the first pass.
4. The asymmetry the first pass flagged as an aside, applying the 3x ceiling disposal to the CS
   mortgage ATT in the round that withdrew it elsewhere, is untouched and remains a judgement
   for the adjudication rather than a defect.

## H. What has to happen before this goes to a portal

1. `manuscript/response-to-reviewers.md` lines 32, 108, 123 and 124: [63] to [60] and [64] to
   [61]. Four edits, no rebuild.
2. Decide +0.075 against +0.076 and make the manuscript, the docx and the response agree with the
   results object and the cover letter. If +0.075, that is three edits in MANUSCRIPT.md, two in
   the response, and a docx rebuild.

Neither touches a finding, a results object or the target journal.

---

# UK-11 third-pass final verification

Verified 2026-08-07 by the FINAL VERIFIER, who made none of these repairs. Every check was
scripted against `manuscript/MANUSCRIPT.md`, the unzipped XML of `manuscript/UK11.docx`,
`manuscript/response-to-reviewers.md`, `manuscript/cover-letter.md`, `references/verified.csv`,
`data/processed/round2_summary.json`, the objects in `results/`, and a walk of the whole
workspace excluding `manuscript/red-team/` and `.venv/`. `figures/Figure_4.png` was read as an
image. The two sibling near-submission papers were opened only to establish the house standard
for citation runs.

**Verdict: NOT submission ready.** Five of the seven checks hold. The close-out report is
accurate in everything it claims to have fixed and honest in what it declines. But two blockers
survive that no previous pass caught, and one of them is a false statement made to a referee.

**Pass 3 introduced no new defect.** That breaks the streak: passes 1 and 2 each introduced one.
Both surviving blockers are pre-existing and were missed, not made, by this pass.

## I. The seven checks

| # | Check | Result |
|---|---|---|
| 1 | Abstract count stated = actual = within cap | **FAIL** on the cap only. Stated and actual agree exactly |
| 2 | Letter reference markers resolve | **PASS** |
| 3 | Every number in either letter matches | **PASS**, one wording nit |
| 4 | Withdrawal sweep, whole workspace | **FAIL** |
| 5 | Title / keywords / abstract / results / discussion / conclusion agree | **PASS**, one disclosed residual |
| 6 | Docx integrity and house style | **FAIL** on superscripts, clean on everything else |
| 7 | No new defect introduced by this pass | **PASS** |

## II. Check 1, the abstract

Counting convention: whitespace split; a hyphenated compound is one word, and the 9 hyphenated
compounds in the abstract are counted as 9, not 18; the one inline equation `$r = 0.70$` is
counted as its three whitespace tokens.

- `MANUSCRIPT.md` L5: **277 words**. `response-to-reviewers.md` L85 and L100 both state 277.
  Stated equals actual, exactly.
- `UK11.docx`: **275 words**. The 2-word delta is entirely the OMML object rendering `r = 0.70`
  as `r=0.70`. Character-for-character the two abstracts are otherwise identical. Counting the
  equation as one word gives 275 for both files, which is what Word itself would report.
- Cap 250. Over by 27 (or 25 under the equation-as-one-word convention). The close-out declares
  this and declines it, correctly: rewriting twice-verified abstract prose is not close-out work.
- Recorded for the record: the 250 figure is asserted in the response but is not sourced to a
  publisher record anywhere in this workspace, and "250" appears in no referee report. Round-2 R3
  §5 wrote "Check the journal's current abstract cap ... Aim for ~180." If the guide is nearer
  180 the overage is larger, not smaller. Verify the cap before trimming to a number.

## III. Check 4, the withdrawal sweep, and the blocker

**`figures/Figure_4.png` still carries the withdrawn label "(published headline)".** The first
specification's x-axis tick reads "LA + year FE / (published headline)". The file is embedded
byte-identical (SHA-256 match) in `manuscript/UK11.docx` as `word/media/rId33.png`, so the
withdrawn label ships inside the submission deliverable.

**`code/04_figures.py` L198 hard-codes it**, so a pipeline re-run reproduces it:

    ("LA + year FE\n(published headline)", "H1_twfe_baseline"),

The Figure 5 block at L270 of the same file was updated to `(conventional estimate)`. The
Figure 4 block was not. One of two sites was changed.

**Two live files assert the opposite.** `response-to-reviewers.md` L75, answering round-2 R2
Minor 3: "the caption already reads 'conventional estimate'; **no 'published headline' string
remains**." `RESULTS.md` L413: "The x-axis label '(published headline)' **is replaced by**
'(conventional estimate)'." The *caption* at MANUSCRIPT.md L219 does read "the conventional
estimate". The *plot* does not. R2's objection was that the label reads as a prior-publication
claim, and the label is still on the plot, so the point is unresolved and the referee has been
told in writing that it was resolved. This is the same failure mode the coordinator named:
`response-to-reviewers.md` drifting out of step with the artefact it describes.

Secondary, lower severity: `references/verified.csv` (the row for manuscript ref 43) and
`references/VERIFICATION-REPORT.md` L135 and L143 still characterise the small-area model as
"annually re-estimated" / "annual re-estimation", the wording response L35 reports as corrected
to "periodic". The manuscript itself is correct at L71 ("periodically re-estimated") and L113
("periodic re-estimation"). Live register files, so in scope, but they describe a source rather
than assert a finding.

Everything else in the sweep is clean. No "signature of convergence", no "statistically
indistinguishable", no flat-245%, no all-margin "fragile" in any live file. The 14
"infeasible as treatment effects" hits in `code/v2/` and `results/` are attack labels carrying
an OVERTURNED verdict, not live assertions.

## IV. Check 6, the docx

**Zero superscript citation runs.** All 105 markers render as plain inline `[n]` text.
`vertAlign` appears 0 times in `word/document.xml`. House style is superscript [n], and the two
sibling papers in the same near-submission trio, built to the same standard, have them:
`UK01a.docx` 58 runs, `UK02.docx` 96 runs, contents `['[1]', '[2]', '[3,4]', '[5]', ...]`.

Pre-existing, not from this rebuild: the archived Jul-20 `UK11.docx` also has 0. The cause is
that `_shared-tools/md_to_docx.py` contains no superscript logic and its G4 self-check does not
test for one, so the rebuild reported PASS while emitting a non-conforming citation layer. The
G4 PASS in the close-out report is real; it just does not cover this.

Everything else in the docx passes:

- 0 content footnotes, 0 footnote references in the body.
- Single author block, paragraphs 1/2/3. No duplicate.
- 64 reference entries, ascending 1..64, references before the appendix.
- 105 body citation markers, 64 unique, first-appearance order strictly ascending, no descents,
  none cited-unlisted, none listed-uncited. Identical to the markdown.
- Title centred, 16 pt, 1134 twips (2.00 cm) left and right. Abstract 567 twips (1.00 cm),
  justified. Headings 12 pt bold left. Body 12 pt justified. Times New Roman, colour 000000.
- 111 native OMML equations, 0 stray TeX delimiters.
- 0 bold runs outside headings. 57 italic runs, all inside the reference list on journal and
  book titles, which is the Harvard reference style, not body emphasis.
- **0 em dashes, 0 en dashes, 773 hyphens preserved.** The archived Jul-20 docx had 86 en
  dashes, so this is a genuine gain from the rebuild. Deliverable counts: MANUSCRIPT.md em 0 /
  en 0 / hyphens 1004; response em 0 / en 0 / hyphens 181; cover letter em 0 / en 0 /
  hyphens 9. The 126 and 139 U+2212 are minus signs in numbers, which is correct.
- Content complete: 118 of 118 table rows, all 41 headings, all five figures embedded
  byte-identical to `figures/`.

## V. Checks 2, 3, 5 and 7

**Check 2 passes.** Manuscript reference apparatus: 64 contiguous entries, 105 markers, first
appearance strictly ascending with no descents, no cited-unlisted, no listed-uncited. Response
L32 and L124 `[61]` resolve to ONS Family Spending workbook 1 FYE 2025; L108 and L123 `[60]`
resolve to ONS Census 2021 TS054 Tenure. Both also text-match the claim made about them. The
cover letter carries no numeric markers. The pass-2 drift is genuinely repaired.

**Check 3 passes.** Every number in both letters traced to `MANUSCRIPT.md` or, where declared,
to `round2_summary.json`. Spot values re-derived from the stored doubles: coefficient 0.0754788
to +0.075, se 0.1913440 to 0.191, p 0.6935215 to 0.694, ci95 [−0.2995553, +0.4505130] to
[−0.300, +0.451]; 0.5673586 to 56.7%; 0.3146466 and 0.1731971 to 0.315 and 0.173; 0.5527402 and
0.5008142 to 55.3% and 0.50; −0.9781, −1.3134 to −0.98, −1.31; 0.2995553, 0.8710641, 0.1641782
to 0.300, 0.87, 0.164; 2.4702, 7.3456, 1.7315 and 0.1695566, 0.0467780, 0.0371746; 48.93, 81.55,
244.64 to 49, 82, 245%; 0.0174956, 0.0405753 to 1.75%, 4.06%; 0.3012798 to ~30%; 0.5368748,
0.0402853, 13.3268, 0.3901011, 0.0565250, 6.9014; 341 absorbed across 9 components; 57.23 to
£57; 0.3436109 to +0.344 with p 0.0007168, and 0.3449323 to +0.345 with p 0.00017525 to 0.00018;
0.3194145 to +0.319; 18 cross-checks tallying 17 AGREE and 1 DISAGREE. The cover letter's 0.70,
+0.075 and [−0.300, +0.451] all match, and its title matches the manuscript character for
character.

Tokens absent from the manuscript, all legitimate: 1999 (the EU 2018/1999 regulation number,
which response L38 correctly says was *not* added); 2,061 and 295 (N and cluster count, sourced
to `round2_summary.json` and explicitly declared as not reported per row in the paper);
0.0007 and 0.00018 (extra-precision p-values, correct); −0.84 and +0.011 (R2's own numbers,
quoted from the recorded disagreement); 250 (the cap itself).

Nit, pre-existing and unchanged by this pass: response L72 says "The 72.4% headline and the
qualitative claim survive" in the same sentence that reports the correction to 72.0. The
manuscript carries 72.0% as the live value (L241, L249) and 72.4% only as the superseded
within-authority-only alternative (L251). Readable as "the headline that was 72.4% survives at
72.0%", which is what RESULTS.md L572 says, but an editor comparing memo to paper will trip.

**Check 5 passes.** Title identical across MANUSCRIPT.md, UK11.docx, cover-letter.md and
response L3. Abstract, Highlights, §6.2, §6.4, §7.2 and §9 all carry the same null and interval
at their respective precisions (+0.08 / +0.075, p 0.69 / 0.694, [−0.30, +0.45] /
[−0.300, +0.451]), the same 0.300 against 0.87 exclusion, the same 0.87 to 3.88 band, the same
49 to 245%, r = 0.70, 296 authorities, 3.64 million measures, £15 billion. §7.2 L361 now quotes
the interval, so M2 holds in the discussion as well as the abstract.

One disclosed residual: the keyword list at L19 still contains "measurement reactivity", a term
appearing nowhere else in the manuscript and one the paper's own §1 argument denies, since the
reflexivity arrives "through honest arithmetic rather than through gaming". Round-2 R3 minor 7
asked for it to be dropped for exactly that reason; response L47 records the keyword as
unchanged. Keywords disagree with the body, but it is declared.

**Check 7 passes. No new defect.** The four +0.076 to +0.075 sites (L33, L202, L212, L361) are
all the clean-controls coefficient, stored 0.0754788, and are now right; the two surviving
+0.076 at L321 and L598 are the arrears full-battery coefficient, stored 0.0757842, and are
correctly left alone. `references/verified.csv` re-checked in full: 52 rows, all 52 text-match
their manuscript entry, no duplicate numbers, strictly ascending, and the 12 gaps are exactly
the 12 declared (9, 10, 11, 25, 26, 27, 28, 29, 30, 42, 43, 49). No verification record was
fabricated. The docx rebuild lost nothing and removed 86 en dashes. The §7.2 interval, the
"(Rev 5)" removal and the two 250-cap corrections are all present and correct.

## VI. What has to happen before this goes to a portal

1. **Figure 4.** Change `code/04_figures.py` L198 to `(conventional estimate)`, regenerate
   `Figure_4.png`, re-embed, rebuild the docx. Then correct `response-to-reviewers.md` L75 and
   `RESULTS.md` L413, which currently assert a state of affairs that is not true. Do the artefact
   first and the sentence second, in that order.
2. **Superscript citations.** Either teach `_shared-tools/md_to_docx.py` to emit superscript runs
   for `[n]` markers, as UK-1a and UK-2 already carry, and add it to the G4 self-check so this
   cannot pass silently again, or record a deliberate house-style exception for UK-11. It cannot
   stay an unnoticed difference from its two siblings.
3. **Abstract.** Confirm the Ecological Economics cap from the publisher's guide, then trim to
   it. 27 words at 250; more if the guide is nearer 180.
4. Optional, cheap: `references/verified.csv` and `references/VERIFICATION-REPORT.md`
   "annual re-estimation" to "periodic"; response L72's "72.4% headline"; the
   "measurement reactivity" keyword.

Items 1 and 2 are blockers. Item 3 is disclosed and known. None of the four reopens a finding,
a results object or the target journal.

---

# UK-11 envelope-repair verification pass

Verified 2026-08-07 by the ENVELOPE VERIFIER, who made none of these repairs. Every check was
scripted against `attacks/envelope_check.json` (read as the artefact of record, never transcribed
from a table), `manuscript/MANUSCRIPT.md`, the unzipped XML of `manuscript/UK11.docx`, both letters,
`RESULTS.md`, `README.md`, a walk of the whole workspace excluding `.venv/`, `__pycache__/` and
`manuscript/red-team/`, and the rendered `figures/Figure_4.png`, `figures/Figure_5.png` and
`manuscript/visual_abstract.png` read as images.

**Verdict: NOT submission ready.** Four of the seven checks hold outright. The withdrawal itself is
real, complete in the manuscript and the docx, and correct to the last digit against the artefact.
Three checks fail, and two of the three failures are in `response-to-reviewers.md`, which has now
produced a defect on every pass of this paper.

## The seven checks

| # | Check | Result |
|---|---|---|
| 1 | Envelope finding stated in manuscript and docx with winning cell; no single cell's interval presented as a family bound | **PASS** |
| 2 | Every defect in this file, all dated passes, still closed | **PASS** on substance, one ordered correction not made |
| 3 | Withdrawal sweep, whole workspace including code/, data/processed/, figures, docx | **FAIL** |
| 4 | Every number and reference marker in both letters matches the manuscript | **FAIL** |
| 5 | Abstract count as stated equals real count; asserted cap sourced | **FAIL** on the count, PASS on the cap |
| 6 | Docx integrity and house style | **PASS** |
| 7 | No new defect introduced | **FAIL** |

## I. Check 1. The envelope finding, re-derived not re-read

Recomputed every published extreme from `all_cells` in `attacks/envelope_check.json` rather than
from any table. The 252-cell product, the 72-cell narrow family (both `imd_avg_score` and `region`
present) and the 24-cell tightest reading all reproduce, and every figure the manuscript prints is
exact:

- Published cell +0.0755, se 0.1913, p 0.6935, [-0.2996, +0.4505], N 1,776, 296 clusters.
- 252 cells: min b -4.9987 (se 1.1325, p 1.43e-05), max b +2.7123, min L -7.2185, max U +4.2451.
  97 significantly negative, 92 with b at or below -0.87.
- 72 cells: min b -1.3814 (se 0.4658, p 0.0033), max b +1.0807 (se 0.4270, p 0.0119),
  min L -2.2944, max U +1.9885. 8 significantly negative, 8 with b at or below -0.87,
  19 with L at or below -0.87.
- 24 cells: min b -1.1884 (se 0.3803, p 0.0020), min L -1.9338, 4 significantly negative, all four
  at or beyond -0.87.
- Window profile, star comparisons (15 of 252 at 5.95%, range [-1.4041, +0.8059], true min outside
  by 3.5947; 10 of 72 at 13.9%, range [-0.9633, +0.8059], outside by 0.4181): all exact.

The finding is carried in the abstract, Highlights 3 and 4, section 1, section 6.2, the Figure 5
caption and new Appendix Table A8 Panels A, B and C, and all of it is present in the docx. Winning
cells are given in section 1, section 6.2 and Table A8 Panel A.

**The repair used artefact-verified cells where `ENVELOPE-CHECK.md` itself is wrong, and it was
right to.** Independently confirmed both attribution errors that document still carries:

- §4(a) attributes max U = +4.2451 to `hh_census2021`+`imd_avg_score` · lagged cumulative stock ·
  2019-2022 · hh-weighted. That cell's U is **+4.0853**; it is the max-**L** cell (L = +1.1834).
  The true max-U cell is `imd_avg_score` alone at the same treatment, window and weighting.
- §4(b) attributes max U = +1.9885 to "as max b". U at the max-b cell is **+1.9177**. The true
  max-U cell is `hh_census2021`+`imd_avg_score`+`region` · **contemporaneous** cumulative stock ·
  2019-2022 · hh-weighted.

Table A8 rows for max U print the corrected cells in both panels. `ENVELOPE-CHECK.md` is unedited
and is the nominated current authority for that folder, so those two rows should be corrected there
too; nothing downstream depends on them.

Scanned all four deliverables for bound-over-specifications language ("excludes the band or floor",
"lies clear or outside or below", "rules out", "bounds the effect", "registers less than"). Every
surviving occurrence sits inside an explicit withdrawal or an "earlier draft" attribution. No
sentence in the manuscript, the docx, the cover letter or the response presents a single cell's
interval as a bound over specifications.

## II. Check 6. The docx

The second blocker of pass 3 is genuinely cleared and the rebuild is clean throughout.

- **85 superscript citation runs** (`w:vertAlign w:val="superscript"`), was 0. All 85 are `[n]` or
  `[n,m]` markers, 65 distinct strings, none anything else. All 64 reference-list labels are plain.
- 64 reference entries, contiguous [1] to [64], first-appearance order exactly 1, 2, 3, ..., 64
  with zero descents, nothing cited-unlisted, nothing listed-uncited. References at paragraph 459,
  Appendix at 524, so the list precedes the appendix.
- 0 `w:footnoteReference` in the body; `footnotes.xml` carries only ids 0 and -1. No content
  footnotes. `comments.xml` empty.
- One author block, paragraphs 1 to 3, no duplicate.
- Every `w:rFonts` is Times New Roman (1,569 of 1,569); every `w:color` is 000000 (1,569 of 1,569).
  One run at sz 32 (16pt), the title, centred at `w:ind` 1134 twips = 2.00 cm. Abstract at 567
  twips = 1.00 cm, justified. All other 1,568 runs at sz 24 = 12pt. Headings 12pt bold left.
- 0 bold runs outside headings. 57 italic runs, every one inside a reference entry on a journal or
  book title, which is Harvard style and not body emphasis; 0 italic runs outside the list.
- **0 em dashes and 0 en dashes** in the docx text and in the raw XML including attributes; 834
  hyphens and 178 U+2212 minus signs preserved. U+2011, U+2012 and U+2015 all zero. `MANUSCRIPT.md`
  is likewise 0 and 0, with 1,114 hyphens and 161 minus signs.
- 5 figures embedded, all five byte-identical by SHA-256 to the regenerated PNGs in `figures/`.
  19 native tables, 122 OMML equations, 3 `m:oMathPara`.
- The docx abstract differs from the markdown abstract by exactly one character, a U+00A0 where the
  markdown has a space. Nothing else.

## III. Check 2. Prior defects, re-tested

All re-tested by script. Pass 1: "no larger in magnitude", "0.300 pp only" and "admits effects no
larger" are 0 in the manuscript, the docx and the response; "the one that clears significance" is 0;
the amended `S_band_exclusion_verdict` still carries no "999", no "draws" and no "zero of"; the
reference order holds. Pass 2: response markers [60] and [61] resolve correctly at L50, L126, L141
and L142; the only two surviving "+0.076" in the manuscript are at L337 and L616 and are both the
arrears full-battery coefficient (stored 0.0757842), correctly left alone. Pass 3: the Figure 4
blocker is fixed at source (`code/04_figures.py` L202, with a do-not-reinstate comment at L198 to
L199), the PNG was regenerated and reads "(conventional estimate)" on the plot, confirmed by reading
the image, and the corrected PNG is the one embedded in the docx; `RESULTS.md` no longer asserts the
false Rev 4 fix and now records that it never reached the source.

**One ordered correction was not made.** Pass 3 §VI item 1 required correcting *two* sentences after
the artefact fix. `RESULTS.md` was corrected. `manuscript/response-to-reviewers.md` L93 was not:
it still reads, in the round-2 R2 reply, "3 (Figure 4 'published headline' label): the caption
already reads 'conventional estimate'; no 'published headline' string remains." That sentence is now
true of the artefact, so it is no longer a false statement to a referee, which is why check 2 is not
failed outright. But L118 of the same letter now tells the same referees that the Rev 4 fix was
"having never reached the rendered file". A referee reading L93 and then L118 is told both that the
Rev 4 reply was accurate and that it was not. One deliverable, two accounts of the same event.

## IV. Check 3. Withdrawal sweep. FAIL, three live pipeline survivors

The deliverables are clean. `code/04_figures.py`, `manuscript/visual-abstract.py` and the three
rendered images are clean and now read their family numbers from `attacks/envelope_check.json` at
draw time, with two assertion guards at `visual-abstract.py` L116 and L117 that abort the build if
the family stops being 72 cells or stops reaching the band floor. Panel 3 reads "The family overlaps
the band". Figure 5 shows the family box crossing the band. All correct.

But **the withdrawn exclusion is still generated, in its own voice, by live pipeline source**, and
a re-run reproduces it into two processed outputs. None of this appears in the repair report's
`not_fixed` list.

1. `code/06_round2.py` L611 to L628 writes `S_band_exclusion_verdict`: "The published local rate
   registers LESS than the MINIMUM mechanical reclassification from local delivery ... so every
   reclassification floor above 0.300 pp lies outside both intervals, which includes the 0.87 pp
   floor and every cell above it." Lands at `data/processed/round2_summary.json` L311.
2. `code/06_round2.py` L629 to L639 writes `S_falsifiability_note`: "EXCLUSION is the falsifiable
   direction and is the result the paper should lead with ... the exclusion result is not an
   artefact of a conveniently high grid floor." Lands at `round2_summary.json` L312. The repair
   struck the mirror of this paragraph in `RESULTS.md` and left its source untouched.
3. `code/v2/a1_band.py` L215 to L217 writes `interval_supported_statement`: "the interval excludes
   every reclassification floor above {B_star} pp". Lands at `results/v2_a1.json` L89 and
   `results/v2_results.json` L332.

This is the same failure mode and the same file that pass 1 §2 caught and pass 2 §A.3 closed for the
"0 of 999" wording. That earlier fix still holds; the file has simply drifted again against the
newly withdrawn claim. These are not audit-trail documents and they are not attack-code labels
recording a claim under test: they are the pipeline asserting a withdrawn finding as its own verdict.

Legitimately left alone: `attacks/ATTACK-REGISTER-V2.md`, `V2-RUN.md`, `V2-ADJUDICATION.md`, this
file, `code/v2/a2_interval.py` and `99_collect.py` and the objects they write (attack labels naming
the claim under test), and `manuscript/red-team/`. `RESULTS.md` carries the withdrawn wording only
inside the Rev 5 box under "What was claimed", inside strikethrough, or in quoted historical tables.

## V. Checks 4, 5 and 7. The abstract count

**The abstract is 250 words, not 251.** Counted three ways, and the docx agrees independently:

| Convention | Count |
|---|---|
| Whitespace split, hyphenated compounds once (the letter's stated convention) | **250** |
| Inline equation `$r = 0.70$` as one token (the letter's second convention, and how Word counts) | **248** |
| `UK11.docx` abstract paragraph, whitespace split | **248** |

`manuscript/response-to-reviewers.md` states **251** at L103 and again at L118, and **249** at L103.
Both are one too high, in both conventions, in a submission deliverable. The repair report's own
notes say 250 and 248, so the report and the artefact it produced disagree with the letter it wrote.

This is worse than an off-by-one, because of what the letter does with the number. L118 answers
round-2 R3's request for an abstract of 250 words or fewer with "the abstract is now 251 words",
and L103 says the abstract "is therefore written to 251 words so that the question does not arise
under the commonly cited figure". The letter reports the paper one word **over** a cap it is in fact
one word **under**. An editor checking the count will find the paper compliant and the memo wrong.

That is check 4 failed and check 5 failed on the count. It is also check 7 failed: pass 3 recorded
"Stated equals actual, exactly" at 277 words, and the Rev 5 rewrite broke a property that held.

**The cap itself is handled correctly and check 5 passes on that half.** L103 states plainly that
the 250 figure is not sourced to a publisher record in this workspace, that "250" appears in no
referee report, that the Elsevier guide could not be retrieved because ScienceDirect returns HTTP
403 to automated requests, that third-party templates corroborate it but are not the publisher, and
that round-2 R3 suggested nearer 180 which would make the overage larger. No unsourced cap is
asserted to the editor as fact. That is the right disposal of an unverifiable number.

Everything else in both letters checks out. Tokenised every numeric string in each and matched it
against the manuscript: `cover-letter.md` has **zero** unmatched tokens, and its title matches the
manuscript character for character. The response's unmatched tokens are the abstract-cap discussion
(180, 250, 251, 249, 403), "over-252-cells" (a tokenising artefact of 252, which is in the
manuscript), and the set pass 3 already cleared as legitimate: 1999 (the EU regulation number),
2,061 and 295 (declared to `round2_summary.json`), 0.0007 and 0.00018 (extra-precision p-values),
and -0.84, -2.21, -0.008 and +0.011 (R2's own numbers and the pipeline's, quoted from the recorded
disagreement at `RESULTS.md` L939 to L975).

## VI. Also recorded, not blockers

- Manuscript §8 discloses that 252 is a lower bound and names the missing lagged-annual-flow
  treatment level, but not the `candidate_space.py` `TypeError` that left `code/05_redteam.py`
  unaudited. The repair report claims §8 discloses it. `RESULTS.md` L87 to L89 does; §8 does not.
  The substantive disclosure, that the count understates the space, is present.
- The shared-tool bug is untouched and correctly disclosed: `_shared-tools/candidate_space.py`
  raises `TypeError` rather than `DiscoveryError` on `code/05_redteam.py` (module-level `hdr = None`
  at L914 consumed as `range(hdr + 1, ...)` at L639 and L925; `_resolve`'s `BinOp` branch adds
  unguarded).
- The A2 admissibility gate that retired the correct 252-cell sweep is documented and not repaired.
  Any re-run of that attack fails the same way.

## VII. What has to happen before this goes to a portal

1. **`manuscript/response-to-reviewers.md` L103 and L118: 251 to 250 and 249 to 248**, and rewrite
   the two sentences that reason from being over the cap, since the paper is under it. No rebuild;
   the manuscript and docx are already correct.
2. **`manuscript/response-to-reviewers.md` L93.** Amend the round-2 R2 Minor 3 reply so it does not
   contradict L118 about when the Figure 4 label was actually fixed.
3. **`code/06_round2.py` L611 and L629, and `code/v2/a1_band.py` L215.** Restate the three strings
   so a re-run does not regenerate the withdrawn exclusion, then re-run or hand-patch
   `data/processed/round2_summary.json` L311 and L312, `results/v2_a1.json` L89 and
   `results/v2_results.json` L332 to match, as pass 2 did for the "0 of 999" wording.
4. Cheap and optional: correct the two max-U winning cells in `attacks/ENVELOPE-CHECK.md` §4(a) and
   §4(b); add the unaudited-file blind spot to §8.

Items 1, 2 and 3 are blockers. None of the four touches a finding, a results object, the derived
252-cell family or the target journal. The withdrawal itself is sound and the docx is clean.
