# BLOCKERS — UK-8 scenario backtest

Documented per PAPER-PROTOCOL.md. None of these prevented G2; workarounds noted.
**Rev 2 (post-audit, 2026-07-15):** items 1 and 5 updated per `audit/AUDIT.md`.
**Rev 4 (post-red-team, 2026-07-16):** items 8–10 added.

## Rev 4 additions

8. **Requesting the Chart 4.4 data from the Bank of England — needs the user.**
   Referee 1 (minor 1a) and referee 3 (MAJOR 3) both require the manuscript to state
   whether the underlying values were requested from the Bank before digitising.
   Referee 3 calls it "the single largest avoidable institutional-risk exposure".
   **No request has been made**, and sending correspondence on the authors' behalf is
   outside this pipeline's remit. Action for the user: either make the request and
   report the outcome in §4.3 of the manuscript, or state plainly that none was made.
   Either answer improves the paper; a refusal would itself strengthen the §7.3
   argument for publishing backtestable outputs.

9. **The watchlist premise is undocumented (referee 1 M1) — a literature task, not a
   computation.** The paper's licence to run the test rests on CBES-style sectoral
   rankings being consumed as near-term watchlists; the claim appears three times with
   zero citations. Pinning 2–3 sources (BoE follow-up communications/SS3/19; bank
   Pillar 3/TCFD sector watchlists; rating-agency transition heat maps) or reframing
   as hypothetical-use is required before G3, and is not something the pipeline can
   settle from the data.

10. **Sector pre-trend counterfactuals are not identified, in either direction.** The
    trend-based baselines that reverse the sign (§3.2 of RESULTS.md) extrapolate four
    years of fitted trend five years forward on annual counts of 6–70 per sector. They
    are not more credible than the flat-2019 baseline — they are simply not less
    credible, which is exactly why the backtest's sign cannot be claimed. No open data
    resolves this: it would need a sector-level counterfactual insolvency model whose
    own validity is precisely what is at issue. Stated as a bound, not worked around.

1. **No machine-readable CBES sectoral data.** The Bank of England published the 2021
   CBES results (24 May 2022) as a web page + PDF only; there is no data annex, chart
   data download, or aggregate-results spreadsheet (checked the results page HTML for
   any `/-/media/` xlsx/zip assets — none exist). Workaround: Chart 4.4 (p. 43 of
   `data/raw/boe_cbes_2021_results_may2022.pdf`) digitised by colour segmentation of
   the 4×-rendered page with gridline-calibrated axes (`code/02_clean.py`). Rev 2
   fixes a calibration defect flagged by the audit (a spurious top-edge line entered
   the gridline fit as "55 pp"; candidates are now capped at the 50-pp axis maximum);
   corrected values agree with the audit's independent re-digitisation to ≤0.2 pp
   (stated precision ±0.5 pp). All downstream use is rank-based and rank orderings
   are identical under pipeline and audit values. If exact values are ever needed, a
   data request to the Bank would be required. The PDF is © Bank of England (not
   OGL): kept locally in `data/raw/`, excluded from any repo via `.gitignore`.

2. **CBES publishes only 7 sectors.** Chart 4.4 covers the climate-vulnerable subset
   (mining/extraction, three manufacturing splits, utilities, crop/animal, forestry/
   fishing). Bank-level sectoral projections for services sectors were collected in
   the CBES data templates but never published, so the backtest of the *published*
   prediction is limited to n=7 sectors plus a rest-of-economy benchmark. This caps
   statistical power (minimum attainable two-sided p ≈ 0.0004 at ρ=1; observed
   correlations are not significant) — stated in RESULTS.md.

3. **Raw NGFS scenario data requires registration.** Sector-level NGFS Phase 2 output
   lives in the IIASA/NGFS Scenario Explorer, which requires a (free) user account —
   a registration blocker per protocol. Workaround: the CBES results PDF (p. 21)
   states the CBES Late Action scenario *is* the NGFS Delayed Transition (disorderly)
   scenario as operationalised by the Bank, so the NGFS-disorderly sectoral ranking
   enters the backtest via CBES Chart 4.4. If independent NGFS sectoral paths are
   wanted for a robustness table, the user would need to create an IIASA Scenario
   Explorer account.

4. **BoE website blocks non-browser fetchers (HTTP 403).** Downloads succeed with a
   browser User-Agent header; `01_download.py` sets one. No action needed.

5. **Insolvency record-level data has no Northern Ireland coverage** and industry is
   missing ("industry not captured", section V) for 2.0% of E&W records over the full
   panel (1.2% within the 2021Q3–2024Q4 analysis window). Analysis is England &
   Wales; Scotland (10,734 records) retained in raw data but excluded from the panel
   to match the headline E&W statistics.

6. **2026Q2 is partial** (record-level file runs to 31 May 2026); dropped from the
   panel. The published Insolvency Service statistics are provisional [p] for recent
   months and may be revised.

7. **ONS energy intensity reliability flags**: SIC groups 14, 31 and 36 are suppressed
   by ONS as low-reliability. Analysis uses section-level (letter) intensities, which
   ONS still publishes for all sections A–T, so this does not bind; noted for any
   future group-level extension.
