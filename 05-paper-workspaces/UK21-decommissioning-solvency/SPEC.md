# UK-21. Who Pays to Clean Up the North Sea? Decommissioning Provisions, Operator Solvency, and the Contingent Public Liability

Candidate code SUS-2 (NEXT-WAVE-SUSTAINABILITY.md). Pillar: sustainability, just transition and financial stability. Sector: UKCS oil and gas decommissioning. Tier 1-2, identification risk moderate. Status: G0 scaffold opened 2026-07-20; Stage-0 run 2026-07-21, verdict MARGINAL (the make-or-break NSTA-to-Companies-House join is a 100 per cent pass and the liability side is solid; the solvency panel is thin on disk at about 2 per cent operator coverage and the RQ3 default-event outcome has no events in the current window, both open-data volume tasks named in STAGE0.md).

Target ladder: Energy Policy, then Journal of Financial Stability, then Energy Economics. A just-transition regional framing could reach Global Environmental Change.

## The gap

The UK faces a 44.5bn pound (NSTA 2025 update, 2024 prices) UKCS decommissioning bill. HMRC estimates the exchequer bears a large share through decommissioning tax relief (10.8bn pounds remaining from 2024 onwards per the December 2024 NSTA exchequer-cost publication; roughly 24bn pounds on the older lifetime basis cited in the proposal), plus the residual cost of any operator that cannot pay: 19 default-triggered Treasury payments (about 347m pounds) had been made by 2023-24. There is no legal requirement to pre-fund; operators merely recognise a provision under IAS 37 or FRS 102 in their statutory accounts. As majors sell mature assets to thinly capitalised late-life independents, a solvency-timing mismatch opens: the liability crystallises exactly when the cash flow that funds it is exhausted. The financial-stability and just-transition dimensions are covered only in grey literature (Carbon Tracker, IEEFA, the Public Accounts Committee). There is no peer-reviewed paper that links operator-level decommissioning provisions and balance-sheet capacity to each operator's share of physical UKCS liability, quantifies the contingent public exposure, and predicts which operators are the credit weak points.

## Research questions

- RQ1: Across UKCS operators, how well does each operator's recognised decommissioning provision and balance-sheet liquidity cover its share of asset-level decommissioning obligation, and where are the largest coverage gaps concentrated (by operator type, asset age, ownership vintage)?
- RQ2: Did the transfer of late-life assets from majors to independents systematically move liabilities onto weaker balance sheets (an event study around large asset-package transactions)?
- RQ3: What operator-level distress indicators (provision growth versus cash generation, going-concern language, gearing) predict the default events that trigger the public backstop, and what is the implied distribution of contingent taxpayer exposure?

## Lead datasets (all open; verified in the scan of 2026-07-20 and re-verified on disk)

- NSTA Open Data (opendata-nstauthority.hub.arcgis.com, harvested to data.gov.uk): offshore fields with current operator, licensees and equity shares; licences; licence sub-areas with equity holdings (organisation strings embed Companies House numbers); wellbores (top holes) with responsible operator; surface infrastructure points, in place and removed. CSV downloads, no registration.
- NSTA field partners report: field-by-field equity-share history with operator flags and start and end dates (the asset-transfer record RQ2 needs).
- NSTA UKCS Decommissioning Cost and Performance Update 2025 and Estimates of the Remaining Exchequer Cost of Decommissioning (December 2024): open PDFs, the aggregate cost envelope and exchequer share.
- Companies House: basic company data product (register snapshot on disk, 5.73m companies) and accounts monthly data products (iXBRL statutory accounts, on disk for September 2023, March 2024 and May 2026); both open bulk downloads, no registration. The shared infrastructure iXBRL parser and the linked Gazette insolvency-event file (2022-2024 sample) are reused.

## Nearest works and the delta

1. Carbon Tracker, Overlooked (decommissioning liabilities as a financial stability risk): grey literature, no operator-level solvency linkage. UK-21 supplies the peer-reviewed, data-linked version.
2. UK Public Accounts Committee, public cost of decommissioning oil and gas infrastructure: a policy audit of aggregate exchequer cost. UK-21 disaggregates to operator-level coverage and predicts the default weak points.
3. IEEFA offshore-decommissioning financial-assurance work (Australia-focused): different jurisdiction, no UK operator-accounts join. UK-21 is UK-native, built on the Companies House and NSTA linkage.

The delta is the conjunction: operator-level physical-liability allocation from the NSTA registers, joined to statutory-accounts provisions and balance-sheet capacity, with a bounded reconstruction of the contingent public exposure and a distress-prediction arm on real default events.

## Identification honesty (the section 3a discipline)

Provisions are self-reported estimates and asset-level cost is confidential in the security deeds, so the contribution is a bounded public reconstruction with explicit uncertainty, not a precise per-operator number, stated as such up front. Physical liability is allocated by observable proxies (equity shares times field or well or infrastructure counts, cost-weighted by the NSTA aggregate envelope), with sensitivity bands across allocation rules. The RQ2 event study is associational around transaction dates; the RQ3 distress model is evaluated class-conditionally on rare events with an MDE statement if the result is null.

## Guardrails

- Measurement first: the headline object is the coverage-gap distribution, not a causal claim.
- Public data only; no account creation; registration walls documented as user-side blockers.
- Every number from a deterministic, seeded Python pipeline; RESULTS.md is the single source of truth; independent QA audit before manuscript numbers.
- Class-conditional metrics on rare events (operator defaults are rare; report per-class, never accuracy); MDE reporting for nulls.
- No redistribution of raw bulk files; recipes and manifests instead.
- House style: 0 em dashes, British spelling, no bold or italic emphasis, verified references, three-referee red team before submission.

## Stage gates

- G0 scaffold: this file.
- G1 data-real: lead datasets on disk, loadable, manifest written; Stage-0 identification checks pass on the real files (see STAGE0.md).
- G2 results-real: pipeline plus QA audit; the abstract-carrying statistic (the aggregate coverage gap and its concentration) named and attacked first.
- G3 draft: references verified, nearest-neighbour delta restated against the literature as of the draft date.
- G4 .docx via the shared converter.
- G5 red team, three referees, revisions.

## Stage-0 identification checks (named, run against the real downloaded data)

1. Liability-side existence: the NSTA field register loads; count fields by status (producing, ceased, post-COP); share of fields with a named current operator and licensee equity; equity shares sum to approximately 100 per field.
2. Physical-allocation units: wellbores with a named responsible operator and surface infrastructure points (in place and removed) are countable per operator, so an operator share of physical liability is constructible.
3. The join (make or break): NSTA licensee and operator organisations resolve to Companies House company numbers (embedded numbers in the sub-area equity file; normalised-name bridge for the field file), with a high match rate into the register snapshot.
4. Solvency-side observability: matched operators appear in the open iXBRL accounts products on disk, and their filings expose provisions concepts (IAS 37 or FRS 102 tags) that the parser can read.
5. Event side: countable operator distress events (register status Liquidation or In Administration, Gazette insolvency notices among matched operators), so RQ3 has a real outcome variable.

Verdict rules: PASS if all five hold in countable quantity; MARGINAL if the design exists but a side is thin (say which); BLOCKED if a user-side unblock is required (name it); FAIL if the join or the provisions observability does not exist.
