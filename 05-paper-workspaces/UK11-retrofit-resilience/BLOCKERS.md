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
9. ~~**Levy incidence by income decile cannot be computed.**~~
   **RESOLVED IN REV 4 — this blocker was wrong (Section V).** Rev 3 claimed
   that signing the levy's incidence required Living Costs and Food Survey
   or NEED microdata. Round-2 R1 (MAJOR 6) pointed out that the **ONS Family
   Spending decile tables** are published workbooks under **OGL v3.0** — the
   same licence class as every other source in this pipeline — and permit a
   first-order incidence calculation with no microdata access. That is
   correct, and the computation is now in `06_round2.py` Section V: the levy
   is **regressive under both bracketing pass-through assumptions**
   (decile 1 pays 0.54% of income vs decile 10's 0.04% under flat
   pass-through; 0.39% vs 0.06% under consumption-proportional
   pass-through). **Lesson: "the open data does not support this" was
   asserted without checking the open data.** A blocker must name the
   specific table that was looked for and not found.

   **What remains genuinely uncomputable:** the **NET** distributional
   effect (delivery benefits minus levy incidence, by decile). Benefit
   incidence at household level is not available in open data — HEE
   publishes recipients by LA and by tenure, never by income decile. The
   paper signs the levy arm and states the net effect as uncomputed. R1
   explicitly permits this.
10. **Second hardship margin not added** (R3 MAJOR 4.2 asks for excess
    winter mortality by LA, council-tax arrears, or StatXplore caseloads,
    or an explicit dismissal). Not attempted in this pass — it was outside
    the seven computations commissioned and requires new data downloads.
    Flagged as the main outstanding referee request. Note that Section K's
    dilution arithmetic implies *any* rare-event area-level margin will
    face a similar power ceiling, so a second margin is likely to be
    uninformative for the same structural reason rather than a fix.
11. ~~**The small-area methodology description could not be verified against
    [41] in this pass**~~ **RESOLVED — Rev 3 reference audit (2026 edition)
    and REV 4 Section U (all six panel editions).** The methodology
    documents for every edition spanning the panel (2021–2026 editions, data
    years 2019–2024) were machine-read in full. Every predictor in every
    edition is a static dwelling/household/area attribute; zero occurrences
    of EPC/SAP/FPEER/"energy efficiency"/"efficiency rating"/"energy
    performance"/insulation/retrofit/boiler/heating as model inputs in any
    edition (the only "energy efficiency" hits are inside the metric's own
    name, "Low Income Low Energy Efficiency"). Every edition states the
    regional-constraint step. The documentary reconciliation is closed.

    *Acquisition note for reproducibility:* editions 2021–2025 are **not
    retrievable from gov.uk** — the methodology publication page carries only
    the current edition and replaces the PDF in place at each annual update.
    They were retrieved from the **UK Government Web Archive**; snapshot URLs
    and hashes are in `data/raw/MANIFEST.md`. Anyone re-running
    `01_download.py` depends on UKGWA availability for those five files.

## Rev 4 — could NOT be computed (round-2 referee requests)

12. **The surviving positive possession coefficients remain unexplained.**
    §A6 hypothesised tenure composition; Section P2 **tested and refuted**
    it (private-rented-share × year moves the s.21 coefficient from +0.344
    to +0.345, while completely absorbing a calibrated pure-tenure
    coefficient of the same size, 0.3440 → 0.0004; v2 A7, CERTIFIED). The
    feasibility ceiling (Section P1) establishes that **s.21 cannot** be a
    treatment effect — 7.35× the ceiling, above the 3× treated baseline
    Section T adopts — so that margin is residual confounding, but *which*
    confounder is not identified. **For the pooled landlord (2.47×) and
    mortgage (1.73×) margins the ceiling disposal is WITHDRAWN** (v2 A4,
    OVERTURNED): at a plausible treated baseline they cannot be ruled out as
    treatment effects on feasibility grounds, and they are not claimed as
    effects either. They are simply unexplained. The
    leading candidate the data cannot separate is differential post-2022
    cost-of-living / eviction dynamics in high-delivery areas. Testing it
    needs either household-level linkage (UKHLS, blocker 1) or an
    LA × year eviction-pressure series that does not exist in open data.
    **This is reported as unexplained, not resolved.**

13. **The treated-group baseline claim rate is not observable.** Section T
    presents the required fall as a *function* of it (1×–5× the population
    mean) rather than asserting a value, and Section T2 bounds the treated
    *tenure* mix from HEE T4.3. But MoJ possession statistics carry no
    information on the energy-efficiency or benefit status of the household,
    so the treated group's own claim rate cannot be computed from open data
    at any geography. The 1×–5× range is a stated sensitivity, not an
    estimate.

14. **R1's Dutch TNO "LILEK" lead (MAJOR 1) was not verified in this pass.**
    R1 flags it explicitly as "a lead, not a fact" and asks that it be
    verified before citing. It is a literature/verification task rather than
    a computation, and belongs to the reference-verification agent, not to
    this pipeline. Until verified, §7.3's generalisation must stay in the
    conditional/prospective form R1 requires.

15. **National-level accounting reconciliation (round-2 R1 MAJOR 7) not
    attempted.** R1 asks for observed national LILEE decline vs the
    mechanical-exit prediction from national delivery, on the same grid.
    The inputs are in hand (Table A1 flows; published England LILEE series),
    so this is feasible and is the main outstanding *computable* referee
    request. It was outside the nine computations commissioned for Rev 4.

## No failures to report

All 20 files in `data/raw/MANIFEST.md` downloaded successfully on
2026-07-15, and the 8 Rev 4 additions on 2026-07-16 (2 ONS, 1 gov.uk,
5 via the UK Government Web Archive). No placeholder data anywhere in the
pipeline.

**One deliberate exception to "nothing is simulated", disclosed:** Section R
(`06_round2.py`) runs a semi-synthetic Monte Carlo. Its *outcomes* are
simulated by construction — that is the point of the exercise — but its
**treatment paths are the real observed ones**, and every nuisance parameter
is calibrated by least squares on the real panel rather than assumed. It is
labelled as simulated wherever it is reported and is never used as evidence
about the world, only as evidence about what the estimator would do to a
known truth.

All Rev 3 computations (`code/05_redteam.py`) and Rev 4 computations
(`code/06_round2.py`) run end-to-end and are deterministic — seeded
bootstraps and a seeded Monte Carlo; `redteam_summary.json` and
`round2_summary.json` both verified byte-identical across re-runs. The full
pipeline was re-run end to end at Rev 4: `analysis_summary.json` and
Figures 1–3 regenerate byte-identical to Rev 3; `redteam_summary.json` and
Figure 4 change only via the two intended Rev 4 corrections (the `hdfe()`
dof fix and the Table 6 two-way FWL fix).
