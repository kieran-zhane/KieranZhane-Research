# UK25 -- Credit Risk Without a Market: Predicting Local-Authority Financial Failure from the Public Record

Candidate code CR-5 (next-wave credit scan, 2026-07-20)
Pillar P2 (credit risk, data science) . Sector: sovereign-adjacent / sub-sovereign public credit
Tier 2 . Identification risk: moderate-high (small terminal-event count, designed around)
Status: G1 (Stage-0 gate run 2026-07-21; verdict MARGINAL)

Working title: "Section 114: Municipal Distress Without Default -- An Early-Warning Model from England's Open Local-Government Accounts"

Target ladder: Journal of Financial Stability, then Journal of Banking and Finance, then EJOR (early-warning methods variant). Public-economics fallback: Fiscal Studies.

## The gap

England has produced a steady sequence of local-authority quasi-defaults: section 114 notices (Northamptonshire 2018, Croydon, Slough, Thurrock, Woking, Birmingham, Nottingham, among others), plus a much larger treated-but-uncounted margin of authorities on Exceptional Financial Support (EFS) since 2020-21. The credit-risk literature has essentially ignored it. United States municipal-distress prediction exists, but it is ratings-driven and market-driven; English authorities borrow from a government window (the Public Works Loan Board, PWLB) rather than from markets, so there is no spread to study. That absence of a market price is exactly why finance has looked away, and exactly why the early-warning question is open. Every input is public: audited (and, tellingly, unaudited) accounts, revenue and capital outturn returns, reserves, debt stock and terms, council-tax collection rates. The local-audit backlog of 2020 to 2025 (hundreds of delayed or disclaimed opinions) adds a second, self-referential question no one has posed: does losing audited information itself predict distress going unflagged until it is catastrophic.

## Research questions

RQ1. How predictable were s114 and EFS events from prior-year public financials (reserves depletion rate, debt-to-spending-power, commercial-income dependence, collection rates)? Report class-conditional performance honestly; events are rare, so marginal accuracy metrics would flatter.

RQ2. Does the composition of PWLB borrowing (drawdown acceleration, maturity shortening, rate mix, by named authority) carry early-warning signal beyond the annual accounts?

RQ3. Is audit delay or disclaimer an independent predictor of subsequent distress (information decay as a risk factor), and did distress concentrate where accounts had gone dark?

RQ4. What would a probability-of-default / expected-loss framing imply for the implicit central-government guarantee, the contingent-liability number that never appears in any budget document?

## Lead datasets (all open, no registration)

1. MHCLG local-authority revenue expenditure and financing, individual-authority revenue outturn (RS/RO returns), annual, every English authority. On disk: 15 vintages 2010-11 to 2024-25. Also capital outturn and receipts (to be added at G2 as needed).
2. Council-tax collection rates (annual MHCLG statistics, in-year collection and arrears stock by authority). On disk: 3 sampled years (2015-16, 2020-21, 2024-25); full series a G1 pull.
3. PWLB lending facility data (pwlb.gov.uk, Debt Management Office): monthly report by borrower (amount advanced, interest rate, term) and a loan-level year-end stock file. On disk: 6 monthly files (Jan to Jun 2026) plus the 2026 year-end stock (16,076 loans, advance dates 1946 to 2026).
4. Exceptional Financial Support lists (gov.uk collection): per-year named-authority support and capitalisation directions. On disk: 2024-25, 2025-26, 2026-27 pages plus the collection index.
5. Section 114 notices: the public record, individually dated. On disk: a Wikipedia compilation (secondary; a primary-source compilation from council records and the Local Government Chronicle is a G1 upgrade).
6. Audit-delay record (PSAA, NAO, FRC publications on outstanding and disclaimed opinions): assemble at G1. Not yet on disk.

Standard open joins available: ONS local-authority code lookup, English Indices of Multiple Deprivation.

## Nearest neighbours and delta

1. United States municipal fiscal-distress prediction (public-administration and some finance work on ratings and defaults). Delta: no market prices needed or available here; the English institutional design (s114 and EFS as the event ladder) is unstudied in finance.
2. United Kingdom public-administration and NAO or parliamentary work on local-authority financial sustainability (HCLG Committee reports; the CIPFA resilience index, whose methodology is public but whose index is proprietary). Delta: predictive modelling with credit-risk evaluation standards, PWLB behavioural signals, and the audit-information channel; a finance-journal treatment rather than a public-management-and-money one.
3. Arlingclose and Local Government Chronicle practitioner commentary on s114 causes. Delta: a quantified hazard, out-of-time validated.

Full G3 nearest-neighbour searches remain mandatory before any manuscript novelty claim.

## Method sketch

Panel of the roughly 317 principal English authorities crossed with 2010-11 to 2024-25. Discrete-time hazard on the ordered event ladder (EFS application, then capitalisation direction, then s114), which multiplies the effective event count relative to s114 alone (the small-N discipline that made UK-2's roughly 30 suppliers workable). Out-of-time validation (train pre-2022, test the 2023 to 2026 wave). PWLB behavioural features reconstructed from the loan-level stock advance dates and, where available, the monthly flow files. Audit-status covariates. Minimum-detectable-effect reporting for every null claim. The known trap to design around: reserves and outturn are reported by the entity at risk, so the design triangulates against PWLB (creditor-side, which the authority cannot restate) and council-tax collection rates (transaction-side).

## Guardrails (programme rules, inherited)

- Public data only. Direct open downloads. No account creation, no login, no wall or CAPTCHA bypass.
- Everything computed in the shared credit-data venv; no pip installs.
- Measurement-first framing: the paper's product is the calibrated early-warning hazard and the audit-information risk factor, not a fragile causal claim.
- Class-conditional evaluation on the rare terminal events (precision-recall and calibration on the minority class, never headline accuracy).
- Minimum-detectable-effect reported for any null.
- Local-government reorganisation handled explicitly via the ONS or E-code predecessor and successor crosswalk (Northamptonshire 2021; Cumbria, North Yorkshire, Somerset 2023, and others).
- Self-report bias mitigated by creditor-side and transaction-side triangulation.
- House style: no em dashes, British spelling, verified references, seeded and deterministic pipeline, RESULTS.md as the single source of truth, independent QA before any manuscript number.

## Stage gates

G0 scaffold (SPEC, workspace).
G1 data-real: lead datasets downloaded and loading in pandas; DATA-MANIFEST and MANIFEST written; Stage-0 identification checks run against real data with an honest verdict. (This gate: verdict MARGINAL; see STAGE0.md.)
G2 results-real: full ETL panel built; discrete-time hazard fitted; class-conditional and out-of-time evaluation; abstract-carrying statistic named and attacked first; independent QA audit.
G3 draft: references verified, nearest-neighbour delta restated after full search.
G4 .docx via the shared converter.
G5 red-teamed and revised.
