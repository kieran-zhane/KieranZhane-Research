# UK-26 (CR-6) Stage-0 gate — run 2026-07-20

Verdict: PASS. The design exists in the data. Every named check ran against the real
downloaded export (111,286 reports) and the on-disk Gazette/register/accounts
artefacts; machine-readable numbers in stage0.json; script code/00_stage0.py.

## What was checked and what the data said

S0-1 Existence and coverage. The full PPR export downloads anonymously (98.9 MB) and
loads in pandas: 111,286 reports from 10,149 distinct reporters, period ends 2017 to
2026 with a stable ~13,000-13,800 reports per year from 2018 through 2025. Median 13
reports per firm; 98.8% of reporting periods are 150-220 days, confirming the
half-yearly cadence. The panel is an order of magnitude larger than the proposal's
estimate (~10-15k reporter-half-years): the actual panel is ~111k report-periods.
Three policy regimes are flagged in the export (Regime-2/3 = the 2024-25 amendments),
so the regime change is itself observable.

S0-2 Signal fields. Average time to pay, the three payment-speed bands, and the share
paid outside agreed terms are 91.7-91.8% non-null; the three bands sum to 98-102 in
91.6% of reports. The ~8.3% gap is nil returns (no qualifying payments in period),
flagged by a dedicated column, not missingness. Shortest standard payment period
91.8% populated; longest 61.7% (optional under Regime-1).

S0-3 Join key. Company numbers are 100.0% well-formed 8-character CH identifiers
(including SC/OC/NI prefixed forms, so Scottish companies and LLPs are present).
94.8% of reporters (9,617/10,149) match the 2026-07-01 register snapshot; the
shortfall is dissolved reporters, which is the outcome margin, not join failure.

S0-4 Outcome linkage. Against the bounded on-disk Gazette sample (winding-up orders
and administrations 2022-2024, CVLs 2023 only), 69 reporters have a subsequent
insolvency event (55 administrations, 9 CVLs, 5 winding-up orders), a 0.68% minority
class in the narrow window. Administrations dominating is exactly what large-company
failure should look like. The on-disk window covers roughly a third of the panel's
exposure years for two event types and one year for CVLs, so the full 2017-2026
Gazette pull (G1, night-window, fair-use compliant) should multiply the event count
severalfold; the design is already viable at 69 and the class-conditional machinery
(UK-M1) is built for exactly this imbalance.

S0-5 Event-time paths. All 69 failed reporters have at least one pre-event report;
median 6 pre-event reports; 54/69 have four or more. The within-firm event-time
design (payment metrics into failure) therefore exists. Raw peek, no modelling:
median last-pre-event average days-to-pay is 40 for failed reporters against a panel
median of 33.

S0-6 Non-filing signal. 38/69 failed reporters (55.1%) filed nothing in the 12
months before their event despite the half-yearly duty; median gap from last filing
to event 15.1 months. RQ3's non-report-as-signal margin is not just observable, it
is the modal pre-failure behaviour, which also means the last-observed-report design
must treat staleness as information, not missingness.

S0-7 Dissolved-firm constraint (the proposal's named binding check). Three legs, all
demonstrated. (a) 20/69 failed reporters are already dissolved (absent from the
2026-07 register) yet their full PPR history remains in the export: the disclosure
record persists through dissolution. (b) 49,017 firms whose iXBRL accounts sit in
the on-disk September-2023 monthly product are no longer on the 2026-07 register:
archived CH monthly accounts products retain the filings of firms that later
dissolve, so pre-failure covariates are retrievable without any register-survival
dependence (full historic-product coverage is a G1 download task, costed in the
shared SCALE-PLAN; the two months on disk mechanically contain only 1 of the 69
failed reporters, which is the expected rate for 2 of ~110 monthly products, not a
defect). (c) The motivating autopsies are in the data: six ISG entities (13 reports
each for the main trio, last period end 2024-06-30, administration 2024-09) and
Buckingham Group Contracting (11 reports, last period end 2023-06-30). Carillion is
absent by construction and the manuscript must say so: it collapsed in January 2018
before its first report under the regime fell due. Carillion motivates the regime;
ISG and Buckingham motivate the paper.

S0-8 Bunching substrate. Standard-terms fields show heavy round-number mass (54.0%
of shortest-terms and 81.7% of longest-terms values at 30/45/60/90/120), while
average days-to-pay is granular (5.9% round mass, smooth mode around 28-33): the
RQ3 bunching and terms-redefinition tests have exactly the substrate they need
(discrete policy-salient terms, near-continuous realised behaviour).

## Honest caveats carried to G1

- The 69-event count is a lower bound from a deliberately bounded Gazette sample;
  the first G1 action is the full 2017-2026 pull for all four event types (plus
  meetings-of-creditors codes if wanted). If the full-window count lands under ~150,
  RQ1's survival analysis thins toward MARGINAL and the MDE discipline binds.
- Pre-failure iXBRL covariates need the historic monthly accounts products (bulk,
  free, ~2 GB-scale per month zipped; selective month pulls keyed to failed
  reporters' filing dates keep this inside the cap).
- The in-scope population for RQ3 compliance gaps (threshold tests from accounts)
  needs full-population size proxies; net_assets/equity tagging covers 99% of
  filings (shared infrastructure finding), but turnover/employee thresholds are
  partially tagged; scope the compliance denominator carefully at G2.
- One period-end typo (year 3025) and filer-side tagging quirks are documented in
  the manifest; nil returns (8.3%) must be modelled as a distinct state.

No user-side unblock is required for this candidate. All sources are open and
anonymous.
