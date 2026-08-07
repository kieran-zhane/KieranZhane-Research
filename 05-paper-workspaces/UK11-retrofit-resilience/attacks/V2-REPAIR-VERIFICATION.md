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
