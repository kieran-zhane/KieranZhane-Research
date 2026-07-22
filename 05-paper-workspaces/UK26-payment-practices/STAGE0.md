# UK-26 (CR-6) Stage-0 gate

Verdict: PASS. The design exists in the data.

Run 2026-07-20; verified by full re-run 2026-07-21; independently re-verified
2026-07-22 (O4.8 gate agent). The 2026-07-22 verification recomputed the raw file's
sha256 against data/raw/DATA-MANIFEST.md (14edbbde27f0dbb8216250ae057614c2e878368542
cb9c1ca4f8ff2b411eabf9, 98,940,224 bytes: exact match) and re-ran code/00_stage0.py
end to end on the shared venv, reproducing results/stage0.json byte for byte. Two
prose claims that the original script asserted but did not compute were converted
into executed checks and are now in the JSON (the nil-return accounting in S0-2 and
the register-status scale corroboration in S0-4); both confirmed the prose. Every
number below is printed by the script from the real data.

## What was checked and what the data said

S0-1 Existence and coverage. The full PPR export downloads anonymously (98.9 MB) and
loads in pandas: 111,286 reports from 10,149 distinct reporters, period ends 2017 to
2026 with a stable ~13,000-13,800 reports per year from 2018 through 2025. Median 13
reports per firm; 98.8% of reporting periods are 150-220 days, confirming the
half-yearly cadence. The panel is an order of magnitude larger than the proposal's
estimate (~10-15k reporter-half-years): the actual panel is ~111k report-periods.
Three policy regimes are flagged in the export (Regime-1: 99,727; Regime-2: 7,335;
Regime-3: 4,224), so the 2024-25 amendments are themselves observable.

S0-2 Signal fields. Average time to pay, the three payment-speed bands, and the share
paid outside agreed terms are 91.7-91.8% non-null; the three bands sum to 98-102 in
91.6% of reports. Shortest standard payment period 91.8% populated; longest 61.7%
(optional under Regime-1). The non-null gap is a reporting state, not missingness,
and this is now computed rather than asserted: 9,223 reports (8.29%) carry no average
time to pay, and 9,223 of 9,223 (100.0%) are flagged "Payments made in reporting
period = false", the nil return. Not one null is unexplained. A further 8,143 reports
carry the false flag but still report a value, so nil-return status and value
presence are separately observable and the state must be modelled explicitly.

S0-3 Join key. Company numbers are 100.0% well-formed 8-character CH identifiers.
Prefixed forms are present at report level (SC 5,531 reports; OC 3,632; NI 1,243;
plus SO, BR, R0, ZC and LP), so Scottish companies, LLPs and Northern Irish entities
are all in scope rather than silently dropped by the join. 94.8% of
reporters (9,617/10,149) match the 2026-07-01 register snapshot. The shortfall is not
join failure: the snapshot carries only live and not-yet-dissolved companies (no
dissolved status appears in it), so absence is dissolution, which is the outcome
margin.

S0-4 Outcome linkage. Against the bounded on-disk Gazette sample (winding-up orders
and administrations 2022-2024, CVLs 2023 only), 69 reporters have a subsequent
insolvency event (55 administrations, 9 CVLs, 5 winding-up orders), a 0.68% minority
class in the narrow window, event dates 2022-02-02 to 2024-11-19. Administrations
dominating is what large-company failure should look like.

How much outcome mass that bounded window is missing is now quantified. On the
2026-07-01 register, 237 reporters sit in an insolvency-adjacent status (155
Liquidation, 73 In Administration, 6 In Administration/Administrative Receiver, 3
Voluntary Arrangement) and a further 532 are absent, that is dissolved. Read strictly
as scale corroboration and never as labels (the programme's dissolved-firm constraint
forbids survival labels from register presence), this says the 69 events are a small
fraction of the outcome mass the full 2017-2026 Gazette pull will carry. The design
is already viable at 69 and the class-conditional machinery (UK-M1) is built for this
imbalance.

S0-5 Event-time paths. All 69 failed reporters have at least one pre-event report;
median 6 pre-event reports; 64/69 have two or more and 54/69 have four or more. The
within-firm event-time design therefore exists. Raw peek, no modelling: median
last-pre-event average days-to-pay is 40.5 for failed reporters against a panel
median of 33.

S0-6 Non-filing signal. 38/69 failed reporters (55.1%) filed nothing in the 12 months
before their event despite the half-yearly duty; median gap from last filing to event
15.1 months (p25 4.8, p75 33.5). RQ3's non-report-as-signal margin is not merely
observable, it is the modal pre-failure behaviour, which also means the
last-observed-report design must treat staleness as information, not missingness.

S0-7 Dissolved-firm constraint (the proposal's named binding check). Three legs, all
demonstrated. (a) 20/69 failed reporters are already dissolved (absent from the
2026-07 register) yet their full PPR history remains in the export: the disclosure
record persists through dissolution. (b) 49,017 firms whose iXBRL accounts sit in the
on-disk September-2023 monthly product are no longer on the 2026-07 register, so
archived CH monthly accounts products retain the filings of firms that later dissolve
and pre-failure covariates are retrievable without any register-survival dependence;
471 Gazette-event firms have an iXBRL filing in that single month. (c) The motivating
autopsies are in the data: six ISG entities (13 reports each for ISG Construction, ISG
Retail, ISG Interior Services Group UK and ISG Fit Out, last period end 2024-06-30,
administration 2024-09) and Buckingham Group Contracting (11 reports, last period end
2023-06-30). Carillion is absent by construction and the manuscript must say so: it
collapsed in January 2018, before its first report under the regime fell due.
Carillion motivates the regime; ISG and Buckingham motivate the paper.

S0-8 Bunching substrate. Standard-terms fields show heavy round-number mass (54.0% of
shortest-terms and 81.7% of longest-terms values at 30/45/60/90/120, with modes at 30
and 60 respectively), while average days-to-pay is granular (5.9% round mass, smooth
mode around 28-33). RQ3's bunching and terms-redefinition tests have exactly the
substrate they need: discrete policy-salient terms against near-continuous realised
behaviour.

## Honest caveats carried to G1

- The 69-event count is a lower bound from a deliberately bounded Gazette sample. The
  first G1 action is the full 2017-2026 pull for all four event types. If the
  full-window count lands under ~150, RQ1's survival analysis thins toward MARGINAL
  and the MDE discipline binds. The 237-plus-532 register figures above are the
  reason to expect it will not.
- Only 1 of the 69 failed reporters appears in the two on-disk monthly accounts
  products (Sep-2023: 1, May-2026: 0). This is the expected rate for 2 of roughly 110
  monthly products, not a defect, but the iXBRL covariate arm is not yet demonstrated
  at scale: it rests on leg (b) above rather than on a direct hit rate. Selective
  historic month pulls keyed to failed reporters' filing dates are the G1 task.
- The in-scope population for RQ3 compliance gaps needs full-population size proxies;
  net assets and equity tagging covers 99% of filings (shared infrastructure
  finding), but turnover and employee thresholds are only partially tagged, so the
  compliance denominator must be scoped carefully at G2.
- One period-end typo (year 3025) is documented in the manifest and bounded out of
  the coverage tabulation; nil returns (8.3%) must be modelled as a distinct state.

No user-side unblock is required for this candidate. All sources are open and
anonymous; no registration wall was encountered or crossed.
