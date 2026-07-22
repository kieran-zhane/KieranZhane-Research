# UK30 (SUS-5) — Stage-0 identification gate

Run 2026-07-21 · code/00_stage0.py · results/stage0.json · shared venv · deterministic.

## Verdict: MARGINAL

The named-expenditure panel the design needs exists and is clean, so the measurement core of the paper (RQ2 additionality taxonomy and RQ3 reporting-quality audit) is fully feasible today. The most ambitious arm (RQ1, an external programme-level difference-in-differences against departmental spending) does NOT cleanly exist in the public data at the granularity the design specifies, and must be rescoped. This is a genuine, honest gate outcome, not a pass forced through.

## What was tested, against what data

Real open files downloaded to data/raw/ (see MANIFEST.md):

- Three annual Green Financing Allocation Report data workbooks (2022, 2023, 2024), HMT and DMO.
- The consolidated 2024 master table, which carries every named expenditure with a Department tag and spend by financial year across all three allocation vintages.
- The HMT Country and Regional Analysis (CRA) 2024 database (outturn 2019-20 to 2023-24) and CRA 2023 (2018-19 to 2022-23), the candidate public departmental-spending join targets for RQ1.

## Results of the named checks

C1 EXISTENCE and COUNT. 52 named expenditures; 6 departments (DfT, DESNZ, DEFRA, DBT, DSIT, plus one multi-department line); 7 green categories; financial years 2020-21 to 2023-24; 36,840 million pounds allocated to date. The unit the design needs is directly observable.

C2 PANEL CONTINUITY. 27 named lines in the 2022 report and the 2023 reported-metrics table; 52 in the 2024 master. The 2024 file consolidates all three vintages into one table; core lines recur while later vintages add new lines, giving a repeated but growing panel.

C3 PRE-PERIOD (internal). The reports expose only ONE pre-launch financial year, 2020-21 (green gilts launched September 2021, FY2021-22). 22 of 52 lines carry non-zero 2020-21 spend. A DiD pre-trend needs several pre-2021 years, which the reports do not contain, so they must come from an external public series. This is what C4 tests.

C4 THE JOIN (decisive). CRA and PESA are the only machine-readable public spending series at scale, and they resolve to department by organisation by accounting SEGMENT by COFOG function by region by year. Segments are accounting labels, not named programmes.
- Department-level match: 100 percent (trivial, and useless for the DiD because a department total mixes green and non-green spend).
- Named-programme strong match (token Jaccard at least 0.5 to a same-department segment): 4 of 52, 8 percent. The four are Renewable Heat Incentive (a dedicated segment S066A022), Flood and Coastal Erosion Risk Management, DEFRA green finance, and International Climate Finance. Only these few large legacy lines have their own separable segment with a pre-2021 history.
- The rest are sub-components of broad segments and cannot be isolated. The rail lines (Track renewal, Track maintenance, Rail enhancement schemes) sit inside S004DD09-NETWORK RAIL and related rail segments with no green split; the EV grants (Plug in Car Grant, ORCS, EVHS, Workplace Chargepoint) have no dedicated segment at all.

Conclusion: the RQ1 external DiD, as specified (match each named line to its line in departmental spending data and run a DiD against matched non-green lines), is not observable for the panel. It is feasible only for a hand-curated subset of roughly 4 to 8 lines, or it must be reframed as the reports' own internal pre-versus-post around 2020-21.

C5 ADDITIONALITY SIGNAL (RQ2, computable now). This is the paper's real headline and it is already strong.
- 22 of 52 expenditures (42 percent) already existed before the programme (non-zero 2020-21 spend).
- 7,994 million pounds of proceeds, 21.7 percent of all allocations, were tagged to spending in 2020-21, a year BEFORE the programme launched.
- 34,882 million pounds, 94.7 percent of cumulative allocation, sits on programmes that pre-date the scheme. The largest are legacy spend: rail track renewal, International Climate Finance, flood and coastal defence, the Renewable Heat Incentive, rail enhancements and maintenance, and agri-environment schemes.
This is a direct "new label, same project" reading at the sovereign level and it can be computed from the reports alone.

C6 IMPACT METRICS (RQ3). The 2023 data file carries a reported-metrics matrix: 47 distinct impact metrics across 27 expenditures (greenhouse-gas reductions, air-pollutant reductions, project-lifetime impacts and more). A reproducibility audit of the reporting is feasible.

## Headline numbers carrying the verdict

- 52 named expenditures, 36.8 billion pounds allocated to date, department- and category-tagged (panel exists).
- 8 percent named-programme join match to public spending data (4 of 52); RQ1 external DiD does not exist at panel scale.
- 94.7 percent of cumulative allocation on programmes that pre-date the scheme; 21.7 percent of proceeds allocated to a pre-launch year (RQ2 signal, strong).
- 47 impact metrics across 27 expenditures (RQ3 feasible).

## What MARGINAL means here and the recommended path

The paper is buildable, but not as a clean causal additionality estimate. The measurement-first version the candidate section already designates as the real contribution (bounded additionality taxonomy plus reporting-quality audit) passes and can proceed to G2 now. RQ1 should be either rescoped to the small subset of lines with dedicated public segments, or reframed as the internal pre-versus-post using the reports' own 2020-21 pre-launch column, with the fungibility confound (green lines were already growing) stated as the central caveat and stress-tested before any construction defence. No user-side unblock is required; nothing here is registration-walled. The constraint is granularity of public spending disclosure, not access.
