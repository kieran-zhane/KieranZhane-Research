# UK32 / SUS-6 : The Post-Brexit Carbon-Cost Wedge

Working title: "Two Prices for One Tonne: The UK-EU ETS Divergence, Free
Allocation, and the Effective Carbon Cost on UK Installations".

Candidate code SUS-6 (workspace UK32-ets-carbon-wedge).
Pillar: sustainability. Sub-sector: carbon markets / disclosure.
Tier 3 (opportunistic). Identification risk: moderate-high (crowding on the
competitiveness angle; associational firm-outcome link; measurement-led).
Status: G1 data-real (Stage-0 run against real data; verdict MARGINAL, 16 of 17
conditions, see results/STAGE0.md). Added 2026-07-21, gate closed 2026-07-22.

Target ladder: Energy Economics, then Energy Policy, then Climate Policy. Keep it
a wedge-measurement paper; avoid a carbon-intensity-spread cross-section framing,
which is excluded-list territory.

## The gap

Since January 2021 the UK has run its own emissions trading scheme, and UK and EU
allowance prices have diverged materially at times: otherwise-comparable
installations on either side of the Channel have faced different effective carbon
costs, an unusual natural wedge. The UK Emissions Trading Registry now publishes
installation-level compliance and verified-emissions data, and the publication
scope was only recently widened by the 2024 registry-data consultation. The
carbon-leakage and free-allocation competitiveness question already has recent UK
treatment, so that angle is partly occupied. The less-worked measurement question
is the installation-level effective carbon-cost wedge created by the UK-EU price
divergence net of free allocation, its distribution across sectors and firms, and
the anticipation of the UK CBAM due in 2027, with a bridge to firm-level real
outcomes through Companies House. This is a measurement paper on the wedge and its
distribution; the firm-outcome and CBAM-anticipation pieces are exploratory, not
causal.

## Research questions

RQ1. Installation by installation, how large is the effective carbon-cost wedge
(UKA price minus EUA price, applied to the net-of-free-allocation short position),
and how is it distributed across sectors and firm sizes?

RQ2. Did the divergence and free-allocation generosity correlate with investment,
output, or distress signals in the operators' Companies House accounts (a
firm-outcome bridge, stated associationally)?

RQ3. Are CBAM-2027 anticipation effects detectable in the compliance behaviour of
exposed installations as the policy date approaches?

## Approach and identification

Build the installation-level panel from the UK ETS Registry public reports:
verified emissions and surrender status from the Compliance Report, free
allocation from the operator holding account participant reports and the gov.uk
allocation table, joined on Installation ID. For each installation-year compute
the short position, max(verified emissions minus free allocation, 0), then the
effective UK carbon cost (UKA price times short position) and the EU-priced
counterfactual (EUA price times the same short position); the wedge is their
difference. Describe the distribution of the wedge across NACE sectors and firm
sizes. The EU comparison group is the EEA EU-ETS database from the EUTL, at
country-by-activity-by-year resolution, with Northern Ireland (registry code XI,
whose electricity generators remained in the EU ETS after Brexit) as an
EU-priced control inside the United Kingdom and the pre-Brexit GB series
(2005-2020) as the UK's own EU-ETS baseline. Operators link to Companies House for
RQ2 at build.

Identification is the weakest of the sustainability six and is stated as such. The
UK-EU price gap is not randomly assigned; free-allocation baselines are
endogenous; the firm-outcome link is associational. The honest contribution is a
measurement paper on the wedge and its distribution. The wedge itself is a
transparent accounting quantity computed from published emissions, published free
allocation, and two public price series, so the measurement is well identified
even though the behavioural responses are not.

## Lead datasets (verified open, retrieved 2026-07-21)

Primary, UK side. UK Emissions Trading Registry public reports, DESNZ and the
Environment Agency, at reports.view-emissions-trading-registry.service.gov.uk.
Two files carry the design: the Compliance Report (emissions and surrenders),
installation-level verified emissions for 2021-2025 plus surrender status and NACE
sector, 1,415 accounts of which 779 are stationary installations; and the operator
holding account participant-and-allocation reports, one per year 2021-2026, giving
each installation's free-allocation entitlement. The gov.uk UK ETS allocation
table (2021-2026) is the cross-check on free allocation. Open Government Licence.
No registration wall encountered.

Primary, EU side. EEA EU-ETS database from the EUTL (July 2026 release,
eea_ETS_Database, 2005-2025), verified emissions and free allocation by
country-by-activity-by-year for 30-plus European countries, including GB
(2005-2020) and XI (Northern Ireland, 2005-2025). EEA / Copernicus open terms.

Prices. UKA clearing prices and volumes parsed from Table 1 of the three DESNZ
Functioning of the UK Carbon Market reports (2021 and 2022, 2023, 2024), giving
91 auctions across 2021-2024; the parse is validated against each report's own
stated price range. EUA clearing prices and volumes from the EEX EUA primary
market auction archive, contract T3PA, successful auctions, 2021-2025. Sterling
per euro from the ECB daily reference rate. All open, no registration wall. No
UKA auction table exists yet for scheme year 2025, so the 2025 wedge is left
uncomputed rather than proxied. An earlier hand-entered annual reference series
was found to be untraceable to any published source and is quarantined in
data/raw/quarantine/; it is not an input.

For RQ2, operator financials come from Companies House (open, iXBRL), added at
build via the shared parser and forward-accruing snapshot; not part of the Stage-0
set.

Full provenance, bytes, and sha256 in data/raw/MANIFEST.md (and DATA-MANIFEST.md).

## Nearest neighbours and the delta

1. The 2025 UK carbon-pricing, compensation and competitiveness study
   (ScienceDirect, JEEM-adjacent): firm-level competitiveness and compensation,
   already done. Delta: SUS-6 is the price-divergence wedge measurement, not a
   competitiveness-of-compensation study.
2. EUTL free-allocation and carbon-leakage literature from Phase III onward:
   EU-focused and pre-divergence. Delta: SUS-6 exploits the post-Brexit two-price
   structure specifically, using the UK registry's newly-widened installation
   fields.
3. UK Trade Policy Observatory and DESNZ carbon-leakage consultation analyses:
   policy and grey material. Delta: an installation-level empirical wedge panel.

The delta is a conjunction: an installation-level UK panel from the widened
registry fields, the net-of-free-allocation short position, the UK-EU price wedge
computed against an EU comparison group (with a Northern Ireland EU-priced control
inside the UK), the sector-and-firm-size distribution, and the Companies House
firm-outcome bridge. No neighbour combines these on the post-Brexit wedge.

Because this candidate carries the wave's stated crowding risk on the
competitiveness angle, a nearest-neighbour recheck at G3 is mandatory: if a
third party has by then published an installation-level UK-EU wedge panel, the
paper is repositioned or withdrawn.

## Guardrails (programme rules, inherited)

Measurement first, causal second. The wedge is an accounting quantity and is
reported as such; RQ2 and RQ3 are exploratory and associational, flagged in every
number. Characterise the estimand honestly: the panel is a census of UK ETS
stationary installations (779), aircraft operators are held separate, and free
allocation is zero by design for electricity generators, which is why they carry
the largest short positions and the largest wedge exposure.

Honest-null posture with MDE. For RQ2 and RQ3, any null on the firm-outcome or
CBAM-anticipation link is reported with a minimum-detectable-effect calculation so
that a null is a bounded finding, not an absence of power.

Class-conditional reporting on the concentrated tail. UK ETS emissions are highly
concentrated (electricity, refining, iron and steel, cement dominate); report the
wedge distribution conditioned on the high-emitting tail and by firm size, not
only aggregate means, so the picture is not dominated by the many small emitters.

Price-series discipline. The wedge is linear in the UKA and EUA price
assumptions, so the price construction (contract choice, averaging window,
currency conversion) is pre-specified before estimation and the wedge is reported
under stated price conventions with a sensitivity band.

Public data only; every number from a deterministic, seeded Python pipeline;
results files are the single source of truth; British spelling, no em dashes,
verified references; a nearest-neighbour recheck at G3 before the manuscript
claims novelty.

## Stage gates

G0 scaffold: SPEC, workspace tree. Done.

G1 data-real: lead datasets on disk, load-verified; Stage-0 identification checks
run against real data; STAGE0.md and results/stage0.json written with an honest
verdict. Done, verdict MARGINAL (see results/STAGE0.md). The design exists in the
data on 16 of 17 named conditions. Two things are thin and both are named: the
wedge cannot be computed for scheme year 2025 because DESNZ has not yet published
the UKA auction table for that year, and the 2021 wedge is convention-sensitive
(spread GBP 4.91 per tonne against 0.02 to 0.27 in 2022-2024) because UK
auctioning only began on 19 May 2021. The matched-window volume-weighted price
convention is adopted as the pre-specified default at G2. A third limitation: the
Northern Ireland control is an aggregate of 2 activity codes and 10
activity-by-year cells, so it carries descriptive contrast only.

G2 results-real: full pipeline (harmonised installation-year panel; net short
position; UKA and EUA daily price join; wedge by sector and firm size; EU
comparison at activity level; Northern Ireland control; Companies House
firm-outcome join for RQ2; CBAM-anticipation read for RQ3) plus an independent QA
audit; the abstract-carrying statistic named and attacked first (here, the
aggregate and tail-conditional wedge under the pre-specified price convention, with
its sensitivity band).

G3 draft: references verified; the mandatory nearest-neighbour recheck against any
new installation-level UK-EU wedge study; delta re-stated.

G4 manuscript to .docx via the shared converter (native OMML, house style).

G5 three-referee red team plus revisions. Then the critical commentary and
programme report are updated.
