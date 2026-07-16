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

## Rev 3 — could NOT be computed with the data held (red-team requests)

7. **ECO-specific EPC band-crossing share (`s`) is not published.**
   Required for the definitional calibration (R1 MAJOR 3, R3 MAJOR 5).
   HEE Table 4.4 publishes pre/post EPC upgrade matrices for the
   **Exchequer-funded schemes only** — LAD Phases 1–3, HUG Phases 1–2, SHDF
   Waves 1–2.2 — in both the 2024 and 2025 editions. There is **no ECO band
   matrix**. Computed workaround: the pooled grant-scheme analogue
   (s = 0.742 over 109,382 sub-Band-C dwellings) is reported as a *labelled
   analogue*, never as an ECO figure, and the calibration is presented as a
   grid over s ∈ {0.3, 0.4, 0.5, 0.742}. An ECO-specific `s` would need
   Ofgem ECO4 delivery microdata or a DESNZ ad-hoc release.
8. **Share of ECO-treated households LILEE-counted pre-treatment (`f`) is
   not published at any geography.** Entered as a grid (0.5/0.7/0.9). It is
   high by construction (ECO eligibility runs through means-tested benefits
   and requires sub-Band-C dwellings) but unobservable in open data. The
   width of the reclassification band (0.87–3.88 pp) is driven mostly by
   uncertainty in `s` and `f`; narrowing it requires scheme microdata.
9. **Levy incidence by income decile cannot be computed.** ECO costs are
   published only as GB scheme totals (HEE T5.1), so Section N reports the
   **mean** levy per GB household-year (£57.23 for 2023–25), not an
   incidence estimate. Establishing the regressivity R1 asserts (MAJOR 5)
   requires energy-consumption-by-income-decile data (ONS Living Costs and
   Food Survey / DESNZ NEED), which is a separate acquisition. The paper
   can therefore state the levy's *existence and magnitude* but cannot sign
   the net distributional effect.
10. **Second hardship margin not added** (R3 MAJOR 4.2 asks for excess
    winter mortality by LA, council-tax arrears, or StatXplore caseloads,
    or an explicit dismissal). Not attempted in this pass — it was outside
    the seven computations commissioned and requires new data downloads.
    Flagged as the main outstanding referee request. Note that Section K's
    dilution arithmetic implies *any* rare-event area-level margin will
    face a similar power ceiling, so a second margin is likely to be
    uninformative for the same structural reason rather than a fix.
11. **The small-area methodology description could not be verified against
    [41] in this pass** (R2 M4 asks which inputs vary at LA level and over
    time). Section H tests the *consequence* of the stated mechanism
    empirically, which is the decisive test either way, but the
    documentary reconciliation remains open.

## No failures to report

All 20 files in `data/raw/MANIFEST.md` downloaded successfully on
2026-07-15; no simulated or placeholder data anywhere in the pipeline.
All Rev 3 computations in `code/05_redteam.py` run end-to-end and are
deterministic (seeded bootstraps; `redteam_summary.json` verified
byte-identical across re-runs).
