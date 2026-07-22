# UK32 / SUS-6 Stage-0: does the post-Brexit carbon-cost wedge exist in the data?

Verdict: MARGINAL. 16 of 17 named conditions met.

Run 2026-07-22 by code/00_stage0.py against the real files listed in
data/raw/MANIFEST.md. SEED=0, no network at run time, no sampling. Every number
below is printed by that script; the full console output is in
results/stage0_run.log and the machine-readable record in results/stage0.json.

The design exists in the data and is unusually well documented. The reason the
verdict is MARGINAL rather than PASS is narrow and named: the price leg is
complete for four of the five panel years, and in the fifth (2021) the wedge is
sensitive to the averaging convention because the UK scheme only began
auctioning in May of that year. Both problems are stated precisely below.

## What the design needs, and what is actually there

The wedge is an accounting quantity. For installation i in scheme year t it is
(UKA price minus EUA price) times the net-of-free-allocation short position,
max(verified emissions minus free allocation, 0). Stage-0 therefore has to show
four things exist: installation-level verified emissions, installation-level
free allocation, a join between them, and two price series.

### A. Installation-level verified emissions (the make-or-break check)

The candidate section flagged one check as make-or-break: whether the widened
installation-level emissions fields promised by the 2024 registry-data
consultation are actually published. They are.

The UK ETS Compliance Report carries 1,415 accounts, of which 779 are operator
holding accounts (stationary installations) and 636 are aircraft operator
holding accounts. Recorded emissions are published per installation per scheme
year:

| Scheme year | Installations reporting | Total tCO2e |
| --- | --- | --- |
| 2021 | 687 | 104,383,814 |
| 2022 | 678 | 102,779,945 |
| 2023 | 686 | 87,874,628 |
| 2024 | 688 | 76,633,536 |
| 2025 | 682 | 71,124,762 |

The 2026 column exists but is empty (0 installations), as expected for a scheme
year still in progress.

This is externally validated, not merely self-consistent. The DESNZ report on
the functioning of the UK carbon market for 2024 states installation emissions
of 76,644,696 tCO2e. Summing the registry file gives 76,633,536 tCO2e, a gap of
-0.0146 per cent. The same report states that 688 operators were operating in
2024, which is exactly the count of installations reporting 2024 emissions in
the registry file.

### B. Installation-level free allocation, and an independent cross-check

The operator holding account participant reports give an allocation entitlement
for all 784 installation rows in each of 2021 to 2025:

| Scheme year | Rows with an Installation ID | Free allocation (allowances) |
| --- | --- | --- |
| 2021 | 784 | 37,804,803 |
| 2022 | 784 | 35,343,805 |
| 2023 | 784 | 32,530,766 |
| 2024 | 784 | 30,827,723 |
| 2025 | 784 | 24,857,799 |

The gov.uk UK ETS Allocation Table for the 2021 to 2026 period is a genuinely
independent publication and agrees exactly. In every year, 483 installations
join on Installation ID, 100 per cent of joined rows agree to within one
allowance, and the annual totals are identical to the allowance (gap 0.000 per
cent). Fewer installations carry a non-zero entitlement than join: 464 in 2021
falling to 416 in 2025, consistent with free allocation being zero by design for
electricity generators and with installations leaving the scheme.

### C. The net short position

Emissions join to allocation on Installation ID at a 100.0 per cent rate in
every year, so the short position is computable for every installation that
reports emissions.

| Year | Installations joined | Net-short installations | Share net-short | Sum of positive short (tCO2e) | Free allocation as share of emissions |
| --- | --- | --- | --- | --- | --- |
| 2021 | 687 | 633 | 92.1% | 68,827,803 | 36.2% |
| 2022 | 678 | 623 | 91.9% | 70,023,271 | 34.4% |
| 2023 | 686 | 619 | 90.2% | 57,227,437 | 37.0% |
| 2024 | 688 | 614 | 89.2% | 48,310,297 | 40.2% |
| 2025 | 682 | 608 | 89.1% | 48,227,906 | 35.0% |

Roughly nine installations in ten are net short in every year, so the wedge has
a non-trivial base almost everywhere in the panel rather than in a handful of
firms.

### D. Sector and E. operator identity

NACE codes are present on 759 of 779 installations, across 90 distinct four
digit codes, which is ample for the distributional cut. The 2024 emissions
concentration the guardrails require to be reported separately is real: the top
10 installations account for 31.6 per cent of 2024 emissions and the top 50 for
68.4 per cent. Production of electricity alone is 39.4 per cent, refined
petroleum 14.7 per cent, iron and steel 8.5 per cent, crude petroleum extraction
7.8 per cent, cement 6.7 per cent and natural gas extraction 5.9 per cent.

Account Holder Name is present on all 779 installations, giving 495 distinct
operators for the Companies House bridge in RQ2. Per-year static surrender
status is present on 693 to 704 installations depending on year, with values A,
B, C, EXCLUDED and NOT_APPLICABLE, which is the field RQ3 needs for a compliance
behaviour read.

### F. The EU comparison group and the Northern Ireland control

The EEA EU ETS database from the EUTL carries both verified emissions and freely
allocated allowances by country, main activity code and year. Thirty countries
report verified emissions in 2024, across 31 distinct main activity codes. GB
appears for 2005 to 2020, giving the UK its own pre-Brexit EU-ETS baseline, and
XI (Northern Ireland) appears for 2005 to 2025, so the EU-priced control inside
the United Kingdom survives Brexit as the design assumed.

The XI control is real but thin, and this needs saying plainly. Post-Brexit XI
verified emissions run from 6,224,972 tCO2e in 2021 to 3,885,344 tCO2e in 2025,
but they sit in only 2 distinct activity codes, giving 10 activity-by-year cells
across 2021 to 2025. The control is an aggregate series, not an installation
panel, because the EEA publishes at country-by-activity-by-year resolution. It
can support a descriptive contrast; it cannot support installation-level
inference on the UK side matched to installation-level inference on the XI side.
Any RQ1 statement leaning on the XI control has to be written at that altitude.

### G. The price wedge

This is where the earlier run was weakest and where the substantive work of this
gate went. The previous Stage-0 rested check G on a hand-entered annual
reference series with no source URL, whose EUA and exchange-rate values could
not be traced to any published series. That file has been moved to
data/raw/quarantine/ and is no longer an input. It was wrong in places: it
carried a 2024 EUA of EUR 65.0 against a volume-weighted EEX figure of EUR
64.75, and a 2025 sterling-euro rate of 0.840 against an ECB annual mean of
0.8568.

Every price number is now parsed from a published source at run time:

- UKA auction clearing prices and volumes are parsed directly from the Table 1
  auction outcomes in the three DESNZ reports on the functioning of the UK
  carbon market. The parse is validated against each report's own prose
  statement of that year's clearing-price range, and agrees in all four
  year-blocks: 2021 (16 auctions, GBP 42.01 to 71.32), 2022 (25, GBP 62.21 to
  90.00), 2023 (25, GBP 33.10 to 79.55) and 2024 (25, GBP 32.10 to 46.92).
- EUA auction clearing prices and volumes come from the EEX EUA primary market
  auction archive, restricted to contract T3PA (the general EUA auction, so the
  separate EUAA aviation product is excluded) and to successful auctions, giving
  213 to 223 auctions per year for 2021 to 2025.
- Sterling per euro is the ECB daily reference rate, 1,421 observations from
  2021-01-04 to 2026-07-21.

Two conventions are pre-specified rather than chosen after seeing the answer.
The matched-window convention averages the EUA and exchange-rate series over the
span of that year's UK auction calendar; the calendar convention averages over
the whole calendar year. Both are volume-weighted by auction volume.

| Year | UKA (GBP/t) | EUA (GBP/t) | Wedge, matched | Wedge, calendar | Convention spread |
| --- | --- | --- | --- | --- | --- |
| 2021 | 51.41 | 50.40 | +1.01 | +5.92 | 4.91 |
| 2022 | 75.42 | 67.87 | +7.55 | +7.41 | 0.14 |
| 2023 | 53.38 | 72.67 | -19.30 | -19.03 | 0.27 |
| 2024 | 37.18 | 54.83 | -17.65 | -17.63 | 0.02 |
| 2025 | not computable | | | | |

The wedge is materially non-zero, it changes sign, and it is large relative to
the short positions it applies to. Multiplying the matched-window wedge by the
scheme-wide sum of positive short positions gives an order of magnitude of GBP
+0.070 bn in 2021, GBP +0.529 bn in 2022, GBP -1.104 bn in 2023 and GBP -0.853
bn in 2024. A UK installation was paying roughly GBP 19 per tonne less than an
otherwise identical EU installation in 2023 and roughly GBP 18 less in 2024,
having paid GBP 7 or 8 more in 2022. That is the paper.

### H. The RQ3 window

Five complete scheme years of installation emissions are observable, 2021 to
2025. The UK CBAM was confirmed in December 2023, so only 2024 and 2025 are
post-announcement scheme years against three pre-announcement years. RQ3 is a
two-period read on an annual panel. It should be pre-registered as exploratory
with a minimum detectable effect attached, exactly as the SPEC's honest-null
posture requires, and it should not be promoted to a headline finding.

## Why MARGINAL and not PASS

Two things are thin, and neither is fatal.

First, the price wedge cannot be computed for 2025. There is no published UKA
auction table for scheme year 2025: DESNZ publishes the report on the
functioning of the UK carbon market roughly ten months after the year ends (the
2024 report appeared in October 2025), so the 2025 report is not yet out. The
EUA and exchange-rate legs for 2025 are already on disk; only the UK leg is
missing. The 2025 wedge is left uncomputed rather than filled with a proxy. This
is a timing gap that closes on its own, not a user-side blocker.

Second, the 2021 wedge is convention-sensitive. The convention spread is GBP
4.91 per tonne in 2021 against GBP 0.14, 0.27 and 0.02 in 2022, 2023 and 2024.
The cause is mechanical and known: the UK's first auction was on 19 May 2021, so
a calendar-year EUA average includes four months of cheap early-2021 EU
allowances that have no UK counterpart. The matched-window convention is the
defensible one and should be adopted as the pre-specified default, with 2021
reported with the spread attached. Excluding the partial 2021 year, the maximum
convention spread across the panel is GBP 0.27 per tonne, so the headline wedge
in the full UK auction years is robust to the price convention.

A third item is a limitation rather than a condition failure: the XI control is
2 activity codes and 10 activity-by-year cells, as set out above.

## Condition-by-condition record

| # | Condition | Met |
| --- | --- | --- |
| 1 | installation-level verified emissions observable (>=500 in 2024) | yes |
| 2 | emissions panel spans 2021-2025 | yes |
| 3 | registry emissions total agrees with the DESNZ published 2024 total (<0.1%) | yes |
| 4 | installation-level free allocation observable | yes |
| 5 | gov.uk allocation table agrees with the registry (>=95% of rows) | yes |
| 6 | emissions to allocation ID join >= 0.95 (2024) | yes |
| 7 | net short position computable; majority net-short (2024) | yes |
| 8 | sector (NACE) present for the distributional cut | yes |
| 9 | operator identity present for the Companies House bridge | yes |
| 10 | per-year surrender status present for the RQ3 compliance read | yes |
| 11 | EU comparison group observable (EEA verified emissions and allocation) | yes |
| 12 | EU-priced control inside the UK (XI) spans 2021-2025 | yes |
| 13 | UKA auction series parsed and validated against the reports' own prose | yes |
| 14 | price wedge computable from published auctions for >=4 of 5 panel years | yes |
| 15 | price wedge materially non-zero and time-varying | yes |
| 16 | wedge robust to the price convention across all panel years (spread < GBP 3/t) | no |
| 17 | wedge robust to the price convention in the full UK auction years 2022-2024 | yes |

## Data access and programme rules

Nothing here needed an account, a login or any wall to be crossed. All eight
sources are open: the UK Emissions Trading Registry public reports and the
gov.uk allocation table under the Open Government Licence, the three DESNZ
carbon market reports under the same licence, the EEA EU ETS database under EEA
open terms, the EEX EUA primary auction archive as free public market data, and
the ECB reference exchange rate as ECB open data. Provenance, bytes and sha256
for all nineteen files are in data/raw/MANIFEST.md. Companies House, needed for
the RQ2 bridge, is deliberately outside the Stage-0 set and is added at build.

## What Stage-0 changes about the design

1. Adopt the matched-window, volume-weighted price convention as the
   pre-specified default, and report 2021 with its GBP 4.91 convention spread
   rather than silently choosing a convention.
2. Treat the 2025 wedge as pending publication of the DESNZ 2025 report rather
   than estimating it. The rest of the 2025 panel (emissions, allocation, short
   position, EUA prices) is complete and usable.
3. Write the Northern Ireland control at aggregate altitude. Two activity codes
   cannot carry an installation-level claim.
4. Keep RQ3 exploratory with a stated minimum detectable effect. Two
   post-announcement years is not a design, it is a look.
5. The SPEC's status line records G1 as PASS from the earlier run. On this
   evidence it is MARGINAL, for the two named reasons, and the SPEC should be
   corrected.
