# UK-37 Stage-0 gate

Run 2026-07-23 by code/00_stage0.py on the shared venv; machine-readable
output in results/stage0.json; the four-system table in
data/processed/stage0_funnel_annual.csv; provenance in data/raw/MANIFEST.md.
Every number below is computed from files on disk.

## Verdict: PASS

All five named checks pass on real downloaded data. The selection claim
that put UK-37 first in wave 3 (everything open today) was verified hard
and is true: every lead source loaded without any registration, login or
wall. Four thin points are named at the end; none is verdict-changing.

## Check 1a: Ireland, CBI arrears and repossessions. PASS

moa-open-data.csv from opendata.centralbank.ie (CC BY 4.0), 2,367,862
bytes, 19,199 rows. Quarterly 2009Q3 to 2026Q1, 67 quarters, no gap
quarters. PDH and BTL, Banks and Non-Banks. Latest complete quarter 2025Q4
(the 2026Q1 vintage is partial: Banks PDH block absent, 3 of 4 reporting
cells).

At 2025Q4 (PDH plus BTL, banks plus non-banks): 745,765 accounts
outstanding; 41,018 in arrears; 26,449 more than 90 days past due; 16,598
more than 720 days past due (63% of the over-90 stock is over two years
deep, the Irish signature the paper is built on); 5,039 in legal
proceedings. Repossession flows are tiny against the stock: 109 properties
in 2024 (53 on foot of an order, 56 voluntary), 127 in 2025.

Definitional continuity measured, not assumed: the severity buckets changed
twice (over-180 bucket 2009Q3-2012Q2; over-720 bucket 2012Q3-2019Q2; finer
1-2, 2-5, 5-10, over-10-year buckets from 2019Q3). The over-720 splice
(direct bucket then sum of finer buckets) steps -5.5% across the 2019Q2 to
2019Q3 boundary, within the prevailing quarterly decline. Field-population
history recorded for all thirteen series used. Early quarters (2009Q3 to
2012Q1) carry fewer than 4 entity-format cells (non-bank reporting
population phased in): an instrument-change object for the era comparison,
recorded in the manifest.

## Check 1b: Ireland, Courts Service possession proceedings. PASS

Eight open CSVs from data.courts.ie (CC BY 4.0), annual 2017-2024, civil
Property (Possession) rows, Circuit and High Court. Incoming possession
proceedings: 3,941 (2017) falling to 327 (2020), recovering to 1,135
(2024); resolved: 2,674 (2017) to 431 (2024). Granularity limit recorded:
orders granted and pre-2017 years are annual-report PDF grade; the open CSV
carries incoming and resolved only. The CBI series carries the
proceedings-in-progress stock from 2009Q3 regardless, so the Irish
enforcement-start margin is covered for the full window.

## Check 2: Spain, INE and CGPJ. PASS

INE Estadistica sobre Ejecuciones Hipotecarias (jaxiT3 CSV, open): 49
quarters, 2014T1 to 2026T1. Foreclosure initiations on habitual dwellings
of natural persons: 34,880 (2014) to 5,361 (2019), 8,940 (2024), 10,854
(2025). Total fincas series and dwellings-by-state series load on the same
grain.

CGPJ crisis series workbook (open XLSX): ejecuciones hipotecarias
presentadas quarterly by TSJ, 77 quarters 2007T1 to 2026T1; annual peak
93,636 (2010), GFC-era total 2008-2012 above 385,000; 23,164 (2024).
Lanzamientos practicados split by originating procedure from 2013T1 (53
quarters): mortgage-foreclosure evictions 25,811 (2013) declining to 4,346
(2025). Parser fact (measured): the workbook TOTAL row stores uncached
formula strings for 2012T4-2024T2, so the national series is computed as
the sum of the 17 TSJ rows; the sum equals every numeric TOTAL cell
(31, 10 and 10 cells checked, max abs diff 0).

The 2013-2014 definitional breaks are located, as the gate demanded: the
lanzamientos-by-procedure series begins 2013T1 by design; the INE
registrar-certificate series begins 2014T1 by design; statutory overlays
RDL 6/2012 (Code of Good Practice), RDL 27/2012 (launch moratorium, Nov
2012), CJEU Aziz C-415/11 (Mar 2013), Ley 1/2013 (May 2013). Filings fall
9.8% into 2013 and a further 2.3% into 2014. Pre-2013 completions have no
procedure-split public measure: the Spanish funnel is initiation to
completion (filing to eviction), 2013 onward, plus the filings-only series
back to 2007.

## Check 3: US, judicial/non-judicial x Freddie SFLLD. PASS

Freddie SFLLD sample on disk: 107 origination quarters (1999Q1-2025Q3),
5,350,000 loans, state field 100% populated. Classification: 21 judicial
states per Ghent and Kudlyak (2011, RFS), ambiguous set {HI, MA, MD, NE,
RI} held out (304,896 loans), territories excluded (9,322); 2,099,628
judicial and 2,936,154 non-judicial loans.

Conditional funnel at matched severity (ever 180+ days past due; the
severity depth matched to the CBI over-180 bucket): P(forced sale, ZB 02
third-party sale or 09 REO, given D180) = 0.309 judicial vs 0.363
non-judicial; short-sale share 0.090 vs 0.080; median months from D180
entry to completed forced sale 21 vs 11 (ratio 1.91). This is exactly the
design's predicted US signature: judicial process delays dispossession
(1.9x) with only a modest level gap (-5.5 points), unlike the
conduct-regulated level compression in Ireland. The decisive fourth cell
computes on data already on disk.

FHFA Foreclosure Prevention and FPM report 1Q2026 downloaded open
(6,387,936 bytes, 46 pages, no registration); PDF-grade tables, machine
extraction is a named G1 task. The loan-level arm carries the US leg
regardless.

## Check 4: England and Wales anchor from UK-16. PASS

UK-16 outputs load intact: scope-consistent MLAR compression factors 3.79
(2023), 3.11 (2024), 2.53 (2025) against 2009; MLAR table 1.7 via the
UK-16 parser, 77 quarters 2007Q1-2026Q1, arrears stock 183,658 at 2024Q4,
new possessions 8,209 in 2024; MoJ court funnel 1999-2026 (2024: claims
23,138, orders 14,595, repossessions 3,481). The E&W leg needs no new
downloads.

## Check 5: the four-system funnel table. PASS

data/processed/stage0_funnel_annual.csv: 19 year-rows (2007-2025), 22
columns covering arrears stock, enforcement start and completed
dispossession per system plus funnel ratios. Common annual grain: 8 years
(2017-2024) with every funnel stage populated in all four systems;
three-system coverage from 2013-2014; two-system from 2007.

The contrast the paper exists to measure is already visible at Stage-0,
per 1,000 deep-arrears cases in 2024, scope caveats attached: Ireland 3.3
dispossessions per 1,000 accounts over 90 days past due (5.8 per 1,000
over-720; includes voluntary surrenders), England and Wales 44.7 per 1,000
MLAR arrears cases: a 13-fold gap between two conduct-regulated systems,
with the US lifetime forced-sale probabilities (0.31-0.36 given D180) an
order of magnitude above both, and Spain measurable as flows (0.22
evictions per same-year filing). Scope caveats per system are printed in
the table and stage0.json: the Irish stock is accounts not households; the
MLAR arrears metric is balance-based (1.5%+ of balance) not days-based;
the Spanish funnel has no public arrears stock; the US sample is the
Freddie 30-year fixed standard book, 50k per origination quarter, so
counts are sample-scaled and only ratios and probabilities travel.

## Thin points carried forward (named, none verdict-changing)

1. Spain has no public account-level arrears-stock series: the Spanish arm
   is initiation-to-completion flows plus the Banco de Espana household NPL
   ratio as a G1 stock proxy. The matched-severity funnel is therefore a
   three-system claim (IE, E&W, US) with Spain as the conversion-and-events
   panel: this is the paper's main scope reduction and must be stated in
   the abstract.
2. Irish court-side granularity: orders granted are annual-report PDF
   grade (2017-2024 machine-readable covers incoming and resolved only);
   the P(order given proceedings) stage for Ireland will be transcribed
   from annual reports at G1 with page-level provenance.
3. The CBI open CSV's latest quarter (2026Q1) is a partial vintage and its
   repossession rows omit cells in some quarters (zero-omission vs
   suppression to be reconciled against the published release tables at
   G1); early quarters phase in the non-bank population.
4. FHFA aggregates are PDF-grade until the G1 extraction; the US leg's
   quantitative weight sits on the loan-level Freddie arm either way.

## Downloads this gate

About 10.3 MB against the 2 GB cap; see data/raw/MANIFEST.md for URL,
bytes, sha256, licence and coverage per file, plus the Spanish-to-English
field translation mapping.
