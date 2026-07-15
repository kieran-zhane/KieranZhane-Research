# UK-First Portfolio — Re-Prioritisation

**Prepared:** 15 July 2026 · Supersedes the sequencing in [RESEARCH-PROPOSALS.md](RESEARCH-PROPOSALS.md) (proposals themselves unchanged; this document re-orders the programme around UK-native work and adds one new UK proposal).

---

## 1. Why UK-first

1. **The data moat is strongest at home.** The UK has arguably the world's best *open* registers for this agenda: address-level EPCs (~29M), the only G7-scale open corporate accounts filing set (Companies House iXBRL, including private SMEs), postcode-sector lending data (UK Finance), open insolvency records (The Gazette, Insolvency Service), Ofgem retail-market distress data, and half-hourly system data (Elexon/NESO). US GSE data is public but *everyone* uses it; the UK joins are largely unbuilt.
2. **A dense natural-experiment calendar (§3)** — MEES bans, the 2021–22 supplier collapse, the price cap/EPG, the prepayment-meter moratorium, Flood Re's design discontinuity, and now the **EPC-C-by-2030 rental mandate (government response published January 2026, legislation targeted 2027)** — gives UK papers identification that public US data often can't match.
3. **Institutional alignment.** PhD-by-publication enrolment will most plausibly be at a UK university (ABS/AJG ratings govern; examiner norms verified in the [journals analysis](../03-journals/target-journals.md)); UK-topic papers also open doors to Bank of England/FCA/Ofgem engagement, seminar visibility, and policy citations.
4. **First-mover windows are open in the UK specifically.** The flagship linkages below (EPC × Companies House; Flood Re discontinuity × credit; MEES × lending) have no incumbent papers, while the equivalent US spaces (disaster × GSE) crowd fastest.

**What does *not* change:** the three thesis pillars, the Q1 bar, the public-data-only constraint, and the methods papers (which are data-agnostic). US/EU papers move to a later phase rather than being dropped — several (climate-LGD, SBA chronic hazards) remain the portfolio's strongest single ideas and give the thesis international scope.

---

## 2. The UK data moat (additions to the [main inventory](../02-datasets/public-datasets-inventory.md))

| Dataset | Access | What it adds |
|---|---|---|
| UK Finance postcode-sector lending (mortgage stock, SME loans, personal loans) | Open | The missing UK credit-flow geography — linchpin for area-level lending designs |
| MoJ Mortgage & Landlord Possession Statistics | Open, quarterly | County-court-level repossession actions — the UK's public mortgage-distress outcome |
| The Gazette insolvency notices (+ API) & Insolvency Service statistics | Open | Event-dated firm and individual insolvency outcomes, by industry/region |
| Payment practices reporting (gov.uk) | Open | Large-firm invoice payment behaviour — trade-credit distress signal |
| DESNZ postcode-level electricity & gas consumption | Open, annual | Realized energy use to pair with EPC ratings (performance-gap measurement) |
| English Indices of Deprivation (IMD); Welsh/Scottish equivalents | Open, LSOA | Equity dimension for fairness designs |
| Environment Agency open flood data (Flood Map for Planning, Risk of Flooding from Rivers & Sea) | Open | Property/area flood exposure for UK physical-risk designs |
| Land Registry Price Paid Data (incl. new-build flag) | Open | Transactions for capitalization and (with new-build flag) the Flood Re cut-off design |
| BBLS/CBILS scheme performance data | Open (lender-level only) | Pandemic loan defaults by lender — supplement, not a lead dataset |
| VOA non-domestic rating lists | Open | Business premises characteristics for EPC matching |
| Scottish EPC register | Open (separate from E&W) | Extends EPC designs to Scotland |

(Already inventoried: E&W EPC bulk register, Companies House bulk + PSC, Ofgem data portal, Elexon/NESO, Understanding Society, DESNZ LSOA fuel poverty, SERL secure tier.)

**One dataset correction for the UK pivot:** the UK stopped participating in EU-SILC after Brexit (last usable UK waves ~2018), so the original Paper 4's EU-SILC design cannot carry the UK. The UK arm runs on **Understanding Society + Ofgem + DESNZ fuel poverty**; the EU-SILC 30-country panel becomes the later international companion paper.

---

## 3. UK natural-experiment calendar

| Shock | Date(s) | Used by |
|---|---|---|
| Flood Re launch — and its **pre-2009-build eligibility cut-off** | Apr 2016 (scheme runs to 2039) | UK-5 |
| MEES: domestic EPC F/G letting bans | Apr 2018 (new lets) / Apr 2020 (all) | UK-4 |
| MEES: non-domestic F/G bans | Apr 2018 / Apr 2023 (all leases) | UK-1, UK-4 |
| Retail supplier collapse (~30 failures) + SoLR levies | 2021–22 | UK-2 |
| Energy price crisis; price cap resets; Energy Price Guarantee | 2021–23 | UK-1, UK-3 |
| Forced prepayment-meter installation moratorium | Feb 2023 | UK-3 |
| **EPC C by Oct 2030 rental mandate** — consultation 2025, government response Jan 2026, legislation targeted 2027, £10k landlord cap, dual-metric standard | announced now → 2030 | UK-4 (announcement effects measurable immediately) |
| Flood Re scheduled exit → risk-reflective pricing | 2039 (anticipation effects now) | UK-5 |

---

## 4. Phase 1 — UK-native papers (months 0–15)

### UK-1. Premises Energy Efficiency and Firm Distress *(= Proposal #11, promoted to flagship)*

Full specification in [RESEARCH-PROPOSALS.md §11](RESEARCH-PROPOSALS.md). UK-first upgrades: outcomes from **The Gazette insolvency notices** (event-dated, API) alongside Companies House status; **payment-practices reporting** as the trade-credit distress channel; **DESNZ postcode consumption** to separate rated efficiency from realized use (the performance gap as a mismeasurement test); non-domestic **MEES 2023** full-lease ban as a second treatment beside the 2022 price shock.
**Ladder:** Energy Economics → BSE → IRFA. **Start immediately** — the EPC and Companies House bulk pipelines are the programme's core reusable infrastructure.

### UK-2. Energy-Supplier Failure Early Warning *(= Proposal #9, GB-native as designed)*

Unchanged from [§9](RESEARCH-PROPOSALS.md) — the design was already built on Ofgem registers, Elexon settlement data, and Companies House supplier accounts, with the 2021–22 failure cohort as the validation set. UK-first upgrade: price-cap methodology documents give the regulated-revenue side precisely; SoLR levy mutualisation quantifies the externality (policy punchline for Ofgem).
**Ladder:** Energy Economics → IJF → IRFA.

### UK-3. Fuel Poverty and Household Credit Distress in the UK *(re-scoped from Proposal #4)*

**Working title:** *"Heat or Repay: Energy Distress and the Hierarchy of Household Arrears in Britain"*
**The gap** (unchanged in substance): energy-poverty and household-finance literatures don't communicate; utility arrears as "shadow debt" (record GB levels, £3.85bn) are unmodelled as a leading credit indicator.
**UK re-scoping:** lead dataset becomes **Understanding Society** (arrears items, energy burden, panel structure) linked at LSOA to **DESNZ fuel-poverty rates** and paired with **Ofgem's supplier-level debt/arrears/PPM series** and **MoJ possession statistics**. Identification: price-cap reset timing and the Feb 2023 PPM moratorium as policy shocks; EPG generosity variation.
**RQs:** does energy-arrears entry predict housing-arrears transitions; did cap resets shift the arrears hierarchy; did the PPM moratorium substitute disconnection risk into debt accumulation?
**Ladder:** Ecological Economics → Energy Economics → Energy Policy. (EU-SILC 30-country panel = later companion paper in Phase 3.)

### UK-4. Green Redlining in Britain: MEES, the 2030 Mandate, and the Geography of Mortgage Credit *(re-scoped from Proposal #8)*

**Working title:** *"Priced Out by the Meter: Energy-Efficiency Mandates and the Allocation of Mortgage Credit in England and Wales"*
**The gap:** as underwriting absorbs EPC criteria, low-EPC housing — concentrated in deprived areas — faces a measurable credit-access channel nobody has quantified. The **EPC-C-by-2030 government response (Jan 2026)** makes this maximally timely: announcement effects on lending to high-D/E/F-stock areas are identifiable *now*, before compliance bites.
**UK re-scoping:** with no HMDA equivalent, the design is area-level: **UK Finance postcode-sector mortgage lending** × **EPC stock composition** × **IMD deprivation**, with **Land Registry** transactions and **MoJ possessions** as complementary outcomes; hand-collected lender EPC policies for a lender-heterogeneity layer. Identification: MEES 2018/2020 diff-in-diff by F/G stock share; Jan-2026 announcement event study by D-and-below stock share; buy-to-let vs owner-occupier contrast (mandate binds landlords).
**RQs:** did MEES bans reduce credit flow/values in F/G-heavy areas and who bears it; are 2030-mandate announcement effects already visible; do lender EPC policies generate deprivation-correlated disparities?
**Ladder:** Energy Economics → JBF → Ecological Economics; fast first result (announcement event study) → Finance Research Letters.

### UK-5. Flood Re's Discontinuity: Insurance Design and Mortgage Credit *(NEW — promoted white space)*

**Working title:** *"Insured by Birthday: The Flood Re Cut-off and the Credit Consequences of Insurability"*
**The gap.** The climate-finance review flagged insurance-market feedback *outside the US* as unstudied. The UK evidence stops at prices and repricing failures: Garbarino & Guin (J. Financial Intermediation 2021) show lenders didn't reprice after floods; Garbarino et al. (J. Risk & Insurance 2024) study Flood Re's *house-price* effects; 2025–26 work (Bayes CRE "climate prisoners"; Loughborough) stays on values and mobility. The **credit channel — lending volumes, terms, arrears, possessions — is open**, and Flood Re's design gifts identification: homes **built from 1 January 2009 are permanently ineligible**, so two otherwise-similar flood-zone properties face different insurance regimes forever, diverging further as Flood Re's 2039 exit approaches.
**RQs.** RQ1: Does the 2009-build eligibility cut-off shift mortgage lending, pricing proxies, and transaction financing in flood zones (discontinuity in build-year × flood-exposure interaction)? RQ2: Do flood events produce worse arrears/possession outcomes in ineligible stock? RQ3: Are 2039-exit anticipation effects detectable in lending to eligible-but-high-risk areas as the horizon shortens — and what does that imply for "climate prisoner" dynamics?
**Approach.** EA flood-risk open data × Land Registry Price Paid (new-build flag, build dates via EPC records) × UK Finance postcode-sector lending × MoJ possessions; RDD-style comparison around the 2009 build-year boundary within flood-risk bands; flood-event studies (named storms) interacted with eligibility. Insurability data via Flood Re published statistics and FCA/ABI aggregate reporting.
**Ladder:** Journal of Financial Stability → JBF → Energy Economics. Long-shot: JEEM (the design is clean enough to try).
**Why it wins:** a sharp, legislated discontinuity almost unknown to the credit literature; directly regulator-relevant (PRA, Flood Re transition planning).

---

## 5. Phase 2 — Methods papers (months 6–24, parallel track; data-agnostic)

Unchanged from the main document, with UK regulatory hooks added so they read as UK-relevant to examiners:

- **#3 Conformal prediction for credit** — frame against **PRA SS1/23 model risk management** and the Bank of England/FCA ML surveys, alongside EBA/ECB. Data remains US GSE (no UK public equivalent — say so openly; the method is the contribution).
- **#12 CreditShift benchmark** — include the UK 2022–23 cost-of-living stress period conceptually in the regime taxonomy.
- **#17 Regulator-aligned XAI battery** — operationalise **FCA Consumer Duty + PRA SS1/23** expectations *and* EBA/ECB: a two-regulator test battery is more novel than the EU-only original.

## 6. Phase 3 — International papers (months 18+, unchanged specifications)

Climate-LGD (#1), SBA chronic hazards (#2), damage-function uncertainty (#5 — add a **Bank of England CBES** critique angle beside NGFS), energy-crisis scenario backtest (#6), LLM disclosure→defaults (#7), rating-agency NLP (#10), and the remaining Tier 3 set. These give the thesis its international scope chapter and remain the strongest single ideas on impact; they simply queue behind the UK moat.

---

## 7. Revised starting sequence

| Months | Action |
|---|---|
| 0–3 | Build the two core UK pipelines: (a) EPC bulk + Companies House iXBRL + Gazette; (b) UK Finance postcode lending + Land Registry + MoJ possessions + EA flood data. Start UK-4's **announcement event study** → Finance Research Letters (fast Q1 win, ~3k words). |
| 3–12 | UK-1 (flagship) and UK-3 in parallel — different pipelines, two pillars covered. Begin #3 (conformal) as the methods track. |
| 9–18 | UK-2 and UK-5. Submit UK-1. EU-SILC access application filed (long lead time) for the Phase 3 companion. |
| 18–30 | Phase 3 selections by what has landed; #5 while the NGFS/CBES window stays hot. |

**Thesis narrative under UK-first:** *"Energy transition, climate risk, and credit: evidence from the United Kingdom's open data infrastructure"* — with methods (P2) and international (P1) chapters demonstrating generality. Any 3 of {UK-1, UK-3, UK-4, UK-5} + one methods paper already forms an examinable, coherent portfolio.

---

*Sources for new claims: GOV.UK "Improving the energy performance of privately rented homes — government response" (Jan 2026); Garbarino, Guin et al. (JFI 2021; J. Risk & Insurance 2024); Bayes Business School CRE commentary (2025); GOV.UK BBLS performance-data publications. Flood Re eligibility rules per floodre.co.uk (pre-2009 build requirement; scheme end 2039).*
