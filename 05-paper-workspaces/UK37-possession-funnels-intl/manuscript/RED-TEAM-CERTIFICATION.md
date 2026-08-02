# UK-37 red team and certification: NOT submission ready

Run 2026-08-02. Three independent referees, a repository-wide withdrawal sweep with a
programmatically harvested target list, a Methods-against-code check over every statistic
in the manuscript, and a mechanical certifier.

## Outcome

submission_ready: False
Referee recommendations: major revision, major revision, major revision
Withdrawal sweep clean: False (181 files scanned)
Methods-against-code: 81 statistics resolved, 0 unresolved, 3 mismatches

## Blocking

- WITHDRAWN CLAIM SURVIVES. 'tiling identity' at MANUSCRIPT.md:56, sec2_methods.md:23 and UK37.docx. C4 was overturned at M4 and dropped from the claim list; 'tiling identity' is an explicit round-3 sweep target. Rename the check (it is used only as a run-validity gate). 'the tiling residual' at :50 is the same family.

- METHODS-CODE MISMATCH, scale. 2.8 says h_screen 'forms the inverse count sum on the first and last complete calendar years'. meascore.py:797 computes sum_inv = 4.0 * (1/P_first + 1/P_last). A reader implementing the sentence gets phi_max and H four times too large.

- METHODS-CODE MISMATCH, statistic. 2.8 declares the screening counts are on H_screen_at_phi_min_grid and that the two H statistics are 'never interchangeable'. 222 is headroom at Poisson dispersion and 146 of 246 is on H_screen_at_phi_screen. Name the third quantity; write '222 unable to pass even at Poisson dispersion'.

- METHODS-CODE MISMATCH, window. [0.6891, 5.8286] at 26, 131 and 199 is certified but no code line produces it: rereg.py:441 uses 69 quarters. It exists only as repairs_applied[1]. Either repair m11() or state in Methods that the quoted interval is the registered-window recomputation.

- SELF-CONTRADICTION, same estimator. 131 gives the governing bridge lower bound as 0.6891 (68 quarters); 133 and 199 give it as 0.670966 (69 quarters) two sentences later, with no signal that the windows differ. Recorded as OI-1; must be disclosed or reconciled in prose.

- UNCERTIFIED PANEL GENERALISATION. Retitle 4.2 and delete 'common rather than exceptional' at 6; delete 'no series in the panel is rescued by the counts it carries'; disclose panel composition at 2.8 and the event-floor complement at 3.7.

- WITHDRAWAL-PHRASE HIT. 3.7 'both series of the demonstration set'. Change to 'both books of the demonstration panel'.

- UNDISCLOSED VARIANCE ESTIMATE. Report M12's moving-block bootstrap SE 0.28332 beside 0.786018, label 3.03622 as the bootstrap rather than a dispersion choice, and state that the registered overturn at se_bs <= 0.20 did not fire. With the 15-annual-point and bridge-straddling caveats.

- MISNOMER. Replace 'design-based' with 'model-based' in the keyword list and at 1, and fix the superpopulation in one paragraph at 2.2.

- REFERENCE RECORD STALE. references/VERIFICATION.md verifies a 49-reference version from 2026-07-30; the manuscript now has 32. It does not cover the current list.

- REPOSITORY SWEEP NOT CLEAN. RESULTS.md is still the withdrawn round-2 paper (28 hard tokens, 65 instances, including the D-Group 3 headline under '## What survives'); SPEC-MEASUREMENT.md section 7 was never extended with round 4; MEASUREMENT-LIT.md:721 carries live drafting advice for the overturned 'neither reading is licensed' frame and :335 carries rho_stable = 3.62.

## Assertions the certification does not license

- 4.2: 'no series in the panel is rescued by the counts it carries'. Not in any certified sentence, and backwards: 100 of 245 computed rows fail the event floor (I recomputed), the 222 group has median 27 events against a floor of 25, median phi_min_grid 1.549845. Also hits the withdrawal directive 'any sentence asserting the width floor binds before the event floor as a finding'.

- 4.2 heading 'The condition is not peculiar to one table' and 6 'the condition is common rather than exceptional'. Certification licenses the bare count only (245 of 245, 222). Panel is 214/246 Ministry of Justice, 210/246 individual-court grain, 13 national. No generality claim is certified.

- 1 and keyword list: 'design-based power', 'a design-based statement'. MLAR is a regulatory census; every SE here is model-based quasi-Poisson. Uncertified and a misnomer at this journal.

- 2.8: 'the screening counts reported below are on H_screen_at_phi_min_grid'. False for 222, which the certification itself traces to headroom at Poisson dispersion, and false for 146 of 246, which M29b computes on H_screen_at_phi_screen. Three statistics, two named.

- 3.7: 'on both series of the demonstration set'. Direct hit on the withdrawal phrase 'any statement that the demonstration set contains more than one real series', and contradicts 1 and 5. 0.041911 and 0.104149 are the two books of one series. (The certified M27 sentence carries the same defect; the fix is 'both books of the demonstration panel'.)

- 2.3/3.3: 2016, 2017, 2020 and 2021 excluded as endpoint years while 2025 is retained and adjudicates, though 3.3 documents a change at 2025Q2. The stated rule does not distinguish the cases.

## Overreach

- Screening panel read as a claim about published statistics in general (4.2 heading, 6 'common rather than exceptional') rather than about 245 computed possession and foreclosure series from five publishers, 87 per cent one publisher, 85 per cent court rows.

- The panel is carried as support for the paper's dispersion-not-counts thesis when the panel points the other way: 222 of 245 fail at Poisson dispersion, i.e. on thin counts, and 100 of 245 fail the event floor.

- 3.4 and 5 present 3.03622 as one of four 'dispersion choices'. It is the moving-block bootstrap bound ratio; its SE is 0.28332, the only registered variance estimate not assuming independent quasi-Poisson cells, and it is never reported. M12's registered overturn at se_bs <= 0.20 did not fire and that is not stated.

- Title, abstract and 3.1 say the table 'asserts' the 5.6965 contrast. Certification certifies the figure, not the verb; 3.1 itself says four lines later 'the quantity a reader of the table would form'. All three referees raised it. (Verb is certified verbatim, so recommended rather than blocking.)

- No scope-of-verdict statement. The verdict binds one estimand on eight cells at a 0.20 width floor, but nothing in the paper says so, so 'cannot be read' reads as a verdict on MLAR.

- 4.2 and 4.3 recommend the screen to producers without its recorded error direction: M27's two control disagreements (0.435209, 0.550265) both predict failure against a realised pass, which is conservative and is good news for the tool.

## Certifier reasoning

I read the protocol, the governing certification, the manuscript line by line, and reproduced the disputed quantities from measurement_final.json rather than trusting the reports.

Sweep. Running the withdrawal_target_list against normalised manuscript text gives only two numeric hits, both benign: 0.41044 inside M25's mandatory statement, its registered exception, and 661 twice inside DOIs. Zero literal phrase hits, zero em dashes, zero en dashes. But the target list in measurement_final.json is the round-4 additions layer only; the round-3 list still governs, and 'tiling identity' from C4 survives in the manuscript, the section source and the docx. That is a surviving withdrawn claim.

Recomputation. From the 245 computed M34 rows I get 222 with phi_max_screen below 1, matching the certification's traceability route. That route is headroom at Poisson dispersion, not at phi_min_grid, so 2.8's declaration about which statistic backs the counts is false, and M29b's own columns_carry puts 146 of 246 on the third statistic again. I also get 100 of 245 failing the event floor, median 27 events in the 222 group, and composition 214 Ministry of Justice, 210 court grain, 13 national. That kills 4.2's 'no series in the panel is rescued by the counts it carries': carried to the panel, the paper's own thesis inverts.

M22's four figures are registered, phi_annual, block_bootstrap and phi_min_grid. 3.03622 is the bootstrap at SE 0.28332, and the register's M12 overturn condition was 'block-bootstrap SE at or below 0.20', which did not fire. Reporting the ratio while suppressing the SE and calling it a dispersion choice is the paper's most exposed flank.

I confirmed the code reads sum_inv = 4.0 * (1/P_first + 1/P_last) at meascore.py:797 and that 2.8 omits the factor.

Both recorded gaps are still open and nothing was fabricated to close them: the four screening-panel publishers appear zero times in MEASUREMENT-LIT.md and carry no citation markers at 2.8, and exactly nine journal-article references carry no DOI ([3],[4],[6],[8],[10],[15],[22],[25],[27]). But VERIFICATION.md documents a 49-reference version, so no current record covers them.

What is right. UNDERPOWERED is never converted into a verdict about conduct regulation in either direction; C15 and C16 are stated in weakened form everywhere; the deleted second application is described as attempted and deleted on evidence, attributed to CONDITION A and never to M31; the M25 mandatory statement is printed with no 2015Q4 anywhere; the M29b companion sentence and the 245-plus-one restatement are present; 2.4 is labelled structurally empty and carries no count.

Referee points I judge non-blocking: the 'asserts' verb (certified verbatim, but three of three referees), the naming of the 2016 change, the comparability-over-time engagement, the 2025 endpoint rule, the factor-of-two circularity, and the screen's error direction. Blocking: the eleven above.

## Certifier notes

Manuscript is close but not submittable. Eleven blocking items, of which four are Methods-vs-code and two are surviving-withdrawal. None requires a rerun; nine are prose, one is a code repair (rereg.py m11 window), one is repository hygiene. The substantive risk is the screening panel: the panel fails predominantly on thin counts, which is the opposite of the single-series finding, so every sentence that carries the panel beyond its bare count must be re-scoped. Nothing in the paper reads UNDERPOWERED as a verdict about conduct regulation; that guard held. Files: /Users/kieranzhane/Desktop/Desktop - Kieran's MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/UK37-possession-funnels-intl/manuscript/MANUSCRIPT.md, .../manuscript/sec2_methods.md, .../manuscript/UK37.docx, .../code/meas/meascore.py, .../code/meas/rereg.py, .../results/measurement_final.json, .../references/VERIFICATION.md, .../RESULTS.md, .../SPEC-MEASUREMENT.md, .../references/MEASUREMENT-LIT.md. No git commands run; no manuscript edited.

## Methods-against-code mismatches

- SCALE. code/meas/meascore.py:797 (h_screen) computes sum_inv = 4.0 * (1/P_first + 1/P_last). MANUSCRIPT.md:96 (section 2.8) says the function 'forms the inverse count sum on the first and last complete calendar years' and never states the factor 4. A reader implementing the sentence as written gets phi_max and H four times too large. No printed number is wrong; the Methods sentence is.

- WINDOW. code/meas/rereg.py:441 (m11) and code/meas/rereg.py:652 (m23_case) both set span = M.common_quarters(pan), which is 69 quarters to 2026Q1, giving phi_span 331.1928 and the withdrawn interval [0.670966, 5.985667]. MANUSCRIPT.md:26, 131 and 199 quote the registered 68-quarter interval [0.6891, 5.8286], which is correct per the certification but which NO line of code produces: it exists only as repairs_applied[1] in results/measurement_final.json. The repository cannot regenerate the quoted figure.

- WINDOW, internal to the manuscript. code/meas/rereg.py:642 (m23_case). MANUSCRIPT.md:133 and 199 quote the governing-dispersion bridge lower bound as 0.670966, which is the 69-quarter window, in the sentence immediately after MANUSCRIPT.md:131 gives the same governing bridge bound as 0.6891 on the 68-quarter window. Same estimator, two windows, no signal to the reader that they differ. Certification licenses each separately (C11, C23) and records it as OI-1, but the manuscript reads as self-contradictory.

## Withdrawal sweep survivors

- REAL RESULTS.md: never rebuilt for the measurement paper. Title line 1 still 'the conduct-regulation perimeter and mortgage possession compression inside one country'. 28 hard tokens, 65 instances, incl. the withdrawn D-Group 3 headline asserted under '## What survives' (l.485+): 6.637 (l.144,157,488), 169.78 (l.95,488), 25.58 (l.110,488), 93.85 (l.95,489), 108.53 (l.110,489), 7.674 (l.144,151,223,228,489,491), 7.313/8.059 (l.144,223,228,490), 6.454 (l.143,223,228); the 6,720-cell cut 6,720 (l.181,209,305,405,501), 107,520 (l.184), 1.647 (l.204,209,502), 1.650 (l.202,209), 2.512 (l.203,209), 0.297 (l.195,214); robustness 4.281/5.600 (l.224,225), 4.148 (l.224,225,263), 12.960 (l.226), 3.957 (l.229), 5.774 (l.231), 34.168 (l.236); boundary move 0.978 (l.253,254,266), 0.487 (l.253,266); US arm 1.727 (l.352,355), 9.66 (l.363), 181,514 (l.343), 145,112 (l.344)

- REAL SPEC-MEASUREMENT.md: 18 hard tokens OUTSIDE its own section 7 drop register (section 7, l.675-748, correctly demoted). Section 6 still registers claims struck at rounds 3 and 4: C4 'tiling identity' (l.213,357,415) and 'log residual of 0.0' (l.416); C8 0.5182/0.6899/0.3466 (l.443), 0.46868/0.7014/0.2359 (l.444); C21 '2.6 to 3.9' (l.535); C22 3.6175 (l.471), 3.62 (l.541); C25 '9 of 45' (l.559), 2015Q4 (l.560,561); C28 2015Q4 (l.587); C32 'the Irish panel' (l.617); C34 'far above Poisson as a rule' (l.633), 'systematically overconfident' (l.635); C36 'which protocol v2 section 2 does not permit' (l.649). Root cause: section 7 carries rounds 1 to 3 only and was never extended with round 4's additions

- REAL manuscript/MANUSCRIPT.md l.56 and manuscript/UK37.docx para 28: 'tiling identity'. C4 was overturned at M4 and dropped from the claim list entirely; 'tiling identity' and 'log residual of 0.0' are explicit round-3 sweep targets. Used here as a run-validity gate ('checked to a log residual below 10^-9 ... a larger residual voids the run'), not as a finding, so it is the mildest class, but the phrase is on the list. Only hard hit in either file

- REAL manuscript/sec2_methods.md l.23 'tiling identity' (same sentence) and l.59 '2015Q4' inside the M25 mandatory statement. MANUSCRIPT.md l.92 carries the same mandatory statement written as 'the break the scan selected'; the section source was not aligned with the assembled manuscript or the docx, both of which are free of 2015Q4

- REAL references/MEASUREMENT-LIT.md l.335 and l.721: 'rho_stable = 3.62', withdrawn at D21 in any form. l.721 is worse than the number: it is drafting advice to 'Lead with the double refusal ... the data license neither the headline nor the withdrawal', which is the 'neither reading is licensed' framing overturned at C24 and still on the operative phrase list

- SUPERSEDED (claim-bearing, on disk, not the submission, not counted in clean) manuscript/response-to-reviewers.md: 21 hard tokens still arguing the withdrawn round-2 headline: 7.674 (l.65,66,223,301,303), 7.313/8.059 (l.65,301), 6,720 (l.87,100,317), 107,520 (l.87), 1.647 (l.100,318), 6.637/169.78/25.58 (l.63), 93.85/108.53 (l.64), 0.978/0.487 (l.314)

- SUPERSEDED code/9v_visual_abstract.py l.13,132 '6,720' and l.57 '0.978'; its output figures/visual_abstract.png has no text layer. STAGE0.md l.82 '5,350,000' and l.87 'matched severity'

- LEGITIMATE, not counted: attacks/ 12 files (CERTIFICATION-MEASUREMENT.md 88 hard, V2-RUN.md 42, CERTIFICATION-REPAIR-ROUND.md 25, MEASUREMENT-RUN.md 23), results/ 14 files (withdrawal_sweep.json 140, perimeter_panel.json 110, measurement_final.json 32, which carries the target list itself), code/ pipeline 24 files, data/ 19 files. These are the record of the strike

## Sweep notes

SCRIPT. code/13_withdrawal_sweep.py rewritten; nothing is hand-typed. Targets read from S1 measurement_final.json withdrawal_target_list (26 numbers, 19 phrases), S2 CERTIFICATION-REPAIR-ROUND.md 'Additions to the withdrawal target list' and 'Untested or dropped', S3 CERTIFICATION-MEASUREMENT.md 'Withdrawn claims', S4 round-1/2 numbers harvested from results/*.json. Harvest rule: quoted strings plus numerals with 2+ decimals or a thousands separator, taken from the bullet's 'Sweep target(s)' clause up to the sentence boundary where one exists. That structural rule is what excludes claim ids, years and quarter labels without a stop list, and drops C21's permitted 2.9767. Yield 224 numeric tokens, 36 phrases, 9 non-literal directives. Output results/withdrawal_sweep_measurement.json (632 KB), exit 1.

THREE HARVEST DEFECTS FOUND AND FIXED, each of which would have faked a clean sweep. (1) Possessive apostrophes broke quote pairing, so "C25's ... 'a', 'b'" harvested ", " as a target and matched 274 times in RESULTS.md alone. (2) Every markdown file is hard wrapped, so '9 of 45' split as "9 of\n45" was invisible; phrase and multi-word numeric matching now runs on a whitespace-normalised copy with an offset map back to real line numbers. That fix alone surfaced 4 further SPEC survivals. (3) Numerals were leaking from permission clauses into the target list.

SUBSTRING TRAP. 661: three raw occurrences, all correctly excluded and logged: RESULTS.md '2.363 to 2.661' (decimal point immediately before), MANUSCRIPT.md and UK37.docx 'doi: 10.1007/s10661-018-6900-3' and 'doi: 10.2307/2347661' (inside a DOI). Zero survivals; the manuscript uses the restated 690. 246 is never swept bare: the operative targets are '246 series' and '245 of 246', neither of which occurs anywhere, and MANUSCRIPT.md l.159 carries the certified restated form '146 of the 246 rows read, those rows being the 245 computed screening series plus one demonstration row'. Other logged exclusions: 2.06 and 8.20 inside DOIs in references/verified.csv and VERIFICATION.md, 4.13 inside arXiv:2304.13925, 5.48 inside [0.733, 5.481], 8.13 inside 18.132, 13.7 inside 13.711, 0.04 inside 0.047, 2.76 inside 292.76921, 3.23 inside 3.231.

NINE TOKENS DEMOTED TO CONDITIONAL by collision with certified_sentences_for_the_manuscript, each then read in context and cleared: 0.670966 (manuscript always M23's bridge lower bound 'under the registered dispersion and 0.670966 under the governing one'; the forbidden pair partner 5.985667 occurs nowhere); COLLAPSES (always the false-by-construction panel or the five-state list, never a verdict on the real MLAR panel, which is UNDERPOWERED); 'binding constraint' (C14 dispersion and C29b denominator only; MANUSCRIPT l.74 states the event-floor cell as structurally empty and reports no count, as required); H_screen (matched only lowercase, as the code symbol h_screen(); the statistic is named H_screen_at_phi_screen); 'Banks against Non-Banks' (lowercase descriptive, inside the certified C30-negative); 0.41044 (only inside the M25 mandatory statement, its registered exception); '15 of 21' and '16 of 21' absent from the manuscript; 'second application' and '246 series' as above.

TWO FALSE POSITIVES worth recording so they are not edited out: SPEC l.425 '2015Q4' is the publisher's own documentation date ('up to 2015Q4'), and l.491 is the certified C15 pre-segment window '2009Q1 to 2015Q4'. Neither is the withdrawn break. Only l.559, l.561 and l.587 are. Separately, 0.04 in MANUSCRIPT l.70 and sec2 l.37 is the square of the paper's 0.20 width threshold, not the withdrawn crosswalk cell (0.04, 20); two significant digits below one are now conditional by rule.

COVERAGE. 181 of 186 files read: md, py, json, csv, txt, log direct; docx via word/document.xml with paragraph units; xlsx via openpyxl with sheet-row units; 28 pdf via fitz. Three files have no extractable text layer: figures/visual_abstract.png, figures/visual_abstract_measurement.png, data/raw/cbi-docs/cbi_2026q1_release.pdf. The current visual abstract is covered two ways instead, through its generator code/9v_visual_abstract_measurement.py and its PDF twin from the same call; both carry only conditional tokens, so the figure is clean.

WHAT MAKES CLEAN FALSE. Five current surfaces. RESULTS.md is the whole withdrawn round-2 paper and is the serious one. SPEC-MEASUREMENT.md needs its section 7 drop register extended with round 4's additions. The manuscript, the docx and sec2_methods.md carry one phrase each, 'tiling identity', plus one stale '2015Q4' in the section source that the assembled manuscript already avoids. MEASUREMENT-LIT.md carries live drafting advice pointing at the withdrawn double-refusal frame. No git commands were run.

## Referee: official-statistics (major revision)

Strongest: The core diagnosis: dispersion of 280.05 against an allowance of 18.13, where the counts alone would give 0.0470, identifies the one quantity a levels-and-counts table never prints as the thing that decides readability. Genuinely useful to producers, not previously made this way in print, and paired with exemplary evidential discipline (weakened claims labelled everywhere, negative results in the body, S2.7's mandatory statement against the authors' own interest, clean withdrawal sweep, correct refusal of the interpretive claim).

Weakest: Section 4.2's generalisation from the screening panel. The panel is 87 per cent one publisher and 85 per cent court-grain, and the paper's own certified 146-of-246 figure implies 100 rows where thin counts bind as well, which is the opposite of the paper's headline diagnosis. The second-most-prominent claim in the paper is the one whose support is misdescribed.

### Major

- Panel over-generalises. S4.2 'the condition is not peculiar to one table' rests on a panel that is 213/245 Ministry of Justice and 209/245 court-grain (only 13 national-grain). Worse, the certified '146 of the 246 rows' implies 100 rows where the width floor is NOT the sole failure; those 100 are event-floor failures, i.e. thin counts DO bind in 41 per cent of the panel, contradicting the paper's thesis when carried to the panel. Fix: disclose composition in 2.8, state the complement in 3.7, re-scope 4.2.

- The 222/23 split is on a third statistic. S2.8 declares 'the screening counts reported below are on H_screen_at_phi_min_grid' and that the two H statistics 'are never interchangeable', but 222 is headroom at Poisson dispersion, not at the grid minimum (I reproduced it). Fix: name the third quantity in 2.8; write 'unable to pass even at Poisson dispersion'.

- Unfair to the publisher, and self-contradictory. 'A published FCA and Bank of England table ... asserts a ... contrast of 5.6965' (title/abstract/3.1). It asserts no such thing; it publishes items 5 and 29. S3.1 itself says four lines later 'the quantity a reader of the table would form'. Certification certifies the figure, not the verb. Also: the Code of Practice is invoked twice without establishing that it binds this output (MLAR is a SUP 16 regulatory return; accreditation status never stated).

- The definitional change is never named. Zero mentions of what moved in 2016; ref [1] cited once with no paragraph number and its content never used. No NSO can recognise its own practice. It also leaves excision-over-level-shift unjustified, when the publisher's own notes document a phase-in, which is the free argument that pre-empts the obvious 'just fit a level-shift regressor' objection.

- Comparability-over-time literature cited once (line 30) and never engaged again. Paper never says why state-space intervention analysis [11,12], a level-shift regressor [26], or a comparability ratio from a bridge study [8] fails here, and never cites the established NSO rule that a comparability ratio whose CI includes 1 shows no significant difference, which is exactly S3.3's bridge situation. Fix: ~400-word Discussion subsection.

- Producer recommendations not actionable. 'publish a dispersion statistic for each series' when the paper's own estimates for the same series are 280.05, 292.77 and 152.79 across an eighteen-cell grid, with sensitivity reported as weakened. Also omits the standard remedy the whole literature prescribes: dual-classify / parallel run at the change so a comparability ratio can be estimated while the information still exists.

- The screen is recommended to producers without its known error direction. The object records two control disagreements (0.435209, 0.550265), both predicting failure against a realised pass. Conservative direction is good news for the tool and must be stated.

### Minor

- S2.2 defines C_b as 'the factor by which its possessions per arrears case has fallen'; false for the non-regulated book, where C_N = 0.818995 and the ratio rose. Headline is a ratio of a fall to a rise.

- S3.3 gives two 'governing' bridge lower bounds in consecutive paragraphs, 0.6891 (line 131) and 0.670966 (line 133); Conclusion repeats both in one paragraph. Must be reconciled on the page.

- 'both series of the demonstration set' (3.7) reads against 'one real series' (Intro, S5). They are the two books of one panel; say so at first use.

- The 6.49 per cent comparability gap is on a constructed pair differing only in aggregation grain, identical across real run and both controls, but is printed straight after two real-data values. Describe the pair.

- Tukey fence [-0.499184, 0.943765] is vacuous below zero for a non-negative headroom statistic; 'not an outlier' informs only on the upper side.

- rho_stable never reported although its SE and four bound ratios are. Either give it once flagged unreadable, or say in 2.2 it is deliberately withheld and why.

- UNDER-REPORTING: the certification licenses the near-threshold detection rate on the true panel as a power statement; S3.6 reports only 21 of 21. Adding it strengthens 3.6 with no new claim.

- S2.8 states two unreconciled criteria: 'at least twelve positive quarters' vs excluded for 'fewer than two complete calendar years'.

- No figure anywhere. One plot of the governing interval against the 1.50 and 2.20 thresholds under the four dispersion choices would carry S3.4 better than prose; 30-page cap leaves room.

- Reference hygiene: [17] is '(n.d.)' with no date/URL/access date; [18],[20],[30],[31] lack locators; [1] should be cited by paragraph; [3],[6],[10],[22],[25],[27] lack DOIs.

- S2.4's algebra is correct (verified) and transportable; consider stating it as a general property of any width-plus-event-floor procedure while keeping the 'structural not empirical' disclaimer.

## Referee: statistical-method (major revision)

Strongest: The verdict is more robust than the paper claims: UNDERPOWERED holds at 0.786018 (registered phi), 0.339679 (best-fitting mean model) and 0.28332 (block bootstrap, which abandons the count variance function entirely), all against a 0.20 floor. Also Section 2.4 on floor non-independence and Section 3.8's two self-defeating registered checks.

Weakest: Section 4.2, which offers a panel with median phi_min_grid 1.59591 and median endpoint-year total 30 as evidence that severe dispersion on fat cells is common. The panel's mechanism is thin counts, which is the thing the title says the paper is not about.

### Major

- Section 4.2 generalises a dispersion finding on a panel that fails on counts. M34 records median phi_min_grid 1.59591 and median minimum endpoint-year total 30 across the 245 series; the 222 'cannot pass at any dispersion' rows have median 27 events and median phi_min_grid 1.549845, and 100 of 245 fail the procedure's own event floor of 25. Panel is 209 court-level, 13 national. 'no series in the panel is rescued by the counts it carries' is backwards. Retitle and restate.

- The dispersion estimate is mean-model misfit and the robustness claim is far narrower than the paper's own grid. 280.05281 and 292.76921 are both log-linear trends differing by one dummy. M14's 18 cells run 52.30107 to 1262.22175; year effects at the same grain divide phi by 5.36. Grid never printed. Lead the robustness claim on the minimum: phi 52.30107, SE 0.339679, floor still fails. Certified (M14 SURVIVES, H 0.346685).

- The paper owns a moving-block bootstrap and never says so. M22's four figures are registered 0.786018, phi_annual 1.594056, block_bootstrap 0.28332, phi_min_grid 0.339678; 3.03622 is the bootstrap, not a 'dispersion choice'. It is the only variance estimate not assuming independent quasi-Poisson cells, it clears the floor, and M12 registered an overturn at se_bs <= 0.20 that did not fire. Report it, with the 15-annual-point and bridge-straddling caveats.

- The registered factor-of-two requirement is undischarged and the substitute is circular. 'the bound ratio exceeds 2.20 under every dispersion choice enumerated' re-applies the floor being relaxed, since ratio = exp(3.92 SE) and exp(3.92 x 0.20) = 2.1902. SPEC risk 3 requires reporting the factor-of-two result: floor ln(2)/1.96 = 0.35365, failed at 0.786018, passed at 0.339679 and 0.28332. Also disambiguate the two 2.20s (width_ratio vs survives_lb).

- The screening primitive is not series-neutral, so 245 of 245 is near-tautological. h_screen hard-codes K_SCREEN = 1.230769, MLAR's own 16/13 carrying factor, and sum_inv = 4.0*(1/P_first + 1/P_last), the MLAR eight-cell inflation. No count admissibility beyond 12 quarters, and unlike phi_primary it applies no phi floor at 1 (panel phi_screen down to 0.46929). The 690-line token scan is 7 lower-case strings and cannot see a numeric constant.

- The variance model's three assumptions are unstated: independence of the eight annual counts, transfer of a quarterly-grain phi to annual totals, and arrears denominators as known constants (As computed in variant() and never used). Independence is the one that decides it: phi comes from serially correlated trend misfit but is applied as idiosyncratic cell noise, which a double difference would cancel. Hence 0.786018 against the bootstrap's 0.28332.

- No superpopulation is stated. MLAR is a regulatory census, so design variance is zero and every SE here is model-based. The keyword 'design-based power' and Section 1's 'design-based statement' are misnomers. Add a paragraph fixing the model and replace 'design-based' with 'model-based'.

### Minor

- Section 3.5 reports one number three times: SE_realised/SE_Poisson = sqrt(phi) = 16.735 and H = (0.20/SE)^2 = 0.06474 are identities, not corroboration. Same in the abstract.

- Section 2.5's allowance is described as a property of the counts; phi_max = (0.20/k)^2/sum_inv also depends on k. At k = 1 the same counts allow 27.47, not 18.13.

- The 0.20 floor is never derived. Give ln(2.20/1.50)/1.96 = 0.19540, and say the bound-ratio limb is the same constraint re-expressed, binding separately only on the Monte Carlo branch.

- '21 of 21 seeds' carries no uncertainty. Exact one-sided 95 per cent lower bound is 0.867, or describe the sweep as reachability rather than power.

- Controls run near Poisson: M19's positive control has phi 1.09191 to 2.53951 and SE 0.065838 to 0.099571. Say the reachability claim is about the code, not about this dispersion. The certified near-threshold rate at 2.775 is the more informative number.

- Add required-cell-size arithmetic to Section 2.4 in the same labelled register: at phi 280.05281 the floor needs sum 1/P <= 9.429e-5, roughly 84,800 events per cell; at phi 52.30107 roughly 15,800.

- The carrying factor k extrapolates across the excised bridge with no variance added, while the bridge is undecided over [0.6891, 5.8286]. Conservative, but state it.

- Two dispersions for one series both called dispersion: phi_screen 580.40188 over 77 quarters against 280.05281 over the retained segments.

- Section 3.7's '6.49 per cent across the registered comparability pair' is unexplained and unevaluable.

- Section 2.2's 'claims no value for rho' sits oddly beside reporting an SE and interval width; say once that the interval is reported as a width and not a location.

- Reference [17] has no date or URL; reference [20] cites the ECB manual with no locator despite carrying the headline recommendation.

- Abstract is 199 words against a 200 limit, so any addition must trade something out.

- Data availability gives the workbook sha256 but no MLAR release date or version label.

## Referee: applied-housing (major revision)

Strongest: The refusal discipline. Reporting two negative results in the main text (3.8), printing the mandatory statement that the break scan's detection floor lies above the break it selected and then not using that break, stating three limits in the introduction rather than the end, and declining both the headline and the withdrawal. Substantively, the counts-versus-dispersion decomposition on MLAR is clean and reproduces: SE 0.786018 against 0.0470 from counts alone, phi 280.05 against an allowance of 18.13. The screening primitive is the transportable deliverable and the one thing here that would change my practice.

Weakest: Section 4.2 and the closing paragraph of section 6. The 245 of 245 count is certified, but the inference built on it is not: the panel is a topic-specific possession and foreclosure assembly, 210 of 246 rows at individual court grain, and 222 of the 245 fail at Poisson dispersion, meaning their counts alone are the constraint. That is the opposite of the paper's own MLAR finding, and it is presented as the same condition. 'The condition is common rather than exceptional' is the sentence a policy reader will quote and the panel does not support it.

### Major

- Panel overreach. 4.2's heading and 6's 'the condition is common rather than exceptional' generalise from a possession/foreclosure panel that is 214 of 246 MoJ rows and 210 of 246 at individual court grain. Worse, 'unable to pass at any dispersion' means failure at Poisson dispersion, so 222 of 245 fail for THIN COUNTS, the opposite of the paper's own MLAR finding. Fix: retitle 4.2 to 'not confined to this table's two books', state panel composition in 2.8, separate the two conditions, delete 'common rather than exceptional'. Certified count survives verbatim.

- No scope-of-verdict statement. Title says 'in an Official Arrears and Possessions Table'; abstract disclaims only the conduct-regulation reading. A housing reader will take 'MLAR cannot be read'. Fix: a subsection of the same declared character as 2.4 stating the verdict binds on one estimand (long-span log ratio of two book compressions, 8 cells, width floor 0.20 set to separate 1.50 from 2.20) and that no verdict is returned on any other quantity. Do not convert into a clean bill of health.

- 'MLAR sheet 1.7 asserts a ... contrast of 5.6965' (abstract, 3.1) attributes to FCA and BoE an assertion neither made. The manuscript already has the honest form twice ('a reader ... obtains', 1; 'the quantity a reader of the table would form', 3.1). Value 5.6965 is certified; the verb is not. Fix: replace 'asserts'. Also say whether anyone has made this comparison in print or whether the table merely makes it available.

- Documentation-first rule has a visible gap at 2025. 3.3 says a documented change sits at 2025Q2 inside the terminal endpoint year, yet 2.3 excludes 2016, 2017, 2020, 2021 and retains 2025, whose two cells adjudicate. Fix: state the register's rule distinguishing window-moving changes from other dated changes, and that it was fixed in advance. Not asking for a rerun.

- The paper never says what the 2016 change was. Only 'the documented change', 'a definitional move'. It is in reference [1], the paper's own primary source, including that the phase-in is producer-documented as gradual, which is exactly why a bridge is excised rather than a level shift fitted. Without it the obvious 'why not a dummy at 2016Q1' objection is unanswered on the producer's own account. Fix: one paragraph in 2.1 cited by Technical Notes paragraph number, one sentence in 2.3. Keep strictly to FCA's own notes.

- The possession moratorium is never named, though it is the first mechanism any arrears reader reaches for on phi=280 over 2018 to 2025. The defence exists and is correctly weakened (152.79, sensitive to trend specification); it is just not connected to the mechanism it answers. Fix: name it in 3.5. No new number, no strengthening.

- Internal contradiction: 3.7 'both series of the demonstration set' against 1 and 5 'the demonstration set is one real series'. Fix: 3.7 should read 'both books of the demonstration panel'; keep the limitation sentence unchanged.

### Minor

- 4.3 recommendation four asks the producer to publish an interval beside a headline contrast the producer does not publish; restate or drop.

- 4.3 'each cheap relative to the collection already done' is asserted; 'none requires new collection' is true and defensible.

- 3.7 'ranking 6 of 13' does not state direction; it is sixth from the bottom on headroom.

- 3.7 Tukey fence [-0.499184, 0.943765] has a negative lower limb on a non-negative quantity, so 'not an outlier' has content only above.

- 3.7 mandatory companion sentence (denominator floor evaluable on 3 rows) should sit in the same sentence as the binding-constraint claim, not the next one.

- 'zero matches across 690 executable lines' never says what was searched; name the token classes in 2.9.

- 3.6 'a measured crossing of 1.000000' is unexplained; add a clause or move it.

- 2.8 inclusion criterion 'twelve positive quarters' differs from 3.7's exclusion reason 'fewer than two complete calendar years'; state both.

- Table 1 needs a note that the arrears column is a mean of four quarter-end values.

- 1 and 3.3: 'two of which land ...' followed by 'a second documented change' reads as a third item.

- Reference [17] OSR is '(n.d.)' with no locator; supply or drop.

- Reference [20] ECB manual is the one concrete precedent for the fix and carries no chapter locator.

- Reference [1] should be cited by paragraph number.

- Consider the claimant count and Universal Credit case in 4.3 as the closest UK precedent of a producer acting.

- Abstract is at 199 of 200 words, so the six-word panel-scope fix requires cutting something else.

