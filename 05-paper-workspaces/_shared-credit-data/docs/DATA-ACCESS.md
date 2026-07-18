# Data-access gate — methods trio (UK-M1 / UK-M2 / UK-M3)

**Role of this document.** Feasibility gate, not a build plan. It records, per paper,
what public credit-risk data can *actually* be obtained today, what is walled behind
free registration, and whether each paper can make real methodological progress now.
Programme rule applied ruthlessly: *never build a pipeline on a data foundation you
have not confirmed you can obtain.*

**Dates.** Commissioned 2026-07-17; access verified and downloads performed 2026-07-18
(all URLs/terms checked against the live 2025–2026 pages that day). Convert nothing to
"today" — these are absolute.

---

## 0. TL;DR verdict

| Paper | Ideal base | Obtainable NOW (no login) | Can start now? | Blocker to remove |
|---|---|---|---|---|
| **UK-M1** conformal PD under regime shift | GSE loan-level panel 1999–2025 (Freddie/Fannie) | UCI German (1k), UCI Taiwan (30k) | **Yes — prototype only** | User registers with **Freddie Clarity** (and/or Fannie Data Dynamics) for the real empirical base |
| **UK-M2** CreditShift regime benchmark | GSE panel spanning GFC + COVID + 2022–24 rate shock | **Nothing adequate** | **No** | User registers with **Freddie Clarity** AND Fannie Data Dynamics — *and* the benchmark must ship as build-scripts, not data (see §2.3) |
| **UK-M3** regulator-aligned XAI battery | GSE / HMDA / FICO-HELOC | UCI German, UCI Taiwan; HMDA (no login) | **Yes — prototype/methods now** | For the *credit-performance* arm, user registers with Freddie Clarity / Fannie Data Dynamics |

One-line summary: **M1 and M3 can begin their machinery now on the two UCI sets; M2
cannot begin at all without a registered GSE download.** None of the three has a
publishable Q1 *empirical* base from no-registration data alone.

---

## 1. The three papers' data requirement (one paragraph each)

- **UK-M1 — Conformal prediction for credit risk under regime shift (= #3).** Needs a
  *dated loan-level panel* whose covariate distribution and default rate move across
  macro regimes, so that exchangeability can be *broken on purpose* and coverage tested
  across the GFC, COVID/forbearance, and 2022–24 rate-shock windows. The design is
  time-split conformal + weighted/adaptive CP + conformalised discrete-time survival
  (lifetime-PD bands, IFRS 9 framing). Intended base: Freddie/Fannie 1999–2025. A
  group-conditional-coverage (fairness) arm wants borrower-group labels — HMDA-linked.

- **UK-M2 — CreditShift regime benchmark (= #12).** Needs a *single large panel that
  literally spans three distinct crises* so that fixed, versioned, regime-based
  train/test splits can be curated and a baseline zoo scored for discrimination,
  calibration **and** conformal coverage decay across regime boundaries. This is the one
  paper whose contribution *is* the temporal span. Only the GSE files have it. The
  deliverable is meant to be redistributable "as code + build scripts respecting licence
  terms" — which turns out to be a live licence constraint, not a formality (§2.3).

- **UK-M3 — Regulator-aligned XAI battery (= #17).** Needs a trained model zoo
  (scorecards → GBMs → neural) on real credit data plus *retraining / temporal-shift*
  runs, to score explanations against supervisory criteria (stability under
  resampling/retraining, cross-method disagreement on adverse-action reasons, recourse
  validity over time, monotonicity vs. economic priors). It reuses M2's splits for the
  temporal arm. Base: GSE / HMDA / FICO-HELOC. The battery itself is data-light; its
  *credibility* is not — a Q1 result wants a real, sizeable credit dataset.

---

## 2. The registration walls (shared blocker for the GSE base)

Both GSE loan-level products are free but **account-gated**. Neither offers an anonymous
bulk download. Nothing was, or could be, downloaded here without an account; per the
programme's rules, account creation is a **user-side action** and is documented, not
performed.

### 2.1 Freddie Mac — Single-Family Loan-Level Dataset (SFLLD) — via *Clarity Data Intelligence*

- **Landing / docs:** https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset
- **Download portal (current):** https://claritydownload.fmapps.freddiemac.com/CRT/ (SFLLD
  page: `#/sflld`). Download moved to Clarity; the legacy `freddiemac.embs.com/FLoan/`
  portal is superseded.
- **Steps the user must take:**
  1. Go to the SFLLD landing page → "Access the data" → Clarity Data Intelligence.
  2. **Register a Clarity account** (name, email, org, purpose) and verify email.
  3. Sign in; **accept the Terms of Use** on first access.
  4. Download options: **full dataset**, **Standard dataset by origination year**,
     **Non-Standard dataset**, **sample files**, and the RPL mapping file. Even the
     *sample* sits behind the same sign-in — there is no no-login subset.
- **Coverage:** loans originated **1 Jan 1999 → 30 Sep 2025**, ~55M mortgages, monthly
  performance to property disposition (spans GFC, COVID+forbearance, 2022–24 rate shock —
  exactly M1/M2's requirement). Files are large; quarterly cadence.
- **Licence (verified from the Jan-2026 FAQ / Terms of Use):**
  - Academic/research use **is** permitted, and you may publish results and "Derived
    Products" — *but* only "solely for noncommercial purposes and further provided that
    the same does not include and cannot be used to derive or recreate any part of the
    Single-Family Loan-Level Dataset."
  - Redistribution of the data is prohibited: users "agree not to repackage, modify,
    distribute, or resell the data in any format without first entering into a licensing
    and distribution agreement with Freddie Mac."
- **Support:** clarity@freddiemac.com (download), SF_Loan_Level_Data_Inquiry@freddiemac.com (data).

### 2.2 Fannie Mae — Single-Family Loan Performance Data — via *Data Dynamics*

- **Landing:** https://capitalmarkets.fanniemae.com/credit-risk-transfer/single-family-credit-risk-transfer/fannie-mae-single-family-loan-performance-data
- **Tool:** Data Dynamics — https://capitalmarkets.fanniemae.com/tools-applications/data-dynamics
  (also https://www.fanniemae.com/data-dynamics)
- **Steps the user must take:**
  1. Open Data Dynamics → **Register** (create a unique username/password).
  2. **Accept the Terms and Conditions.**
  3. Use the one-click download to pull the **entire Single-Family Loan Acquisition file**
     and the **entire Performance file**; per-acquisition-quarter primary files are in
     **CSV**. Quarterly update cadence.
- **Coverage:** acquisitions ~**2000 Q1 → present**, static origination + dynamic monthly
  performance through liquidation/REO (again spans all three crises). Complementary to
  Freddie; the two are the standard cross-check pair.
- **Licence:** Terms & Conditions **prohibit distributing the data to third parties
  without Fannie Mae's express written consent** (same practical constraint as Freddie:
  build on it, don't redistribute it).
- **Note:** access could not be re-fetched programmatically here (the capital-markets host
  returns HTTP 403 to non-browser clients); the registration/terms facts above are from
  Fannie Mae's own dataset page and FAQ. A user in a browser reaches it normally.

### 2.3 Licence landmine specific to UK-M2 (read before building the benchmark)

CreditShift's plan is to publish *fixed, versioned regime splits* so results are
comparable across the field. The Freddie Terms permit publishing "Derived Products" **but
forbid anything that "cannot be used to derive or recreate any part of the … Dataset."** A
materialised split file (a list of loan IDs → train/test) arguably *does* let a third
party recreate a partition of the dataset, so publishing raw ID lists is legally grey.

**Compliant design (the only one that clears the wall):** ship the benchmark as
**deterministic, rule-based build scripts** — a partitioning *function* (e.g. split by
origination quarter into GFC/COVID/rate-shock regimes; assign folds by a fixed hash of the
loan identifier) plus the baseline zoo and metric suite — that **each user runs against
their own registered Freddie/Fannie download.** No raw GSE rows, and no reconstructable
ID→split table, ever leave the user's machine. This is achievable and is what "respecting
licence terms" in the proposal must mean; but note the consequence: **every downstream
user of CreditShift must independently register with the GSEs.** The benchmark lowers
*re-engineering* cost, not *access* cost.

---

## 3. No-registration datasets — what was actually obtained

Downloaded 2026-07-18, no account/login/CAPTCHA, into `../data/raw/` (full provenance,
bytes, sha256, row/col counts in `../data/raw/MANIFEST.md`; fetched by
`../code/01_download.py`, which regenerates the manifest and re-verifies pandas loads).

| Dataset | Files | Shape | Licence | Fit |
|---|---|---|---|---|
| **UCI Statlog — German Credit** (dataset 144; Hofmann 1994) | `german.data` (categorical), `german.data-numeric`, `german.doc`, `statlog_german_credit_data.zip` | 1,000 × 20 features; 700 good / 300 bad; asymmetric 5:1 cost matrix | CC BY 4.0 — free redistribution w/ attribution | Tiny, **undated**, static. Prototype only. |
| **UCI — Default of Credit Card Clients (Taiwan)** (dataset 350; Yeh & Lien 2009) | `default_of_credit_card_clients.xls`, `default_of_credit_card_clients.zip` | 30,000 × 23 features; default rate 22.12% (6,636/30,000) | CC BY 4.0 — free redistribution w/ attribution | Single 6-month window (Apr–Sep 2005). Prototype only. |

**Adjacent, also no-registration, but *not* a default dataset — documented, not downloaded:**

- **HMDA (Home Mortgage Disclosure Act) — CFPB/FFIEC.** Fully public, **no login**. Bulk
  "combined" and per-institution modified-LAR files at
  https://ffiec.cfpb.gov/data-publication/modified-lar ; interactive browser at
  https://ffiec.cfpb.gov/data-browser/ ; historic at
  https://www.consumerfinance.gov/data-research/hmda/historic-data/ . **Carries borrower
  race/ethnicity/sex, pricing, approve/deny, tract** — the exact group labels M1's
  fairness arm and M3 want. **But HMDA has no loan-performance / default outcome**, so it
  cannot supply PD labels; it complements, and does not substitute for, GSE data. Not
  bulk-downloaded here (multi-GB, and not needed until the fairness/XAI arm is live).
- **FICO HELOC / "Explainable ML Challenge" dataset** (named as an M3 base): distributed
  via FICO's Community and gated behind a **registration + data-agreement click-through**
  — treat as a user-side registration step, same class as the GSEs, not a free download.

**Deliberately excluded** (per the portfolio's "do not resurrect" list and access reality):
LendingClub (frozen ~2020; referee-hostile), Give-Me-Some-Credit / Home-Credit (Kaggle
account required), any ToS-grey scrape.

---

## 4. Per-paper access verdict

### UK-M1 — Conformal prediction under regime shift

- **(a) Ideal:** Freddie/Fannie loan-level panel 1999–2025, time-split across three
  regimes; HMDA linkage for the group-conditional-coverage arm.
- **(b) No-registration now:** UCI German (1k) and UCI Taiwan (30k) — enough to *build and
  unit-test* the full CP stack (split/weighted/adaptive conformal, conformalised survival,
  coverage/set-size/efficiency metrics) and to demonstrate a *synthetic* covariate/label
  shift (e.g. temporal-order or feature-quantile shifts on Taiwan). HMDA obtainable without
  login for the fairness machinery (group-conditional coverage), minus default labels.
- **(c) User must register:** **Freddie Clarity** (§2.1) — the one action that unblocks the
  real regime-shift evidence; **Fannie Data Dynamics** (§2.2) as the cross-check. Both are
  free-registration, browser-only, and directly analogous to the EPC / UK Data Service
  registrations the programme has already cleared.
- **(d) Verdict: CAN START NOW — as prototyping.** The *method* (the paper's actual
  contribution) can be fully implemented and validated on obtainable data immediately.
  The *headline empirical claim* ("coverage fails at the GFC/COVID/rate-shock boundaries")
  is **blocked until a GSE download exists** — a static single-period UCI set has no real
  regime boundary to break coverage at. **Recommended primary dataset: Freddie Mac SFLLD;
  bridge on UCI Taiwan.**

### UK-M2 — CreditShift regime benchmark

- **(a) Ideal:** one GSE panel spanning GFC + COVID/forbearance + 2022–24 rate shock, with
  fixed versioned regime splits and a scored baseline zoo.
- **(b) No-registration now:** **none adequate.** German Credit is undated (no temporal
  axis at all); Taiwan is a single Apr–Sep 2005 cross-section. Neither contains *two*
  regimes, let alone three. No no-registration credit dataset has the multi-crisis span
  this paper is *defined by*. Stated plainly: the obtainable data cannot even prototype the
  benchmark's core object (a cross-regime split), only unrelated scaffolding.
- **(c) User must register:** **Freddie Clarity** *and* **Fannie Data Dynamics** (§2.1–2.2).
  Additionally, the benchmark must be engineered as **rule-based build scripts, not
  redistributed data or ID lists** (§2.3), so it stays inside both GSEs' Terms.
- **(d) Verdict: BLOCKED.** This paper cannot begin its substantive work until the user has
  registered and pulled at least the Freddie SFLLD (Fannie strongly recommended for the
  two-GSE robustness the benchmark should have). No honest prototype is possible on
  no-registration data. **Recommended primary dataset: Freddie Mac SFLLD (Standard, by
  origination year) + Fannie Mae SF Loan Performance.**

### UK-M3 — Regulator-aligned XAI battery

- **(a) Ideal:** model zoo on GSE / HMDA / FICO-HELOC with retraining + temporal-shift runs.
- **(b) No-registration now:** UCI German and UCI Taiwan support the *entire battery
  mechanically* — train scorecard→GBM→neural zoo, compute cross-method disagreement on
  adverse-action reasons, stability under resampling, monotonicity checks, and recourse
  validity. HMDA (no login) adds the protected-group axis the FCA/PRA + EBA/ECB framing
  wants. The *temporal-shift* sub-battery (recourse validity "over time") needs a dated
  panel and inherits M2's blocker.
- **(c) User must register:** **Freddie Clarity / Fannie Data Dynamics** for the
  credit-performance and temporal-shift arms; **FICO Community** click-through if the
  HELOC set is used. HMDA needs nothing.
- **(d) Verdict: CAN START NOW — methods + most of the battery.** M3 is the most
  self-sufficient of the three on obtainable data: the audit protocol, the disagreement
  and stability tests, and the recourse-robustness harness are all buildable and
  demonstrable on UCI German/Taiwan (+ HMDA for fairness), which is a *legitimate*
  methods-paper contribution. Only the temporal-retraining arm and a genuinely large
  credit base are gated. **Recommended primary dataset for the demo: UCI Taiwan (30k, has
  the payment-history structure adverse-action reasons need) + HMDA for groups; escalate
  to GSE once registered.**

---

## 5. Adequacy — the honest bottom line

- The two UCI sets are the correct scaffold for **M1** and **M3** machinery and let real
  code ship this week. They are **not** a Q1 *empirical* base on their own: German Credit
  (n=1,000, undated, 1990s) and Taiwan (n=30,000, single 2005 window) are the exact "stale
  small UCI set" referees now reject as a standalone contribution. Use them to prove the
  method; publish the empirics on GSE data.
- **M2 has no path without a GSE registration** — its contribution is the temporal span,
  which no free-download dataset possesses.
- The single highest-leverage user action for all three is **registering a Freddie Mac
  Clarity account and pulling the SFLLD Standard files by origination year** (add Fannie
  Data Dynamics for the cross-GSE robustness M2/M1 should carry). These are free,
  browser-only, same class of wall as the EPC/UK-Data-Service registrations already
  cleared — not a data-*existence* problem (unlike UK-1b/UK-5), just an access step.

---

*Files retrieved: `../data/raw/` (see `MANIFEST.md`). Fetcher: `../code/01_download.py`.*
