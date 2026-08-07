# UK-7 Blockers and caveats (Rev 3, 2026-07-16)

## Rev 3 — what could NOT be computed, and why

1. **Per-CfD-phase attribution of AR3 output is impossible.** LCCC's CfD-to-BM-Unit
   mapping covers only Sofia's three AR3 contracts (of 22 AR3 contracts), and even
   there it is **many-to-many**: `T_SOFOW-11` maps to both AR3-SOW-101 and
   AR3-SOW-102, `T_SOFOW-21` to AR3-SOW-101 and AR3-SOW-103. A BMU's output
   therefore cannot be attributed to an individual contract phase. All AR3 premium
   figures are computed at **plant** level, where contracted capacity and nameplate
   can be reconciled. Seagreen, Dogger Bank A and Dogger Bank B are absent from the
   LCCC mapping entirely; their BMUs were identified from the **Elexon BM Unit
   registry** (`leadPartyName`/`bmUnitName`) — a public, verifiable source, but a
   name-based identification, not an LCCC-certified mapping.
2. **Seagreen's premium rests on one stated attribution convention, and the
   one-dimensional bound of earlier revisions is withdrawn (v2/envelope,
   2026-08-07).** Its AR3 contract covers 454 MW of a 1,075 MW plant (REPD), so
   output is pro-rated 0.422 under the stated convention; nothing in the public
   data says which MWh are contracted. The manuscript now reports the full
   admissible convention envelope instead of a bound: £0 m to £242.28 m across
   1,080 cells, stated-convention figure £80.96 m at the 39th percentile, winning
   cells in MANUSCRIPT Table A8 and attacks/ENVELOPE-CHECK.md. Sofia/Dogger Bank
   A/Dogger Bank B need no attribution assumption (contracted MW = nameplate MW).
3. **AR3 indexed strikes are constructed, not observed.** AR3 never activated, so no
   indexed strike exists in the settlement record. The CPI path is identified from
   contracts that did activate (median factor across 17–50 units/year, sd ≤ 0.028)
   and validated against DESNZ's dual-basis AR7 figures (1.391 vs 1.3934, 0.17 %).
   It is an identified path, not a contractual quotation for these units.
4. **Generation inside six-hour episodes is measured at day resolution for the CfD
   fleet.** Settlement generation is unit-day, so `six_hour_episodes.csv` reports CfD
   generation on **days containing** a qualifying episode, not generation within the
   episode hours. (For the four AR3 plants, B1610 gives true half-hourly output, so
   their carve-out adjustment *is* hour-exact.) R1's M3 request for an hourly
   fleet-level cross-check (Elexon national wind out-turn) was **not** in the
   required scope and is not attempted here.
5. **The concentration/covariance term does not identify the mechanical channel.**
   `N·cov(w,r)` conflates a changing output profile with prices responding to that
   output. The decomposition establishes that the wind trend runs through the
   output–price covariance, *not* that the trend is arithmetic; the Rev 3
   trend-share percentages are withdrawn (v2 A6: the share is unstable across
   admissible estimation choices). No causal separation is available from these
   data.
6. **Dogger Bank C cannot be observed at all.** No BMU is registered with Elexon
   (verified against the full 3,035-BMU registry) and REPD records it Under
   Construction, so its 1,200 MW contributes exactly zero to every AR3 output and
   premium figure — a measured absence, not an omission.
7. **The stylised DSCR-by-vintage bridge (R1 M7(ii)) was NOT built.** Per
   ADJUDICATIONS §A3 it is optional and requires assumed capital structures that are
   not measured. Omitted rather than fabricated.

## Original blockers and caveats (Rev 1–2, still current)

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
