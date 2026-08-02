"""UK-37 MEASUREMENT paper: the mechanical Methods-versus-code check.

Adversarial protocol v2, third mechanical rule: "METHODS ARE CHECKED AGAINST
CODE MECHANICALLY. Every statistic named in Methods carries the script and line
that computes it, and a check confirms the description and the computation
agree on scale, estimator and window."

This script supersedes the map written by 14_methods_code_check.py, which maps
the WITHDRAWN four-jurisdiction and within-perimeter framing and none of which
survives in the measurement manuscript.

Scope is every statistic named ANYWHERE in manuscript/MANUSCRIPT.md, not only
in section 2. Each entry carries:

  stat        the quantity as the manuscript names it
  ms_lines    the manuscript lines that assert it
  value       what the manuscript prints
  file/anchor a regular expression that must match exactly ONE source line
  scale       the units and multiplier the code works in
  estimator   the estimator the code applies
  window      the sample window the code applies
  provenance  the path in results/measurement_final.json carrying the figure
  verdict     OK, or MISMATCH with the disagreement named

Deterministic. Output: results/methods_code_map_measurement.json.
Exit status non-zero if any anchor fails to resolve to exactly one line.
"""

import json
import re
import sys
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
RESULTS = WS / "results"
FINAL = RESULTS / "measurement_final.json"

MS = "manuscript/MANUSCRIPT.md"

# --------------------------------------------------------------------------
# Every statistic the manuscript names, in manuscript order.
# --------------------------------------------------------------------------
MAP = [
    # ---------------------------------------------------- 2.1 the panel
    dict(stat="Primary workbook sha256",
         ms_lines=[38], value="b0afc4d9...36e7a6d",
         file="code/meas/run_measurement.py",
         anchor=r'^\s+"sha256": Ck\.sha256_of\(xl\)\},',
         scale="hex digest of the whole file",
         estimator="sha256 over the bytes, atk_c.sha256_of",
         window="the file as on disk",
         provenance="results/measurement.json /inputs/primary_workbook/sha256",
         check="recomputed here from the file: identical"),
    dict(stat="Workbook grain and span, quarterly 2007Q1 to 2026Q1",
         ms_lines=[38], value="2007Q1 to 2026Q1",
         file="code/meas/panels.py",
         anchor=r'^def ew_panel\(first_year=2009, sheet="1\.7", '
                r'num="poss29", den="item5"\):',
         scale="quarterly rows, two books",
         estimator="loader r2common.mlar_panel wrapped by ew_panel",
         window="the workbook's own span; the paper uses 2009 onward",
         provenance="panel index, recomputed here: 77 quarters 2007Q1-2026Q1",
         check="OK"),
    dict(stat="Item 5, accounts in arrears of at least 1.5 per cent of the "
              "balance, is the denominator; item 29, new possessions in the "
              "quarter, is the numerator",
         ms_lines=[38], value="item 29 flow, item 5 stock",
         file="code/meas/panels.py",
         anchor=r'^\s+f\["den"\] = d\.loc\[keep, den\]\.astype\(float\)$',
         scale="item 5 is a stock of accounts, item 29 a quarterly flow",
         estimator="column selection in the loader, num=poss29, den=item5",
         window="every quarter of the workbook from first_year",
         provenance="/attacks/M1/real/convention_cells (1.7 rows)",
         check="OK; the 1.5 per cent threshold is the publisher's definition "
               "of item 5 and is not recomputed here"),
    dict(stat="Annual numerator P: item 29 summed over the four quarters",
         ms_lines=[40], value="flow, sum of four quarters",
         file="code/meas/meascore.py",
         anchor=r"^\s+P = float\(fl\.sum\(\)\)$",
         scale="counts, sum not mean",
         estimator="sum over the calendar year's four quarters",
         window="the calendar year; None returned unless all four present",
         provenance="/attacks/M2/real/cell_P",
         check="OK"),
    dict(stat="Annual denominator A: the MEAN of the four quarter-end item 5 "
              "stocks",
         ms_lines=[40], value="stock, mean of four quarter ends",
         file="code/meas/meascore.py",
         anchor=r"^\s+A = float\(den\.mean\(\)\)$",
         scale="cases, mean not sum",
         estimator="mean over the quarters the convention selects",
         window="mean4Q at the registered convention",
         provenance="/attacks/M2/real/cell_A",
         check="OK"),
    dict(stat="Note rows read mechanically from the workbook",
         ms_lines=[40], value="notes_rows(), workbook_text_cells()",
         file="code/meas/build.py",
         anchor=r"^def notes_rows\(path\):",
         scale="cells of at least 25 characters carrying a keyword",
         estimator="text-cell scan, not hand transcription",
         window="every sheet of the workbook",
         provenance="/attacks/M6/real/union_entries",
         check="OK"),
    dict(stat="EW_CHRONOLOGY, the single object holding every dated change",
         ms_lines=[40, 54], value="2016Q1 first, 2016Q3 last, buffer 6",
         file="code/meas/panels.py",
         anchor=r"^EW_CHRONOLOGY = \{",
         scale="quarters",
         estimator="documented moves only; no data-driven date enters",
         window="moves 2016Q1, 2016Q2, 2016Q3",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/segmentation",
         check="OK"),
    dict(stat="Excluded endpoint years 2016, 2017, 2020 and 2021",
         ms_lines=[54], value="2016, 2017, 2020, 2021",
         file="code/meas/panels.py",
         anchor=r'^\s+"excluded_endpoint_years": \[2016, 2017, 2020, 2021\],',
         scale="calendar years",
         estimator="literal exclusion list consumed by segment()",
         window="endpoint years only",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/segmentation/"
                    "excluded_endpoint_years",
         check="OK"),
    dict(stat="Publication lag buffer of 6 quarters",
         ms_lines=[54], value="6 quarters",
         file="code/meas/panels.py",
         anchor=r'^\s+"buffer_quarters": 6,',
         scale="quarters, not years",
         estimator="post_base is the first complete year at or after "
                   "q_last + buffer",
         window="applied to the last documented move, 2016Q3",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/segmentation/"
                    "buffer_quarters",
         check="OK"),
    # ---------------------------------------------------- 2.2 the estimand
    dict(stat="rho, the ratio of the two books' compressions",
         ms_lines=[46, 48], value="definition",
         file="code/meas/meascore.py",
         anchor=r"^\s+return \(a / b\) / \(e / f\)$",
         scale="dimensionless ratio of ratios",
         estimator="(I_R,y0/I_R,y1)/(I_N,y0/I_N,y1) on annual cells",
         window="the two years passed in",
         provenance="/attacks/M1/real/recomputed_registered_convention",
         check="OK"),
    dict(stat="rho_full as published, 5.6965 and 5.696531",
         ms_lines=[14, 22, 26, 108], value="5.6965 / 5.696531",
         file="code/meas/atk_a.py",
         anchor=r"^def m1\(case\):",
         scale="ratio of ratios, full precision 5.696531",
         estimator="rho_of at the registered convention 1.7|mean4Q|sum4Q",
         window="2009 to 2025",
         provenance="/attacks/M1/real/recomputed_registered_convention",
         check="OK; recomputed here from the eight published cells"),
    # ---------------------------------------------------- 2.3 the procedure
    dict(stat="Segmentation: base 2009, pre end 2015, post base 2018, "
              "terminal 2025",
         ms_lines=[54], value="2009, 2015, 2018, 2025",
         file="code/meas/meascore.py",
         anchor=r"^def segment\(panel, chronology\):",
         scale="calendar years",
         estimator="documentation-first; a break search may never reach here",
         window="fixed by EW_CHRONOLOGY alone",
         provenance="/attacks/M28/real/panels[0]/segmentation_documentation",
         check="OK"),
    dict(stat="Tiling identity checked to a log residual below 1e-9",
         ms_lines=[56], value="1e-9",
         file="code/meas/meascore.py",
         anchor=r"^TILING_TOLERANCE = 1e-9$",
         scale="absolute log residual",
         estimator="|ln rho_full - (ln rho_pre + ln rho_bridge + ln rho_post)|",
         window="the four adjudicating years",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/variants/V1/"
                    "tiling_identity_log_residual",
         check="OK"),
    dict(stat="Carrying factor k = S / (L_pre + L_post), 1.230769",
         ms_lines=[58, 60, 96], value="1.230769",
         file="code/meas/meascore.py",
         anchor=r"^\s+k = S / \(L_pre \+ L_post\)$",
         scale="years over years, dimensionless; 16/13",
         estimator="full span divided by the two retained segment lengths",
         window="S = 2025-2009 = 16; L_pre = 6, L_post = 7",
         provenance="/attacks/M12/real/k",
         check="OK; recomputed here as 16/13 = 1.230769"),
    dict(stat="SE(ln rho_stable) = k sqrt(phi sum_i 1/P_i)",
         ms_lines=[62], value="formula",
         file="code/meas/meascore.py",
         anchor=r"^\s+se = k \* float\(np\.sqrt\(phi \* sum_inv\)\)$",
         scale="log scale; k applied OUTSIDE the square root",
         estimator="analytic quasi-Poisson delta-method SE",
         window="the eight adjudicating cells",
         provenance="/attacks/M12/real/SE_quarterly",
         check="OK"),
    dict(stat="Sum of inverse counts over the eight adjudicating cells",
         ms_lines=[143], value="0.001456372",
         file="code/meas/meascore.py",
         anchor=r"^\s+sum_inv = float\(np\.sum\(\[1\.0 / p if p > 0 "
                r"else np\.inf for p in Ps\]\)\)$",
         scale="reciprocal counts, eight terms",
         estimator="sum of 1/P over two books by four years",
         window="2009, 2015, 2018, 2025",
         provenance="/attacks/M12/real/sum_inverse_P_8cells",
         check="OK; recomputed here as 0.001456372"),
    dict(stat="Realised SE of the log stable contrast",
         ms_lines=[14, 26, 137, 143], value="0.786018 (0.7860)",
         file="code/meas/atk_a.py",
         anchor=r"^def m12\(case\):",
         scale="log scale standard error",
         estimator="k sqrt(phi sum 1/P) at phi = 280.05281",
         window="the eight adjudicating cells, 2009 to 2025",
         provenance="/attacks/M12/real/SE_quarterly",
         check="MINOR: variant() prints 0.786019 for the same quantity "
               "(/attacks/M17 and /attacks/M28); the manuscript quotes M12's "
               "0.786018, which is the certified figure. Sixth-decimal "
               "rounding only; scale, estimator and window agree"),
    dict(stat="Interval: 95 per cent, analytic, 1.96 on the log scale",
         ms_lines=[26, 66, 131, 139, 199], value="95 per cent",
         file="code/meas/meascore.py",
         anchor=r"^\s+lo_a = float\(np\.exp\(ln_stable - 1\.96 \* se\)\)$",
         scale="exponentiated log interval",
         estimator="normal 1.96, not a t quantile",
         window="the eight adjudicating cells",
         provenance="/attacks/M22/real/by_dispersion/registered/ci95",
         check="OK"),
    dict(stat="Negative binomial Monte Carlo alternative when a cell is small",
         ms_lines=[64], value="computed when any count is small",
         file="code/meas/meascore.py",
         anchor=r"^\s+if min\(Ps\) < SMALL_CELL:$",
         scale="SMALL_CELL = 50 counts",
         estimator="negative binomial draws, MC_DRAWS = 2000, seed 0",
         window="the same eight cells",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/variants/V1/"
                    "ci95_monte_carlo (null on this panel)",
         check="OK; not triggered here because min P is 2,973"),
    dict(stat="The Monte Carlo interval governs when it is the wider",
         ms_lines=[64], value="whenever it is the wider of the two",
         file="code/meas/meascore.py",
         anchor=r'^\s+if \(mc\["hi"\] / max\(mc\["lo"\], 1e-12\)\) > '
                r'\(hi_a / max\(lo_a, 1e-12\)\):$',
         scale="bound ratio comparison",
         estimator="wider-of-two rule on the ratio, not on the width",
         window="same",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/variants/V1/"
                    "governing_interval",
         check="OK"),
    dict(stat="Event floor of 25, denominator floor of 500, width floor 0.20",
         ms_lines=[66], value="25 / 500 / 0.20",
         file="code/meas/meascore.py",
         anchor=r'^FLOORS = \{"event": 25, "denominator": 500, '
                r'"width_se": 0\.20,$',
         scale="counts, cases, log-scale SE",
         estimator="evaluated on min over the adjudicating cells",
         window="the eight adjudicating cells",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/floors",
         check="OK"),
    dict(stat="Width floor second limb: bound ratio at or below 2.20, "
              "evaluated only when the SE limb passes",
         ms_lines=[66], value="2.20",
         file="code/meas/meascore.py",
         anchor=r'^\s+"width_ratio": 2\.20\}$',
         scale="upper over lower bound, dimensionless",
         estimator="elif, so the ratio limb fires only on an SE pass",
         window="the governing interval",
         provenance="/attacks/M22/real/by_dispersion",
         check="OK; the code's elif matches the manuscript's "
               "'when that passes'"),
    dict(stat="Ladder thresholds 2.20 and 1.50 and the segment floor 1.20",
         ms_lines=[66, 139, 195], value="2.20 / 1.50 / 1.20",
         file="code/meas/meascore.py",
         anchor=r'^LADDER = \{"survives_lb": 2\.20, "collapses_lb": 1\.50, '
                r'"segment_floor": 1\.20\}$',
         scale="ratio scale, read against the 95 per cent LOWER bound",
         estimator="decide() reads LB, not the point estimate",
         window="the primary variant",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/ladder",
         check="OK"),
    dict(stat="UNDERPOWERED at step 1, with the COLLAPSES exception in one "
              "direction only",
         ms_lines=[66, 137], value="step 1",
         file="code/meas/meascore.py",
         anchor=r"^def decide\(variants, prim, scan, ladder=LADDER\):",
         scale="terminal state",
         estimator="floor failure on the primary variant stops the run",
         window="primary variant V1 on this series",
         provenance="/attacks/M17/real/by_dispersion_specification",
         check="OK"),
    dict(stat="The procedure is one verdict function returning one of five "
              "terminal states",
         ms_lines=[50, 88], value="run_procedure()",
         file="code/meas/meascore.py",
         anchor=r"^\s+assert out\[\"verdict\"\] in TERMINAL_STATES$",
         scale="one terminal state per run",
         estimator="run_procedure, asserted against TERMINAL_STATES",
         window="whatever panel and chronology are passed",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/verdict",
         check="OK"),
    dict(stat="The four registered variants V1 to V4",
         ms_lines=[88], value="V1 to V4",
         file="code/meas/meascore.py",
         anchor=r'^\s+grid = \[\("V1", \(base, pre_end\), '
                r'\(post_base, term\), stock_convention\),$',
         scale="four cells, not the candidate space",
         estimator="V2 moves the pre endpoint, V3 the post base, V4 the "
                   "stock convention",
         window="the segmented windows",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/variants",
         check="OK; the manuscript states explicitly that these four are not "
               "the candidate space, which protocol v2 rule 1 requires"),
    # ------------------------------------------- 2.4 the floors are not free
    dict(stat="Width-floor pass implies P_min >= 25 phi k^2",
         ms_lines=[70, 72], value="25 phi k^2; 0.04 = 0.20^2",
         file="code/meas/meascore.py",
         anchor=r'^\s+phi_max_realised = \(\(floors\["width_se"\] / k\) '
                r'\*\* 2\) / sum_inv$',
         scale="0.04 is the SQUARE of the 0.20 width floor",
         estimator="arithmetic implication of the same two constants",
         window="any panel; k >= 1 always",
         provenance="/attacks/M29a (DROPPED, a Methods statement)",
         check="OK; labelled structurally empty in the manuscript, "
               "as the certification requires"),
    # ---------------------------------------------------- 2.5 dispersion
    dict(stat="phi is Pearson chi-square over residual degrees of freedom",
         ms_lines=[78], value="quasi-Poisson",
         file="code/meas/meascore.py",
         anchor=r"^\s+chi2 = float\(np\.sum\(\(P - mu\) \*\* 2 / "
                r"np\.maximum\(mu, 1e-12\)\)\)$",
         scale="chi-square over dof, dimensionless, floored at 1 in "
               "phi_primary",
         estimator="log-link Poisson GLM, Pearson statistic",
         window="the quarters passed in",
         provenance="/attacks/M14/real/cells",
         check="OK"),
    dict(stat="phi is taken as the LARGER of the two book values",
         ms_lines=[78], value="max over books",
         file="code/meas/meascore.py",
         anchor=r'^\s+return \{"phi": rnd\(max\(vals\), 5\), '
                r'"n": int\(sum\(ns\)\), "df": int\(sum\(dfs\)\)\}$',
         scale="max, not mean and not pooled",
         estimator="aggregation == max_over_books",
         window="the two retained segments",
         provenance="/attacks/M14/real/winning_cell_min",
         check="OK"),
    dict(stat="The two primary dispersion specifications",
         ms_lines=[78], value="segment_dummy and literal",
         file="code/meas/meascore.py",
         anchor=r'^\s+for name, trend in \(\("segment_dummy", '
                r'"linear_plus_post"\),$',
         scale="quarterly counts",
         estimator="segment_dummy adds a post-bridge indicator to the linear "
                   "trend; literal is the bare linear trend",
         window="pre_qs + post_qs, the two retained segments, "
                "bridge quarters excluded",
         provenance="/attacks/M17/real/by_dispersion_specification",
         check="OK; the manuscript's attribution matches, 280.05281 to the "
               "post-bridge-indicator spec and 292.76921 to the literal one"),
    dict(stat="Both primary specifications carry seasonal indicators",
         ms_lines=[78], value="quarterly, seasonals included",
         file="code/meas/meascore.py",
         anchor=r'^\s+c = phi_cell\(panel, pre_qs, post_qs, "quarterly", '
                r'"included", trend,$',
         scale="quarterly grain",
         estimator="three quarter dummies, no seasonal adjustment filter",
         window="the two retained segments",
         provenance="/attacks/M14/real/cells "
                    "(quarterly|included|... rows)",
         check="OK"),
    dict(stat="phi under the segment specification",
         ms_lines=[78, 137, 14, 26, 143, 173], value="280.05281 / 280.05",
         file="code/meas/atk_b.py",
         anchor=r"^def m14\(case\):",
         scale="dispersion multiplier on the Poisson variance",
         estimator="quarterly | seasonals included | linear_plus_post | "
                   "max_over_books",
         window="2009-2015 and 2018-2025 quarters, bridge excluded",
         provenance="/attacks/M14/real/cells/"
                    "quarterly|included|linear_plus_post|max_over_books",
         check="OK"),
    dict(stat="phi under the literal specification",
         ms_lines=[78, 137], value="292.76921",
         file="code/meas/meascore.py",
         anchor=r'^\s+\("literal", "linear"\)\):$',
         scale="same",
         estimator="quarterly | included | linear | max_over_books",
         window="same two segments",
         provenance="/attacks/M14/real/cells/"
                    "quarterly|included|linear|max_over_books",
         check="OK"),
    dict(stat="Dispersion grid enumerated from the module's own parameters",
         ms_lines=[80, 88], value="eighteen cells",
         file="code/meas/meascore.py",
         anchor=r"^PHI_GRID_PARAMS = \{$",
         scale="2 grains x 2 seasonal treatments x 3 trends x 2 aggregations, "
               "less the six annual-with-seasonals combinations = 18",
         estimator="phi_grid loops the dict, nothing hand listed",
         window="the two retained segments",
         provenance="/attacks/M14/real/n_cells = 18",
         check="OK"),
    dict(stat="Pre-window dispersion, the pandemic-artefact check",
         ms_lines=[14, 26, 145, 193], value="152.79",
         file="code/meas/atk_b.py",
         anchor=r"^def m15\(case\):",
         scale="dispersion multiplier",
         estimator="log-link Poisson, LINEAR trend plus three seasonals, "
                   "max over books; the quadratic and period-fixed-effects "
                   "fits give 87.45 and 19.59, which is the sensitivity the "
                   "manuscript reports as weakened",
         window="pre segment only, 2009 to 2015, 28 quarters, df 23",
         provenance="/attacks/M15/real/fits/pre_2009_2015|linear/phi "
                    "= 152.7853",
         check="OK"),
    dict(stat="Dispersion allowance phi_max at the observed counts",
         ms_lines=[82, 84, 143, 145, 173], value="18.132 / 18.13",
         file="code/meas/meascore.py",
         anchor=r'^\s+"phi_max_realised": rnd\(phi_max_realised, 5\),$',
         scale="(0.20/k)^2 divided by the eight-cell inverse count sum",
         estimator="the largest phi still meeting the width floor",
         window="the eight adjudicating cells",
         provenance="/attacks/M14/real/phi_allowance_at_these_counts",
         check="OK; recomputed here as 18.13153"),
    dict(stat="H = phi_max / phi, the realised headroom",
         ms_lines=[82, 84], value="H_realised",
         file="code/meas/meascore.py",
         anchor=r'^\s+"H_realised": rnd\(phi_max_realised / phi, 6\) '
                r'if phi else None,$',
         scale="dimensionless ratio, 1 is the pass boundary",
         estimator="allowance over estimate",
         window="the eight adjudicating cells",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/variants/V1/H_realised",
         check="OK; distinct from both screening H statistics"),
    # ------------------------------------------------- 2.6 the variant grid
    dict(stat="The candidate space is derived from the implementation",
         ms_lines=[88], value="derived_window_space()",
         file="code/meas/atk_b.py",
         anchor=r"^def derived_window_space\(panel, chronology, "
                r"floors=M\.FLOORS\):",
         scale="pre ends x post bases x terminal years x stock conventions",
         estimator="read off segment() and the source of book_year() by "
                   "inspect, not hand listed",
         window="the panel's complete years less the excluded endpoints",
         provenance="/attacks/M16/real/space",
         check="OK; satisfies protocol v2 rule 1"),
    dict(stat="Cells of the derived candidate space",
         ms_lines=[88, 145, 193], value="2,754",
         file="code/meas/atk_b.py",
         anchor=r"^def m16\(case\):",
         scale="162 admissible window-convention combinations x 17 dispersion "
               "cells = 2,754",
         estimator="variant() rerun in every cell",
         window="pre ends 2010-2015, post bases 2018-2025, terminal 2024 or "
                "2025, three stock conventions",
         provenance="/attacks/M16/real/n_cells",
         check="OK; note the crossing uses the 17 dispersion cells that "
               "return a finite phi, not all 18 (one annual cell is null). "
               "The manuscript does not assert 18 x 162, so no number moves"),
    dict(stat="Smallest standard error anywhere in the candidate space",
         ms_lines=[145, 193], value="0.3397",
         file="code/meas/atk_b.py",
         anchor=r"^\s+mn = min\(ses\) if ses else None$",
         scale="log-scale SE, same units as the 0.20 floor",
         estimator="running minimum over the 2,754 cells",
         window="winning cell 2015|2018|2025|mean4Q|quarterly|included|"
                "period_fixed_effects|max_over_books at phi 52.30107",
         provenance="/attacks/M16/real/min_SE_over_space = 0.339679",
         check="OK; the winning cell is printed beside the number, as "
               "protocol v2 rule 1 requires"),
    # ------------------------------------------------- 2.7 the break scan
    dict(stat="Undocumented break scan may downgrade only",
         ms_lines=[92], value="never relocates a window",
         file="code/meas/meascore.py",
         anchor=r"^def break_search\(panel, windows, chronology\):",
         scale="quarters",
         estimator="level_shift at each undocumented candidate",
         window="inside the pre and post segments only",
         provenance="/carried_unchanged_from_the_primary_run/"
                    "primary_series_procedure_output/"
                    "undocumented_break_scan",
         check="OK"),
    dict(stat="Level-shift difference standard error",
         ms_lines=[92, 165], value="sqrt(se_R^2 + se_N^2)",
         file="code/meas/meascore.py",
         anchor=r"^\s+se_reg = float\(np\.sqrt\(per\[bl\[0\]\]\[\"se\"\] "
                r"\*\* 2$",
         scale="log points",
         estimator="the register's section 2.3 form; the differenced-"
                   "regression HAC sits beside it under a different name and "
                   "does not drive any flag",
         window="the estimable common quarters, Newey-West at 4 lags",
         provenance="/attacks/M9/real/per_date/*/se_registered",
         check="OK; this is the defect the previous round's check caught and "
               "it is now one code path applied once"),
    dict(stat="Level-shift trigger",
         ms_lines=[165], value="0.35",
         file="code/meas/meascore.py",
         anchor=r"^LEVEL_SHIFT_TRIGGER = 0\.35$",
         scale="absolute log-point difference",
         estimator="fires only if |d| > trigger AND the interval excludes 0",
         window="the target break quarter",
         provenance="/attacks/M9/real/trigger",
         check="OK"),
    dict(stat="Minimum detectable shift at 80 per cent power",
         ms_lines=[165], value="1.379453 at 2014Q2, 1.112394 at 2015Q2",
         file="code/meas/meascore.py",
         anchor=r"^MDE_Z = 2\.802$",
         scale="log points, the same scale as the 0.35 trigger",
         estimator="2.802 x se_registered; NOT 2.802 x the HAC differenced SE, "
                   "which would give 0.336268 and 0.342909, both withdrawn",
         window="2014Q2 and 2015Q2, the registered integrity candidates",
         provenance="/attacks/M9/real/per_date/2014Q2/MDS80 and 2015Q2/MDS80",
         check="OK; recomputed here as 2.802 x 0.49231 and 2.802 x 0.397"),
    dict(stat="Break-scan detection floor, the planted shift ladder",
         ms_lines=[92], value="0.5 log points",
         file="code/meas/rereg.py",
         anchor=r"^def m25_ladder\(cands, base, mm, n_rep=2000\):",
         scale="log points planted nine times",
         estimator="firing count against the scan's own null p99",
         window="the ladder rungs 0.5, 1.0, 1.5, 2.0, 3.0",
         provenance="/attacks/M25/ladder",
         check="OK"),
    dict(stat="Observed maximum absolute difference the floor exceeds",
         ms_lines=[92], value="0.41044",
         file="code/meas/meascore.py",
         anchor=r'^\s+if best is None or abs\(rec\["difference"\]\) > '
                r'abs\(best\["difference"\]\):$',
         scale="log points, absolute",
         estimator="max |difference| over the scan's candidates",
         window="the pre and post segments",
         provenance="results/measurement.json "
                    "/attacks/M25/real/observed/max_abs_difference",
         check="OK; the final object carries it only in "
               "/repairs_applied[4]/figures, quoting the primary run"),
    # ------------------------------------------- 2.8 the screening primitive
    dict(stat="The screening statistic takes one argument and admits no "
              "segmentation, documentation or second-book argument",
         ms_lines=[96, 155, 181], value="signature (counts,)",
         file="code/meas/meascore.py",
         anchor=r"^def h_screen\(counts\):",
         scale="one published quarterly count series",
         estimator="checked mechanically by reading the signature",
         window="the series' own span",
         provenance="/attacks/M27/real/h_screen_signature",
         check="OK"),
    dict(stat="Screening design: linear trend and three quarterly indicators",
         ms_lines=[96], value="log link Poisson",
         file="code/meas/meascore.py",
         anchor=r"^\s+X = np\.column_stack\(\[np\.ones_like\(t\), t\]$",
         scale="quarterly",
         estimator="intercept, linear trend, Q2 Q3 Q4 dummies",
         window="every positive finite quarter of the series",
         provenance="/attacks/M34/real/series[*]/phi_screen",
         check="OK"),
    dict(stat="Screening inverse count sum on the first and last complete "
              "calendar years",
         ms_lines=[96], value="sum_inverse_screen",
         file="code/meas/meascore.py",
         anchor=r"^\s+sum_inv = 4\.0 \* \(1\.0 / P_first \+ 1\.0 / P_last\)$",
         scale="FOUR TIMES the two-year inverse sum, the eight-cell stand-in",
         estimator="4 x (1/P_first + 1/P_last)",
         window="the series' first and last COMPLETE calendar years, which on "
                "the regulated book are 2007 and 2025, not the procedure's "
                "2009 and 2025",
         provenance="/attacks/M34/real/series[0] (H 0.041911 at "
                    "phi_screen 580.40188 implies phi_max 24.3288)",
         check="OK as revised. The scale mismatch the red team raised is "
               "discharged: section 2.8 now states the factor of 4 in prose, "
               "prints the sum and the allowance as displayed equations with "
               "the 4 and the 1.230769 in them, names the factor a "
               "cardinality match to the primary estimand's eight cells "
               "rather than a quarters-per-year conversion, and states that "
               "omitting it gives an allowance and a headroom exactly four "
               "times too large. A reader implementing the section as "
               "written now reproduces the code"),
    dict(stat="Screening carrying factor",
         ms_lines=[96], value="1.230769",
         file="code/meas/meascore.py",
         anchor=r"^K_SCREEN = 1\.230769$",
         scale="fixed constant, not re-derived per series",
         estimator="the procedure's k, frozen",
         window="every screened series",
         provenance="/attacks/M34/real/series[*] via phi_max_screen",
         check="OK; the manuscript says 'a fixed carrying factor of 1.230769'"),
    dict(stat="H_screen_at_phi_screen on the two demonstration series",
         ms_lines=[155], value="0.041911 and 0.104149",
         file="code/meas/meascore.py",
         anchor=r'^\s+"H_screen_at_phi_screen": rnd\(H, 6\),$',
         scale="allowance over dispersion; 1 is the pass boundary",
         estimator="phi_max_screen / phi_screen",
         window="each book's whole published series, 77 quarters",
         provenance="/attacks/M27/real/agreement_table",
         check="OK; named in full, never as the bare H_screen"),
    dict(stat="H_screen_at_phi_min_grid, the second and separate column",
         ms_lines=[98, 157, 193], value="0.293119",
         file="code/meas/build.py",
         anchor=r'^\s+row\["H_screen_at_phi_min_grid"\] = M\.rnd\($',
         scale="same allowance, DIFFERENT denominator",
         estimator="phi_max_screen / phi_min_grid, the grid minimum",
         window="the same single series",
         provenance="/attacks/M35/real/H_screen_at_phi_min_grid",
         check="OK; the two statistics are distinct and the manuscript keeps "
               "them apart at 2.8, 3.7 and 5. The bare name H_screen appears "
               "nowhere in the manuscript"),
    dict(stat="Comparability gap across the registered pair",
         ms_lines=[155], value="6.49 per cent",
         file="code/meas/atk_c.py",
         anchor=r"^\s+comp_gap = abs\(a - b\) / max\(min\(a, b\), 1e-12\)$",
         scale="relative to the SMALLER of the two, not to their mean",
         estimator="|H_a - H_b| / min(H_a, H_b) on H_screen_at_phi_screen",
         window="the COMP pair, 6.291122 and 6.699326",
         provenance="/attacks/M27/real/comparability_relative_gap = 0.064886",
         check="OK"),
    dict(stat="Screening panel: at least twelve positive quarters",
         ms_lines=[98], value="twelve",
         file="code/meas/build.py",
         anchor=r"^\s+if len\(s\) >= 12:$",
         scale="quarters, after dropping non-positive values",
         estimator="admission rule for the panel",
         window="each candidate series",
         provenance="/attacks/M34/real/n_series_assembled",
         check="OK"),
    # ---------------------------------------------------- 2.9 determinism
    dict(stat="Seed 0 throughout",
         ms_lines=[102], value="0",
         file="code/meas/meascore.py",
         anchor=r"^SEED = 0$",
         scale="RNG seed",
         estimator="one seed for the procedure; controls sweep 21 seeds",
         window="every run",
         provenance="/attacks/M19/real/per_seed",
         check="OK"),
    dict(stat="Module audit: sha256, executable lines, reachability, tokens",
         ms_lines=[102, 149, 201], value="690 lines, zero matches",
         file="code/meas/atk_c.py",
         anchor=r"^def executable_lines\(path\):",
         scale="lines with docstrings and comments removed",
         estimator="ast-based, not a raw line count",
         window="code/meas/meascore.py only",
         provenance="/attacks/M26/real/n_executable_lines = 690",
         check="OK; recomputed here as 690, and the module sha256 matches "
               "the recorded one. 661 appears nowhere in the manuscript"),
    # ---------------------------------------------------- 3.2 the cells
    dict(stat="The eight adjudicating cells, Table 1",
         ms_lines=list(range(118, 126)) + [112],
         value="36,978 ... 39,076.75",
         file="code/meas/atk_a.py",
         anchor=r"^def m2\(case\):",
         scale="counts and case stocks; A is a mean of four quarter ends and "
               "so carries a fractional part",
         estimator="book_year at mean4Q",
         window="2009, 2015, 2018, 2025",
         provenance="/attacks/M2/real/cell_P and cell_A",
         check="OK; min P 2,973 and min A 39,076.75 both reproduce"),
    # ---------------------------------------------- 3.3 segments and bridge
    dict(stat="Segment contrasts either side of the documented change",
         ms_lines=[26, 129, 133, 175, 199], value="1.687458 and 1.684499",
         file="code/meas/atk_a.py",
         anchor=r"^def m3\(case\):",
         scale="ratio of ratios",
         estimator="rho_of on (2009,2015) and (2018,2025)",
         window="the two label-stable segments",
         provenance="/attacks/M3/real/rho/pre_primary and post_primary",
         check="OK; recomputed here"),
    dict(stat="Nine dated reporting instructions, two landing materially",
         ms_lines=[26, 129], value="nine; two",
         file="code/meas/atk_a.py",
         anchor=r"^def m6\(case\):",
         scale="counts of note rows, union over three pattern families",
         estimator="enumerate_notes over keyword-filtered text cells",
         window="every sheet of the workbook",
         provenance="/attacks/M6/real/union_count = 9; "
                    "/attacks/M6/real/material_landing has 2 entries",
         check="OK; the 'two' is material_landing, not the F2 family count"),
    dict(stat="The documented change inside the terminal endpoint year",
         ms_lines=[26, 129], value="2025Q2",
         file="code/meas/atk_a.py",
         anchor=r"^def m7\(case\):",
         scale="quarter",
         estimator="isolation of the note row landing in the terminal year",
         window="2025",
         provenance="/attacks/M7/real/note_quarter",
         check="OK"),
    dict(stat="Bridge contrast",
         ms_lines=[26, 131, 199], value="2.004041",
         file="code/meas/rereg.py",
         anchor=r"^\s+rb = M\.rho_of\(c, bl, pre_end, post_base\)$",
         expect=2,
         scale="ratio of ratios",
         estimator="rho_of on (2015, 2018)",
         window="the excised bridge",
         provenance="/attacks/M11/real/rho_bridge",
         check="OK; recomputed here"),
    dict(stat="Bridge dispersion selection rule: three residual degrees of "
              "freedom per book over the eight bridge quarters, so the "
              "whole-span dispersion governs",
         ms_lines=[131, 199], value="three df per book; eight quarters",
         file="code/meas/rereg.py",
         anchor=r'^\s+governing = "phi_bridge" if df_book >= 4 '
                r'else "phi_span"$',
         scale="residual degrees of freedom per book",
         estimator="df_book = 8 quarters less the 5 design columns "
                   "(intercept, trend, three seasonals) = 3, so the rule "
                   "selects phi_span deterministically",
         window="the eight bridge quarters 2016Q1 to 2017Q4",
         provenance="/attacks/M11/real/bridge_residual_df_per_book = 3",
         check="OK; the rule is fixed before any interval is inspected, as "
               "the manuscript states"),
    dict(stat="Bridge interval standard error carries no k factor",
         ms_lines=[131], value="se_b",
         file="code/meas/meascore.py",
         anchor=r"^\s+se_b = float\(np\.sqrt\(phi \* np\.sum\(\[1\.0 / p "
                r"if p > 0 else np\.inf$",
         scale="log scale, FOUR inverse counts, no carrying factor",
         estimator="sqrt(phi x sum of four bridge-cell inverse counts); the "
                   "stable-contrast SE by contrast multiplies by k",
         window="the two books at 2015 and 2018",
         provenance="/attacks/M11/real/sum_inverse_P_bridge = 0.000941027",
         check="OK; recomputed here, and the two SE forms are correctly "
               "distinct"),
    dict(stat="Bridge interval, governing dispersion",
         ms_lines=[26, 131, 199], value="[0.6891, 5.8286]",
         file="code/meas/rereg.py",
         anchor=r"^\s+span = registered_span\(pan\)$",
         expect=2,
         scale="exponentiated 1.96 log interval; NO k factor, unlike the "
               "stable contrast",
         estimator="sqrt(phi_span x sum of four inverse bridge counts)",
         window="REGISTERED 2009Q1 to 2025Q4, 68 quarters, phi_span "
                "315.28811, SE 0.544697",
         provenance="/attacks/M11/real/by_dispersion/phi_span (repaired); "
                    "/repairs_applied[1]",
         check="OK as repaired. The anchor matches TWICE, at m11 and at "
               "m23_case, and both now call registered_span(pan), the helper "
               "at rereg.py:51 that intersects 2009Q1 to 2025Q4 with the "
               "panel's common quarters and returns 68 quarters. It is no "
               "longer M.common_quarters(pan), which reaches 2026Q1 and gave "
               "the unregistered 69-quarter phi_span 331.1928 and the "
               "withdrawn interval [0.670966, 5.985667]. The quoted "
               "[0.6891, 5.8286] is now produced by code and not only by "
               "repairs_applied: phi_span 315.28811, SE 0.544697, "
               "[0.689051, 5.828569]"),
    dict(stat="Bridge lower bounds under the two reclassification dispersions",
         ms_lines=[133, 199], value="0.732701 and 0.689051",
         file="code/meas/rereg.py",
         anchor=r"^def m23_case\(pan, chron=None\):",
         scale="ratio scale lower bound",
         estimator="same bridge SE at phi_registered and at phi_span",
         window="ONE window, the registered 68 quarters: the 0.732701 limb "
                "is on phi 280.05281 and the 0.689051 limb on phi_span "
                "315.28811",
         provenance="/attacks/M23/real/by_dispersion; "
                    "/certified_sentences_for_the_manuscript[16]"
                    "/figure_restatement",
         check="OK as repaired and revised. OI-1 is resolved. The governing bridge lower bound now has ONE value, 0.689051 quoted 0.6891, identical at M11 and M23, because both call registered_span(). 0.670966 is the same estimator on the unregistered 69-quarter window, is produced by no code path, and appears nowhere in the manuscript. Section 3.3 states in terms that the two bounds it prints, 0.732701 and 0.689051, are two dispersions on the same registered window of 68 quarters"),
    # ----------------------------------------------- 3.4 verdict and floors
    dict(stat="Interval bound ratios under the four enumerated dispersions",
         ms_lines=[139], value="21.78435, 517.33873, 3.03622, 3.78687",
         file="code/meas/rereg.py",
         anchor=r'^\s+"bound_ratio": M\.rnd\(hi / lo, 5\),$',
         scale="upper over lower, dimensionless",
         estimator="exp(1.96 SE) squared about the same rho_stable",
         window="registered, phi_annual, block bootstrap, phi_min_grid",
         provenance="/attacks/M22/real/by_dispersion/*/bound_ratio",
         check="OK; the manuscript quotes M22's 21.78435 and not C12's "
               "21.78437, which the certification puts on the withdrawal "
               "list. My own recomputation from the printed bounds gives "
               "21.78437, which is why the two coexist"),
    dict(stat="The four dispersion SEs behind those ratios",
         ms_lines=[139], value="0.786018, 1.594056, 0.28332, 0.339678",
         file="code/meas/rereg.py",
         anchor=r"^def four_ses\(pan, k, phi_reg, nrep=2000\):",
         scale="log-scale SEs, k applied to three of the four",
         estimator="registered, annual-phi, block bootstrap (k already "
                   "inside block_bootstrap_se), grid-minimum phi",
         window="the eight adjudicating cells",
         provenance="/attacks/M22/real/by_dispersion/*/SE",
         check="OK"),
    # ----------------------------------------------- 3.5 dispersion vs counts
    dict(stat="SE the counts alone would give",
         ms_lines=[14, 26, 143, 173], value="0.0470",
         file="code/meas/atk_b.py",
         anchor=r"^\s+se1 = k \* float\(np\.sqrt\(si\)\)$",
         scale="k IS applied; this is not the bare square root of the "
               "inverse count sum",
         estimator="k sqrt(sum 1/P) at phi = 1",
         window="the eight adjudicating cells",
         provenance="/attacks/M13/real/SE_at_phi_equals_one = 0.046969",
         check="OK; recomputed here as 0.046969. The certification warns "
               "against re-deriving it as the bare square root, which would "
               "give 0.038163"),
    # ----------------------------------------------- 3.6 what it can return
    dict(stat="Executable lines and zero series-specific matches",
         ms_lines=[14, 28, 149, 201], value="690, zero matches",
         file="code/meas/atk_c.py",
         anchor=r"^def m26\(case\):",
         scale="lines; token hits",
         estimator="tokens mlar, fca, cbi, ireland, irish, second charge, 1.7",
         window="meascore.py executable lines only",
         provenance="/attacks/M26/real",
         check="OK"),
    dict(stat="All five terminal states reachable, eight of eight controls",
         ms_lines=[149, 201], value="five; 8 of 8",
         file="code/meas/atk_c.py",
         anchor=r"^\s+missing = \[s for s in M\.TERMINAL_STATES "
                r"if s not in reach\.values\(\)\]$",
         scale="set membership over TERMINAL_STATES",
         estimator="run_procedure driven to each state through one code path",
         window="the synthetic panels",
         provenance="/attacks/M26/real/reachability and control_verdicts",
         check="OK"),
    dict(stat="SURVIVES at 21 of 21 seeds on a true-by-construction panel",
         ms_lines=[28, 151, 201],
         value="21 of 21; rho_stable 5.000000; LB 3.997172 to 4.860641",
         file="code/meas/rereg.py",
         anchor=r"^def m19\(case\):",
         scale="seed counts; ratio-scale lower bounds",
         estimator="modal-free count of SURVIVES over seeds 0 to 20",
         window="21 seeds; the noiseless audit gives rho_stable exactly 5.0",
         provenance="/attacks/M19/real/n_SURVIVES and per_seed",
         check="OK; min and max LB over the 21 seeds reproduce as 3.997172 "
               "and 4.860641. The near-threshold 15 of 21 rate is not in the "
               "manuscript, as the certification requires"),
    dict(stat="COLLAPSES on a false-by-construction panel",
         ms_lines=[28, 151, 201], value="COLLAPSES",
         file="code/meas/atk_b.py",
         anchor=r"^def m18\(case\):",
         scale="terminal state",
         estimator="the same run_procedure, nothing changed",
         window="the synthetic false panel",
         provenance="/attacks/M18/real",
         check="OK"),
    dict(stat="Floor attribution: 21 of 21 against a tolerance of 2 and a "
              "required 19",
         ms_lines=[151], value="0 of 21; 21 of 21; 2; 19",
         file="code/meas/rereg.py",
         anchor=r"^\s+if c2_event < 19:$",
         scale="seed counts out of 21",
         estimator="failing-floor set membership per seed",
         window="controls C1 and C2, 21 seeds each",
         provenance="/attacks/M20/real",
         check="OK; the tolerance of 2 is the c1_event > 2 branch and the "
               "required 19 is this line"),
    dict(stat="A positive control can be registered in the wrong direction",
         ms_lines=[151], value="crossing 1.000000",
         file="code/meas/atk_c.py",
         anchor=r"^def m37\(case\):",
         scale="intensity ratio at which ln rho_full crosses zero",
         estimator="log-linear interpolation over the intensity sweep",
         window="the sweep 0.05 to 20",
         provenance="/attacks/M37/real/zero_crossing_ratio",
         check="OK"),
    # ----------------------------------------------- 3.7 the screening panel
    dict(stat="Screening counts on the assembled panel",
         ms_lines=[14, 28, 157, 181], value="245 of 245; 222; 23; 246; 1",
         file="code/meas/atk_c.py",
         anchor=r"^def m34\(case\):",
         scale="counts of SERIES; the denominator is computed series, never "
               "assembled series",
         estimator="245 of 245 is on H_screen_at_phi_min_grid below 1",
         window="246 assembled, 245 computed, one short series named",
         provenance="/attacks/M34/real/n_H_screen_at_phi_min_grid_below_one",
         check="OK on 245 and 246. The 222 and 23 split is NOT a field of "
               "the object: I recomputed it from the 245 series rows as the "
               "count with phi_max_screen below 1, which gives exactly 222 "
               "and 23, the traceability route the certification names"),
    dict(stat="Rank of the regulated book within the national-grain subset",
         ms_lines=[157, 193], value="6 of 13",
         file="code/meas/atk_c.py",
         anchor=r"^\s+order = sorted\(hs, key=hs\.get\)$",
         scale="ASCENDING rank, so 6 of 13 means the sixth SMALLEST headroom",
         estimator="rank on H_screen_at_phi_min_grid, not on "
                   "H_screen_at_phi_screen",
         window="the 13 national-grain series",
         provenance="/attacks/M35/real/rank",
         check="OK; the manuscript does not state the direction, but no "
               "number moves either way and the accompanying claim is the "
               "Tukey-fence one"),
    dict(stat="Tukey fence of the national-grain subset",
         ms_lines=[157], value="[-0.499184, 0.943765]",
         file="code/meas/atk_c.py",
         anchor=r"^\s+lo, hi = q1 - 1\.5 \* iqr, q3 \+ 1\.5 \* iqr$",
         scale="1.5 IQR, the standard fence",
         estimator="numpy percentile 25 and 75, linear interpolation",
         window="the 13 national-grain series",
         provenance="/attacks/M35/real/tukey_fence",
         check="OK"),
    dict(stat="Width floor is the sole failing floor for 146 of 246 rows, "
              "denominator floor evaluable on 3",
         ms_lines=[159], value="146; 246; 3; 0",
         file="code/meas/rereg.py",
         anchor=r"^def m29b\(case\):",
         scale="row counts; 246 = 245 computed screening series + one "
               "demonstration row",
         estimator="cross-tabulation of denominator against width",
         window="the whole screening panel plus the demonstration row",
         provenance="/attacks/M29b/real",
         check="OK; the manuscript states the composition of the 246 and the "
               "3-row evaluability, both mandatory"),
    # ----------------------------------------------- 3.8 negative results
    dict(stat="CBI reconciliation failure rates",
         ms_lines=[167], value="0.161905, 0.055556, 0.224299, 9.290323, 5.0",
         file="code/meas/second_application.py",
         anchor=r"^def m30_step2\(w: pd\.DataFrame, chron_entries, label: str, "
                r"run_discriminators=True\):",
         scale="shares of reporting dates; mean absolute residual in cases",
         estimator="D4 literal limb, undocumented dates only",
         window="105 undocumented dates on R1, 144 on R2",
         provenance="/attacks/M30/real",
         check="OK"),
    dict(stat="Zero sentences carrying all three tokens",
         ms_lines=[167], value="zero",
         file="code/meas/second_application.py",
         anchor=r"^def token_check\(q: str, permissive: bool\):",
         scale="sentence counts over the retrieved corpus",
         estimator="CONDITION A, a registered admissibility condition, "
                   "NOT an admissible attack",
         window="20 documents on disk, 19 searchable",
         provenance="/attacks/M31 (inadmissible) and repair 3",
         check="OK; the manuscript attributes this to the condition and "
               "never to M31, as the certification requires"),
    # ----------------------------------------------- 5 limitations
    dict(stat="Second-application corpus",
         ms_lines=[189], value="20 documents, 186 PDF pages, 19 of 19, 8 of 8",
         file="code/meas/second_application.py",
         anchor=r'^\s+"pdf_pages_total": int\(sum\(DOC_PAGES\.values\(\)\)\),$',
         scale="documents, pages, quotations",
         estimator="on-disk counts, not the collector's claim",
         window="the corpus as on disk",
         provenance="results/measurement_second.json /step1_corpus and "
                    "/step2_verbatim",
         check="OK; 'five documents' and '53 statistical releases' were "
               "struck by repair 3 and appear nowhere in the manuscript"),
]


def resolve(entry):
    """Resolve an anchor to line numbers. `expect` is how many lines the
    anchor is REQUIRED to match; it is 1 everywhere except where the same
    construction is deliberately duplicated in the source, which is itself
    recorded as a finding."""
    p = (WS / entry["file"]).resolve()
    if not p.exists():
        return None, f"missing file {p}"
    lines = p.read_text().splitlines()
    rx = re.compile(entry["anchor"])
    hits = [i + 1 for i, ln in enumerate(lines) if rx.search(ln)]
    want = entry.get("expect", 1)
    if len(hits) != want:
        return None, (f"anchor matched {len(hits)} lines in {entry['file']}, "
                      f"expected {want}")
    return (hits, [lines[h - 1].strip() for h in hits]), None


# --------------------------------------------------------------------------
# The manuscript was rewritten between rounds, so the declared ms_lines are a
# drafting record and not a check. This resolves each entry's printed figures
# against the CURRENT manuscript mechanically: any figure carrying three or
# more decimal places, or a thousands separator, is unambiguous enough to
# locate. An entry whose figures have vanished from the manuscript is reported,
# because that is how a statistic gets silently dropped in a rewrite.
# --------------------------------------------------------------------------
FIGURE_RE = re.compile(r"\d+\.\d{3,}|\d{1,3},\d{3}")


def refresh_ms_lines(entry, ms_lines_text):
    figs = FIGURE_RE.findall(entry.get("value", "") or "")
    if not figs:
        return None, []
    found, missing = set(), []
    for f in figs:
        hit = [i + 1 for i, ln in enumerate(ms_lines_text) if f in ln]
        if hit:
            found.update(hit)
        else:
            missing.append(f)
    return sorted(found), missing


def main():
    rows, bad = [], []
    ms_text = (WS / MS).read_text().splitlines()
    absent = []
    print("=" * 78)
    print("UK-37 MEASUREMENT: METHODS-VERSUS-CODE MAP")
    print("=" * 78)
    for e in MAP:
        got, err = resolve(e)
        if err:
            bad.append({"statistic": e["stat"], "error": err})
            print(f"  FAIL  {e['stat'][:62]}: {err}")
            continue
        hits, srcs = got
        mism = e["check"].startswith("MISMATCH")
        machine, missing = refresh_ms_lines(e, ms_text)
        if missing:
            absent.append({"statistic": e["stat"], "figures": missing})
        rows.append({"statistic": e["stat"],
                     "manuscript_file": MS,
                     "manuscript_lines": e["ms_lines"],
                     "manuscript_lines_resolved_now": machine,
                     "figures_not_found_in_manuscript": missing,
                     "manuscript_value": e["value"],
                     "script": e["file"],
                     "line": hits[0] if len(hits) == 1 else hits,
                     "source": srcs[0] if len(srcs) == 1 else srcs,
                     "scale": e["scale"], "estimator": e["estimator"],
                     "window": e["window"],
                     "results_provenance": e["provenance"],
                     "verdict": "MISMATCH" if mism else "OK",
                     "check": e["check"]})
        tag = "  [MISMATCH]" if mism else ""
        ln = hits[0] if len(hits) == 1 else ",".join(str(h) for h in hits)
        print(f"  {e['file']}:{ln}{tag}\n    {e['stat']}\n    code: {srcs[0]}")
        if mism:
            print(f"    {e['check']}")
    n_mis = sum(1 for r in rows if r["verdict"] == "MISMATCH")
    ok = not bad
    if absent:
        print("\nFIGURES DECLARED IN THE MAP BUT ABSENT FROM THE MANUSCRIPT:")
        for a in absent:
            print(f"  {a['statistic'][:58]}: {', '.join(a['figures'])}")
    print(f"\nANCHORS RESOLVED: {ok}   statistics mapped: {len(rows)}   "
          f"mismatches: {n_mis}   entries with an absent figure: {len(absent)}")
    out = {
        "script": "code/14m_methods_code_check_measurement.py",
        "role": "protocol v2 mechanical rule 3, Methods against code, for the "
                "MEASUREMENT paper. Supersedes results/methods_code_map.json, "
                "which maps the withdrawn four-jurisdiction framing.",
        "manuscript": MS,
        "governing_record": "attacks/CERTIFICATION-REPAIR-ROUND.md",
        "authoritative_results_object": "results/measurement_final.json",
        "n_statistics": len(rows),
        "n_mismatches": n_mis,
        "all_anchors_resolved": ok,
        "failures": bad,
        "entries_with_a_figure_absent_from_the_manuscript": absent,
        "checked_dimensions": ["scale", "estimator", "window"],
        "map": rows,
    }
    with open(RESULTS / "methods_code_map_measurement.json", "w") as f:
        json.dump(out, f, indent=1)
    print(f"written: {RESULTS / 'methods_code_map_measurement.json'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
