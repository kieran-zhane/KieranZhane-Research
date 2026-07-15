# UK-7 Blockers and caveats (2026-07-15)

No hard blockers: all lead datasets are open (LCCC Data Portal OGL v3, Elexon
Insights open endpoints, DESNZ REPD OGL v3) and were downloaded without keys or
registration. Caveats and limitations to carry into the manuscript:

1. **Elexon MID history starts 2016-09-12** on the Insights API — the MID
   cross-check series cannot cover Jan–Aug 2016. The primary IMRP series starts
   2016-06-30 (when CfD settlement began), so 2016 negative-hour counts are
   partial on both series; analysis and figures start at 2017.
2. **2026 is a partial year** (generation data to 2026-07-05; IMRP to
   2026-07-13; MID to 2026-07-15). All 2026 values are flagged `partial_year`
   in the analysis CSVs and marked in figures.
3. **Day-ahead vs intraday negative-hour counts differ by design**: the MID
   intraday index shows 1.4–2.1x more negative hours than the day-ahead IMRP.
   Both are reported; the IMRP is the contractually relevant series for CfD
   revenue (it is the intermittent market reference price).
4. **Baseload "market revenue" is valued at BMRP** (season-ahead baseload
   reference), not achieved PPA prices; intermittent market revenue is valued
   at the unit-day generation-weighted IMRP. This is the CfD settlement
   convention, not observed bilateral revenue.
5. **Auction strike prices are in 2012 real GBP/MWh** (as awarded);
   realized strike comparisons use the CPI-indexed nominal strikes from the
   settlement dataset. The two are never mixed in one figure axis.
6. **Solar PV capture ratios before 2025 rest on a tiny fleet** (five AR1
   units, <30 GWh/yr) and are noisy; flagged in Figure 1 footnote and RESULTS.
7. **REPD row count**: the raw CSV has 15,919 physical lines but 14,316
   parsed records (quoted fields contain newlines). The manifest reports the
   line count; analysis uses parsed records.
8. **dataviz palette validator not run**: no JavaScript runtime (node/bun/deno)
   exists on this machine, so `scripts/validate_palette.js` could not be
   executed. Mitigation: figures use the skill's pre-validated reference
   categorical palette in its exact fixed slot order (documented worst
   adjacent CVD deltaE 24.2 against a >=12 target) with direct labels
   relieving the low-contrast slots.
9. **LCCC `datastore_search_sql` endpoint returned empty responses**; full
   datastore dumps were used instead (no impact on results).
10. **Companies House SPV matching is deliberately not attempted** at this
    stage, per protocol — noted as next stage in RESULTS.md.
