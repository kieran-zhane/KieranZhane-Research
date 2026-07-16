# BLOCKERS and scoped-down items — UK-1

Per PAPER-PROTOCOL.md: nothing here was worked around silently. Each item states
what was found, what was done instead, and what unblocking actually requires.
Written 2026-07-16 against the G2 run. Numbers are computed, not estimated.

---

## 1. No point-in-time company register — the survival design is not identified

**This is the binding constraint on the paper as specified.**

The Companies House Basic snapshot (2026-07-01) contains **only companies still
on the register**: `dissolution_date` is populated for **0 of 5,734,779** rows
and no "Dissolved" status exists (computed, `03_analysis.py` →
`register_attrition`). The snapshot is also the **only** source of registered
addresses, and the address is the only means of linking an EPC premises to a
company. The two facts compound: every company dissolved before 2026-07-01 is
absent from the risk set **and** from the event count, and there is no
substitute address source to bring it back.

Measured consequence: of 55,716 Gazette insolvency notices from 2022–2024,
36,533 carry an extractable company number and only **15,963 (43.69% of those,
28.65% of all notices)** link to the 2026 register. The residual is dominated by
register attrition, and the attrition is **non-random**:

| Event type | Link rate given company number |
|---|---:|
| winding_up_order (slowest to close) | **79.51%** |
| administrator_appointment | 46.42% |
| cvl_liquidator_appointment | **31.52%** |
| cvl_resolution | 28.07% |

A hazard model on this risk set estimates the hazard of *slow* insolvency among
*survivors*. Bias direction: if low EPC bands raise failure risk, low-band firms
are likelier to have failed and dissolved, hence likelier to be absent, so the
observed gradient is **attenuated** (the reported estimates are conservative in
sign).

**What was done instead.** The survival/hazard design is **reported as not
identified** rather than estimated and dressed with caveats. The paper reports
the identified estimand: a cross-sectional association between premises
efficiency and an **open insolvency process** on the 2026 register, conditional
on covariates, and explicitly conditional on the sample selection characterised
in RESULTS.md §2.4.

**Unblocking requires** either:
- capturing the Basic snapshot **monthly from now on** (~0.5 GiB/month, a
  10-minute scheduled job) so a point-in-time register accumulates — Companies
  House publishes **no** historic Basic snapshots and they cannot be bought or
  backfilled (`_shared-infrastructure/BLOCKERS.md` §5); or
- the CH filing-history / streaming API to reconstruct status histories, costed
  in `_shared-infrastructure/docs/SCALE-PLAN.md` §2.

**User action:** decide whether to start the monthly snapshot capture now. Every
month of delay is a month of panel that cannot be recovered later.

---

## 2. UPRN cannot link premises to companies (open-data impossibility)

90.31% of EPC certificates (1,176,148 of 1,302,387) carry a UPRN, and it is a
clean premises identifier. **Companies House publishes no UPRN**, and no open
UPRN↔company crosswalk exists: UPRN is an Ordnance Survey AddressBase
identifier, and AddressBase Premium is licensed, not open.

**Done instead:** UPRN is used for **premises identity only** (stage 01 keying
and deduplication), never for the firm match. The firm match is postcode +
normalised address, with the tiers and measured rates in RESULTS.md §2.2.

**Unblocking requires** an AddressBase Premium licence (public-sector /
commercial terms), which would also resolve most of §3. Not a code problem.

---

## 3. Match precision is bounded, not scored; no occupancy source

The paper reports match **rates**, and two hard diagnostics, but **no scored
precision rate**:

- The `(postcode, street number)` tier (T2) was tested and **rejected**: of
  386,976 T2 pairs where both sides name a floor, **316,874 (81.88%) name
  different floors** — the certificate rates space the company does not occupy.
  T1 (identical address string) is **0.00%** (0 of 6,560) by construction.
- That test is a **lower bound**: only 5.31% of EPC addresses and 5.35% of
  registered addresses name a floor at all, so most building-level mismatch is
  undetectable with the address strings alone.

50-pair audit samples per tier are exported
(`data/processed/audit_sample_*.csv`) and were inspected qualitatively — that
inspection is what produced the floor diagnostic — but a **scored precision
rate on a powered sample is not claimed**.

Even a perfect address match cannot establish **occupancy**: an exact match
means the registered office is at that building, not that the firm trades there.
The concentration filter is a proxy for "this is not an agent", not evidence of
occupancy.

**Unblocking requires** the **VOA non-domestic rating list** (open), which
records rateable occupiers per hereditament and would give an independent,
occupancy-based address source to (a) score precision and (b) test the
registered-office assumption directly. It was **not retrieved in this build**
(scope). This is the single highest-value addition to the paper.

---

## 4. The 2022–23 energy-shock design has no pre-period

The Gazette sample begins **2022-01-01**; the energy shock began 2021 Q4. There
is therefore **no pre-shock observation**, no pre-trend, and no difference to
difference. The specified efficiency × energy-intensity diff-in-diff is
**reported as not identified**, not estimated on a truncated window.

Compounding: the sample is non-uniform by event type — winding-up and
administration cover 2022–2024, but **both CVL notice types cover 2023 only**,
and CVL is the modal SME insolvency route.

**Done instead:** cross-sectional associations only (RESULTS.md §4.5), using ONS
energy intensity by SIC section. The band × intensity interactions are null.

**Unblocking requires** extending the Gazette pull back to ~2015: **3–6
overnight fair-use windows** (21:00–07:00 UK, ≤5 req/10 s), costed in
`_shared-infrastructure/docs/SCALE-PLAN.md` §3. Each category-year is an
independent restartable unit. No registration or key needed. This is cheap and
is the second-highest-value addition.

---

## 5. MEES 2018/2023: descriptive only, causal design not identified

The F/G share of "Property to let" certificates falls **10.41% (2017) → 3.61%
(2018)** across the 1 April 2018 new-lettings ban, and 1.048% → 0.579% across
the 1 April 2023 all-lettings ban. The break is real and computed.

It **does not identify** an effect on firm distress:
1. The collapse is **mechanically consistent with compliance itself** (an F/G
   property may not be let, so F/G let-certificates stop being lodged), and
   equally consistent with selective non-lodgement or re-assessment to clear the
   threshold. The register cannot separate these.
2. Certificates are observed; **tenancies are not**. No tenancy start date, no
   landlord/tenant flag.
3. The firm-level design needs to know which matched firm is landlord and which
   is occupier. Companies House gives neither.

**Done instead:** reported as a descriptive compositional break with the
alternative explanations stated (RESULTS.md §4.6).

**Unblocking requires** tenancy/lease data (not open) or VOA occupancy (§3).

---

## 6. Balance-sheet covariates cover 4.47% of the sample

Only **two single-month** accounts files exist locally (May 2026: 258,176
filings; September 2023: 293,407). Overlap with the 150,018-firm primary sample
is **6,709 firms (4.47%)** for May 2026 and 5,844 (3.90%) for September 2023
(computed). Turnover is not tagged at all in small-company filings, and
`total_assets` coverage is 0.99% register-wide
(`_shared-infrastructure/docs/INFRASTRUCTURE.md` §2).

**Done instead:** firm size is proxied by EPC **`floor_area`** (m², 100%
coverage, and a genuine premises-scale measure rather than a balance-sheet
one). Age comes from the incorporation date (100%). No balance-sheet covariate
is used, so no result depends on a 4% subsample.

**Unblocking requires** the full ~110 GiB iXBRL corpus: ~20 h wall-clock on this
laptop with a delete-after-parse loop (peak disk ~5 GiB), or ~£5–20 of cloud
spot compute for 3–6 h. Costed in `_shared-infrastructure/docs/SCALE-PLAN.md`
§1. Note the 6.70% `scale="-2"` employee-tagging defect documented there.

---

## 7. Scoped-down / recorded decisions (not blockers)

- **`recommendations-*.csv` (10,791,871 rows) unused.** The design needs ratings
  and premises attributes, not improvement-measure lists. Recorded so its
  absence is a decision, not an oversight.
- **Trade-credit channel (portfolio RQ3) not attempted.** The Payment Practices
  Reporting dataset (open) was not retrieved in this build.
- **Band A+ pooled into A** for estimation: 101 firms, **0 events** in the
  primary sample, i.e. perfect separation. Pooling is applied to every model so
  the band scale is identical throughout. A+ is preserved as a distinct band in
  the parsed data and in all descriptive counts.
- **Categorical levels with <100 observations or zero events are pooled to
  `OTHER`** by a pre-specified rule before estimation. This is the standard
  fixed-effects treatment of no-variation groups; without it the optimiser
  diverges and **no** coefficient in the model is reportable. Affected: SIC
  sections B (43 firms, 0 events) and O (189, 0), postcode area TD (28, 0).
- **Non-convergence is never reported as a result.** An earlier lbfgs
  specification returned "NOT CONVERGED" with erratic band-G odds ratios
  (0.81 → 3.35 across thresholds); those numbers were discarded, the separation
  diagnosed, and the models refitted by IRLS with convergence asserted. `fit_logit`
  withholds coefficients from any model that does not converge.
- **Energy intensity is a section-level regressor** and is therefore collinear
  with SIC section fixed effects. An earlier specification including both
  returned z = 0.00, CI [0, ∞]. Diagnosed and removed: the main effect is
  estimated without section FE (M5), and the interactions with section FE (M6).
- **England & Wales only.** The register used is the England & Wales
  non-domestic EPC register; Scotland and Northern Ireland maintain separate
  registers, not retrieved.

---

## 8. Registration blockers requiring the user

| Item | Status |
|---|---|
| EPC bulk register (GOV.UK One Login) | **RESOLVED** — data delivered locally 2026-07-02 and parsed in full (1,302,387 certificates). The protocol's standing blocker for UK-1 is closed. |
| Monthly CH Basic snapshot capture | **OPEN — needs a decision now.** See §1. Historic snapshots do not exist and cannot be backfilled; the survival design stays unidentified until a panel accumulates. |
| VOA non-domestic rating list retrieval | **OPEN — scope decision.** Open data, no registration. Highest-value single addition (§3). |
| Gazette back-pull to ~2015 | **OPEN — scope decision.** No registration; 3–6 overnight fair-use windows (§4). |
