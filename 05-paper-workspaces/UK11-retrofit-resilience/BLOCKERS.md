# UK-11 Blockers & limitations

## Requires the user (documented, not worked around)

1. **Understanding Society (UKHLS) household-level extension.** The
   household-level version of this paper (retrofit receipt vs subsequent
   arrears/financial distress at the household level) requires the user's
   UK Data Service registration and an End User Licence download of
   Understanding Society (SN 6614) — same blocker as UK-3. The present
   pipeline is the area-level design only.

## Data-driven limitations (handled honestly in code/RESULTS.md, not fixable upstream)

2. **No public LA x month ECO delivery table.** DESNZ publishes ECO by LA
   only as cumulative counts per annual detailed-report edition. Annual flows
   are recovered by differencing editions (Dec 2018–Dec 2025 year-ends), so
   revisions land in publication years and scheme phases (ECO3 ends Mar 2022,
   ECO4 starts Apr 2022) do not align exactly with calendar-year flows.
3. **ECO3->ECO4 rule change fails as an instrument** (assessed in
   `03_analysis.py` section E): the shifter-relevance diagnostic (joint
   model F of the delivery shift on baseline fuel poverty + IMD) is only
   5.9, and the shifter is deprivation-linked, violating exclusion.
   Reported as infeasible; no IV estimates are presented as causal.
   A heterogeneity-robust Callaway–Sant'Anna-style check was added instead
   (section F; post-audit).
4. **Fuel-poverty metric break** LIHC->LILEE at data year 2019 (2021
   publication): panel regressions restricted to LILEE years 2019–2024.
5. **MoJ possession statistics** identify claims by claimant type
   (mortgage/landlord) at LA level but contain no information on the housing
   or energy-efficiency status of the affected household; the possessions
   test is therefore a coarse area-level reduced form (result: null).
6. **Green Homes Grant voucher statistics** end at the October 2022 final
   release (scheme closed March 2021); LAD/HUG successor schemes are included
   in the HEE tables from the 2024 edition onward but not as a consistent
   LA x year series, so GHG/LAD/HUG enter as static cross-sectional totals only.

## No failures to report

All 20 files in `data/raw/MANIFEST.md` downloaded successfully on
2026-07-15; no simulated or placeholder data anywhere in the pipeline.
