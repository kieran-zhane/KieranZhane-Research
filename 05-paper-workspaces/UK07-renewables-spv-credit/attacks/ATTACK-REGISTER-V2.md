# UK-7 attack register, adversarial protocol v2

Paper: "When the Wind Pays Back: Revenue Risk, Negative-Price Carve-Outs, and the Activation Option in Great Britain's CfD Portfolio, 2016-2026". Target: Energy Economics.

Registered 2026-08-06 by the ADVERSARY. **Append-only from this point.** Amendments go at the bottom with a reason and a date; nothing above is edited.

Role separation: the ADVERSARY who wrote this file has read `MANUSCRIPT.md`, `RESULTS.md`, `README.md`, `BLOCKERS.md`, `audit/AUDIT.md`, `data/raw/MANIFEST.md`, the three `manuscript/red-team/` referee files, and the raw inputs in `data/raw/`. The ADVERSARY has **not** opened `code/01_download.py` to `code/04_figures.py` or any file in `data/processed/analysis/`. Candidate spaces below are derived programmatically by `attacks/derive_candidate_spaces.py` from the dimensions the raw inputs carry (date fields, capacity fields, price series, register vocabularies); its output is `attacks/candidate_spaces.txt`. Hand-written candidate lists are inadmissible.

House rules for the ANALYST: shared venv `_shared-credit-data/.venv/bin/python`, `SEED=0`, Python only, public data only, real computed numbers only, no intermediate over 50 MB inside `results/`.

---

## Part 1. Audit of the attacks this paper already passed

This workspace carries no prior `attacks/` folder. The gates it passed were: an independent QA audit (`audit/AUDIT.md`), three referee reports (`manuscript/red-team/`), and the Rev 3 recomputation block (`RESULTS.md` section 9, including the section 9.8 expected-versus-computed table). Each is judged below on one question only: **could it have returned a result contradicting the claim it was said to test?**

| # | Prior gate | Claim it stood behind | Capable of contradicting? | Signature |
|---|---|---|---|---|
| P1 | AUDIT section 1, byte-identical re-run of `02` to `04` on committed raw data | every computed number | **No, for any substantive claim.** Re-running the same code on the same bytes is an identity; it returns PASS whether or not the code is right. It has real power over one thing: prose-versus-CSV transcription, where it fired (D1 to D5). | algebraic identity |
| P2 | AUDIT section 3, code review for silent errors | units, weighting, DST, double counting | **No.** A reading with no statistic and no falsification condition. Valuable, not an attack. | no threshold |
| P3 | AUDIT section 4.1, AR6 strikes against the DESNZ results PDF | awarded-strike construction | **Yes.** External quantity, exact target, could have missed. Fired exact. | genuine |
| P4 | AUDIT section 4.2, annual top-up totals against an independent analyst computation | payment decomposition | **Partly.** The comparator is computed from the *same* LCCC file, so it tests the pipeline's aggregation and nothing about the dataset. | shared-input control |
| P5 | AUDIT section 4.3, negative hours against published N2EX counts | negative-hour counts | **No.** Declared in advance that "exact equality is not expected" with no numeric tolerance; 155 against 149, 98 against 107 and 22 against 29 all pass, and so would most other values. | threshold chosen, not derived from its own null |
| P6 | Referee 1 and Referee 2 major points | price base, small-n intensity ratio, intraday ratio range, AR4 composition, mechanical channel | **Yes, and they fired.** R2's M1 changed the sign of the solar result; M2 cut 1.6-2.2 to 1.6-2.0; M3 was a straight text-versus-data contradiction; R1's M4 to M6 all landed. This is real red-team work on the capture-ratio, negative-price and awarded-strike families. | genuine |
| P7 | `RESULTS.md` section 9.8, rows 1 to 5, 7 (deflator, AR7 strikes on a common base, AR1/AR2 gaps, negative-day counts, MID/IMRP ratios) | the corrections | **No, 9 of 14 rows.** The referee's "expected" value is the paper's own published number multiplied by the paper's own deflator, or read directly off the paper's own table. Both sides evaluate the same expression. `72.24 x 0.717694 = 51.85` cannot disagree with `72.24 x 0.717694`. | algebraic identity |
| P8 | `RESULTS.md` section 9.8, row 3: R3 expected the AR3 premium at approximately £X bn, the pipeline returned £40.5 m | **the abstract's headline** | **Yes in form, and it fired at 24 to 1 against the paper, and the disagreement was then closed by assertion.** R3's order of magnitude is what 5,454 MW at a normal offshore load factor over roughly two and a half years at a £18 to £30/MWh premium gives. The gap was explained by "most of the 5,454 MW has barely generated" and no control was ever run in which the metered-output basis is known to be complete. | control world does not embody the truth it is meant to confirm |
| P9 | The AR3 premium sensitivity set: carve-out adjusted £41.1 m, full observed window £62.4 m, full-Seagreen attribution £66.4 m | "bounded £40.5-66.4 m" | **No.** All three arms raise the total. The reported lower bound is the base case itself, so the design cannot produce a number below £40.5 m. The dimensions that could lower it (price series, indexation estimator, quantity convention, later window starts, a smaller attribution denominator) are absent. | factorial truncating the dimension that would lower the number |
| P10 | "No AR3 generation appears anywhere in the settlement record", verified as the absence of the string `Allocation Round 3` in 110,639 rows | "none of the 22 AR3 contracts has activated" | **No.** A vocabulary test on one label column, with no positive control: no vintage known to be present was passed through the same test, and no identity join on `CFD_ID` was run. It also returns the same answer for a vintage that settled under a different label. | hand-written vocabulary, no positive control |

**Plain verdict.** The red team on this paper was genuine, but not where it now matters. Referees 1 and 2 did real, falsifying work on the capture ratios, the negative-price series and the awarded strikes, and the paper is better for it. The number that became the abstract's headline, the £40.5 m AR3 deferral premium, is the *least* attacked quantity in the paper: it was computed once at a referee's request, sensitivity-tested only in directions that raise it, never compared with any quantity outside the pipeline, and the single external expectation that disagreed with it by a factor of about twenty-four was recorded as the referee being wrong. Batch A's finding applies exactly: a red-team folder is not evidence of verification, and here the folder is thickest around the results that were already safe.

---

## Part 2. What this paper inherits

**Shared code: none.** `code/01` to `code/04` import only `pathlib`, `pandas`, `numpy`, `requests` and `matplotlib` (checked by grepping import and `sys.path` lines only, no logic read). There is no reference to `_shared-credit-data/` or `_shared-infrastructure/` anywhere in the workspace, and the workspace carries its own pinned `.venv` and `requirements.txt`. The UK-M1 to UK-M4 failure mode, one shared `assign_regime` function making every regime boundary a vintage displacement, has no analogue here.

**Shared panels: none.** All ten inputs are downloaded by this paper's own `01_download.py` with SHA-256 pins in `data/raw/MANIFEST.md`.

**What it inherits instead is a single-vendor data dependency, and that is the real exposure.** Three of the four result families rest on one LCCC file (`lccc_actual_cfd_generation.csv`) and one LCCC price series (`lccc_imrp_actuals.csv`), and the headline rests on one Elexon endpoint (`B1610`) reached through a **name-based** BM-Unit identification that `BLOCKERS.md` item 1 already flags as "a public, verifiable source, but a name-based identification, not an LCCC-certified mapping". A defect in the B1610 pull propagates to the abstract, the highlights, Table 2, Table A3, Figure 6, section 6.1, section 7.3 and the conclusion, and to nothing else. A defect in the IMRP series propagates to the capture ratios, the negative-hour counts, the six-hour episodes, the payment decomposition and the premium, that is, to everything. The concentration is total and undiversified: there is no second measurement of any headline quantity anywhere in the paper. Attack A1 is aimed squarely at this.

**Batch A finding 3 check, manuscript against the results object, done before attacking anything.** Three discrepancies were found by reading alone and are folded into A4 rather than asserted here: (a) section 6.2 states the AR2 first-half-2026 gap as **+£4.73/MWh** while Referee 2's verification record of the same CSV reports **+4.78**; (b) the abstract quotes the vintage total as **£40.5 m** where Table A3's own column sums to 40.5 only after per-cell rounding (0.0 + 4.7 + 17.1 + 18.7) and Table 2's per-plant figures sum to 40.5 by a second rounding route (18.9 + 18.6 + 3.0), so the headline is a rounded sum of rounded parts; (c) the abstract states the 2025 moneyness range as +£130.55 to -£2.95/MWh with no volume qualifier, while the manuscript's own section 6.2 says the -£2.95 endpoint is 257.9 GWh, 0.95 per cent of the intermittent fleet and 100 per cent solar. Unlike UK-16 the recorded headline is not wrong on its face; (c) is an omission of the caveat the body insists on.

---

## Part 3. Registered attacks

Claims are quoted from the manuscript. The abstract is in scope; so is the discussion.

### A1. The metered basis of the headline premium

**Claim attacked.** Abstract: "the plants behind them earned a **measured** merchant premium of £40.5 m (bounded £40.5-66.4 m)". Section 6.1: the total "is modest in absolute terms **precisely because most of the contracted capacity has barely generated**". Section 9.3 of `RESULTS.md`: "Computed from **real metered output**, not estimated".

**Confound.** The premium is linear in metered output. The 20 BM Units feeding it were identified by name from the Elexon registry, not by a certified mapping, and the B1610 stream may not carry these plants' full output. If output is short by a factor k, the premium is short by k, and the paper's explanation of its own smallness (physical non-generation) becomes an artefact of the pull rather than a fact about the fleet. This is the confound that would reconcile Referee 3's order of magnitude with the pipeline's, and it was never tested.

**Exact computation.**
1. For every AR3 plant-year with a full calendar year and a REPD status of Operational, compute the implied load factor `LF = attributed_MWh / (plant_nameplate_MW x hours_in_year)`, with nameplate from REPD and attribution as the paper applies it.
2. Build the null from the settled panel: for every offshore-wind CfD unit in `lccc_actual_cfd_generation.csv` with `Maximum_Contract_Capacity_MW > 50` in the same calendar year, compute the same load factor against contracted capacity. `derive_candidate_spaces.py` reports this null as n = 23 units in 2024 (min 0.170, p10 0.203, median 0.412, max 0.488) and n = 24 in 2025 (min 0.195, p10 0.231, median 0.429, max 0.489).
3. Second, independent statistic: for each of the 20 AR3 BM Units compute `max(quantity) / generationCapacity` over the whole B1610 file, using the registry's own capacity field. Report the median.
4. Report both under both quantity conventions (`quantity/2` treating the field as MW, and `quantity` treating it as MWh per settlement period).

**Falsification condition, as numbers.** The claim that £40.5 m is a *measurement* of the vintage's premium is **OVERTURNED** if either (i) the implied load factor of any REPD-Operational AR3 plant in a full year falls below **0.195**, the minimum of the 2025 settled offshore null, under the convention the pipeline uses; or (ii) the median of `max(quantity)/generationCapacity` across the 20 AR3 BM Units is below **0.60**. It is **WEAKENED** if the implied load factor falls between 0.195 and **0.231** (the 2025 tenth percentile of the null). It **SURVIVES** only if the implied load factor is at or above 0.231 and the capacity-ratio median is at or above 0.60.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Take a settled offshore CfD unit with contracted capacity above 300 MW and a full year of settlement, and thin its daily generation to a deterministic one-in-six subsample (`SEED=0`). Complete measurement is false by construction. Run steps 1 and 2 unchanged. The attack must return a load factor below 0.195 and hence OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Run steps 1 and 2 unchanged on the same unit's full, unthinned output. The attack must return a load factor at or above 0.231 and hence SURVIVES.

*Adversary disclosure: the thresholds above were derived from the settled-panel null before any AR3 load factor was quoted in this register, and no AR3 load factor is stated here, so the ANALYST is not anchored.*

### A2. The premium bound, on a derived factorial

**Claim attacked.** Abstract and section 6.1: "bounded £40.5-66.4 m". Section 8, limitation 4: "which we bound at £40.5-66.4 m".

**Confound.** Every reported variant moves the number up, so the stated floor is the base case and the design cannot fail from below. Six pipeline choices are free and five of them can move the total downward.

**Exact computation.** Enumerate the factorial printed by `derive_candidate_spaces.py` (**2,160 cells**), recompute the vintage total in every cell, and print the winning (minimum) cell and the maximum cell beside the reported number:
- `window_start`, 6 conventions derived from the raw date fields: 1 April of `Delivery_Year`; 1 April of `Delivery_Year + 1`; `Delivery_Year` end (31 March); the register's `Expected_Start_Date`; first day with plant output at or above 1 per cent of a nameplate-day; earliest metered date (2022-07-13).
- `attribution` for Seagreen, 4 ratios derived from capacity fields: 454/1075 = 0.422 (REPD nameplate), 1.000, 454/1991.1 = 0.228 (sum of the six BM Units' registry `generationCapacity`), 454/536.3 = 0.847 (observed plant peak MW).
- `carve_out`, 3: none; zero hours inside qualifying six-hour episodes; zero all negative hours.
- `indexation estimator`, 5, over the per-unit implied CPI factor distribution: median, mean, q25, q75, the DESNZ dual-basis factor 1/0.717694.
- `price_series`, 3: hourly IMRP; half-hourly volume-weighted MID; daily simple-mean IMRP.
- `quantity_convention`, 2: divide by 2, do not divide.

**Falsification condition, as numbers.** "Bounded £40.5-66.4 m" is **OVERTURNED** if the grid minimum is below **£38.5 m** (5 per cent under the stated floor), and separately **OVERTURNED above** if the grid maximum exceeds **£69.7 m** (5 per cent over the stated ceiling). **WEAKENED** if the grid's interquartile range does not contain £40.5 m. **SURVIVES** if the whole grid lies inside £38.5 m to £69.7 m.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Replace the price series with the plant's own indexed strike in every half hour, so the true premium is exactly £0 in every cell. The grid must return minimum = maximum = £0, which is below £38.5 m, hence OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Feed a synthetic plant of constant 100 MW output over exactly 1,000 hours at a constant price of £100/MWh against a constant indexed strike of £60/MWh, with no negative hours and contracted capacity equal to nameplate. The true premium is exactly £4.000 m and is invariant to window, attribution and carve-out. Registering the bound as £3.80 m to £4.20 m, the grid must return SURVIVES; if the grid manufactures spread on a case with none, it is measuring its own conventions and is inadmissible.

### A3. "Never activated", as a contract fact rather than a snapshot fact

**Claim attacked.** Abstract: "An entire auction vintage has declined its contract: **none of the 22 Allocation Round 3 contracts awarded in 2019 has activated**". Section 6.1: "No AR3 contract has activated." Conclusion: "an entire 2019 vintage, 5,454 MW of contracted capacity, has declined to start".

**Confound.** Three, and they are different. (i) The verification was the absence of a label string in one column, not an identity join, and the settlement vocabulary is known to omit AR3, AR7 and Bespoke alike. (ii) The claim is indexed to a 16 July 2026 snapshot in which the earliest Pre-Start-Date expected start is **31 July 2026**, fifteen days later; an unqualified "has never activated" is then a statement about the download date. (iii) Seven of the 22 cannot have declined anything: four are Terminated and three are Pre-MDD Remote Island Wind with expected starts in 2028 to 2030, so "an entire auction vintage has declined its contract" attributes a choice to contracts that are dead or unbuilt.

**Exact computation.**
1. Identity join: inner-join the 22 AR3 `CFD_ID` values from the register onto the settlement panel's `CfD_ID`, both exact and on the `AR3-` prefix. Report matched rows and total matched generation.
2. Deferral feasibility: for each of the 22, flag `deferrable` = (a registered BM Unit exists) and (cumulative metered output is at or above 1 per cent of a nameplate-year). Report the share of the 22 contracts and of the 5,466 MW awarded for which `deferrable` is true.
3. Snapshot exposure: days between the download date and the earliest `Expected_Start_Date` among Pre-Start-Date AR3 contracts.

**Falsification condition, as numbers.** "None has activated" is **OVERTURNED** if the identity join returns one or more AR3 rows with positive generation. "An entire auction vintage has **declined** its contract" is **OVERTURNED** if the deferrable share is below **0.75** of 22 contracts, and **WEAKENED** if below **0.90**. The unqualified tense of "has never activated" is **WEAKENED** and must be dated in the abstract if the snapshot-to-earliest-expected-start gap is under **90 days**.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Run steps 1 and 2 unchanged on **AR2**, 16 contracts, a vintage that demonstrably settles. The join must return a large positive match, so the test proves it can find activation when activation exists.

**Positive control, claim TRUE by construction (must return SURVIVES).** Run steps 1 and 2 unchanged on **AR7**, 211 contracts awarded in 2026, none of which can have settled. The join must return zero rows.

### A4. Manuscript against the results object

**Claim attacked.** Data and code availability: "every number in the text traces to a named CSV in the analysis folder." Plus the three specific reads in Part 2 above.

**Exact computation.** Regex every numeral out of the abstract, the highlights, section 6 and section 7; match each against every value in `data/processed/analysis/*.csv` to two decimal places, allowing the paper's stated rounding; print every unmatched numeral with its sentence. Separately resolve the AR2 first-half-2026 gap (+4.73 in the manuscript against +4.78 in the referee's verification record) and report whether the £40.5 m headline equals the unrounded sum of the unrounded per-plant premia to the nearest £0.1 m.

**Falsification condition, as numbers.** The traceability claim is **OVERTURNED** if **three or more** distinct numerals in the abstract, section 6 or section 7 fail to match any CSV value to 0.01; **WEAKENED** if one or two fail. Separately the £40.5 m headline is **WEAKENED** if the unrounded sum differs from 40.5 by more than **£0.05 m**.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Run the checker on a copy of the manuscript in which exactly three numerals have been shifted by 0.1. It must flag exactly those three and return OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Run the checker on a synthetic text built by printing values straight out of the CSVs at the paper's own rounding. It must flag zero and return SURVIVES.

### A5. "The six-hour rule never once triggered while those deals were financed"

**Claim attacked.** Abstract: "the six-hour rule governing the 2017-2019 vintages **never once triggered** while those deals were financed, and cost 111 h in 2025". Highlights bullet 3. Section 6.6.

**Confound.** Zero is a strong word and it is produced by one detector on one series. The half-hourly MID went negative in all three financing years (20.5, 5.5 and 29.5 hours), so a qualifying run may exist on the intraday index even though none exists on the day-ahead reference; and the run definition (spanning midnight or not) and the strict-versus-weak inequality both bear on a count of exactly zero.

**Exact computation.** Recompute qualifying episodes for 2017 to 2026 over the 12-cell grid printed by `derive_candidate_spaces.py`: series in {hourly IMRP, MID aggregated to hours by volume weight, MID at settlement-period resolution with runs of at least 12 periods}, runs in {may span midnight, within calendar day}, threshold in {p < 0, p <= 0}. Report episodes in 2017, 2018 and 2019 in every cell.

**Falsification condition, as numbers.** "Never once triggered in 2017-2019" is **OVERTURNED** if any cell using the **contractually specified series** (hourly IMRP) returns one or more qualifying episodes in those years. It is **WEAKENED**, and must be restated as series-specific in the abstract, if any MID cell returns one or more.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Run the detector unchanged on the 2023 IMRP series, where the paper reports seven episodes. It must return at least one, proving the detector fires.

**Positive control, claim TRUE by construction (must return SURVIVES).** Run the detector unchanged on the 2023 IMRP series with every price replaced by its absolute value, so no negative hour exists. It must return exactly zero.

### A6. "The decline runs through the covariance rather than the price level"

**Claim attacked.** Abstract: "a decline that runs through the measured output-price covariance rather than the price level". Section 6.5 and Table 7: the covariance term carries **98 per cent** (offshore) and **81 per cent** (onshore) of the 2019-2025 trend, the price term flat at about 0.985.

**Confound.** The shares are a ratio of two fitted trends over six usable annual points after 2022 is excluded by hand, and the price term is defined against one baseline (the simple time-average hourly IMRP). Both the window and the baseline are free choices, and a share close to 100 per cent is a ratio whose denominator is small.

**Exact computation.** Recompute the concentration share over the **513 admissible cells** printed by `derive_candidate_spaces.py`: start year in {2017, 2018, 2019, 2020}, end year in {2023, 2024, 2025, 2026}, exclusions in {none, 2022, 2020 and 2022, 2021 and 2022}, baseline in {simple time-average IMRP, volume-weighted MID, fleet-generation-weighted}, trend estimator in {OLS slope, endpoint difference, Theil-Sen}; keep cells with at least four usable years. Print the minimum share and its winning cell beside the reported value, per technology.

**Falsification condition, as numbers.** For a technology the claim is **OVERTURNED** if the minimum concentration share over the admissible grid falls **below 50 per cent**, the point at which the price term carries more of the trend than the covariance term. It is **WEAKENED** if the grid range for that technology spans more than **40 percentage points**. It **SURVIVES** for a technology only if every admissible cell is at or above 50 per cent.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Build a synthetic technology-year panel in which daily generation weights are exactly constant, so `cov(w, r)` is identically zero, while the daily relative price trends down by 0.01 a year. The computed share must be 0 per cent, hence OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Build a synthetic panel in which the daily relative price has exactly zero trend while the weights concentrate progressively on the lowest-priced days. The computed share must be at or above 95 per cent, hence SURVIVES.

### A7. The moneyness range and the weight behind its endpoints

**Claim attacked.** Abstract: "One legal template spans opposite instruments: realized strike-minus-capture gaps in 2025 run from **+£130.55/MWh to -£2.95/MWh**". Conclusion: "spanning +£130.55 to -£2.95/MWh of realized moneyness in a single year under one legal template".

**Confound.** The endpoints carry incomparable weight. The manuscript's own section 6.2 records the lower endpoint as 257.9 GWh, 0.95 per cent of the 2025 intermittent fleet and 100 per cent solar, against an upper endpoint of 11,816 GWh, and Table 3 also carries an AR5 2025 cell of 5 GWh. A range whose lower end rests on 1 per cent of volume is a statement about a thin cell, not about the template, and the abstract carries the number without the caveat the body insists on.

**Exact computation.** For minimum-volume thresholds v in {0, 1, 5, 10, 50, 100, 250, 500, 1000, 2500} GWh, recompute the 2025 maximum-minus-minimum gap over round-year cells with generation at or above v, printing the winning cells at each threshold; also report the generation-weighted standard deviation of the 2025 gap across cells.

**Falsification condition, as numbers.** The range as a statement about the template is **OVERTURNED** if it collapses by more than 25 per cent, that is falls below **£100.13/MWh**, at any threshold at or below **500 GWh** (under 2 per cent of the 2025 fleet). It is **WEAKENED** if it collapses by more than 10 per cent, below **£120.15/MWh**, at 250 GWh.

**Positive control, claim FALSE by construction (must return OVERTURNED).** Build a synthetic 2025 cross-section in which every round carries a +£10/MWh gap on 2,000 GWh except one cell of 1 GWh at -£100/MWh. The range must fall from £110 to £0 by the 5 GWh threshold, hence OVERTURNED.

**Positive control, claim TRUE by construction (must return SURVIVES).** Build a synthetic cross-section in which every round carries at least 1,000 GWh and the gaps span +£130 to -£3/MWh. The range must be invariant across every threshold at or below 1,000 GWh, hence SURVIVES.

---

## Part 4. Adjudication

The ADJUDICATOR reads the computed statistic against the numeric condition above and records SURVIVES, WEAKENED or OVERTURNED, per claim. No attack's result is admissible unless **both** of its positive controls returned as specified; an attack that fails either control is deleted and its claim is recorded **untested**, which is not the same as true. If a claim is withdrawn, the withdrawal is repository-wide: grep the whole workspace, including `RESULTS.md`, `MANUSCRIPT.md`, `manuscript/UK07.docx`, the figure captions, `manuscript/visual-abstract.py`, `manuscript/cover-letter.md` and `manuscript/response-to-reviewers.md`, for the withdrawn number and phrase, and report every surviving instance.

Order of work: **A1 first.** It is cheap, it is the only attack aimed at an input rather than a convention, and if it fires then A2 is a recomputation of a broken quantity and the abstract's headline needs rebuilding before anything else is worth running.
