# UK16 (CR-1) Stage-0 report

Paper: Arrears Without Possessions, how forbearance rewired the UK mortgage
distress pipeline 1990-2026. Candidate CR-1 from NEXT-WAVE-CREDIT.md.

First run 2026-07-20 (checks C1 to C6). Re-run and audited by the O4.8 gate on
2026-07-22, which reproduced C1 to C6 bit-identically, added checks C7 to C10,
fixed one parsing fault, and corrected the headline statistic. Machine-readable
copy in results/stage0.json; producing script code/00_stage0.py; raw data and
provenance in data/raw/MANIFEST.md.

## Verdict: PASS

The design exists in the data. All eleven pass-fail checks hold on real
downloaded files. Every number below was printed by code/00_stage0.py from the
raw files on disk; nothing is estimated, assumed or carried over.

Two things qualify the pass and are recorded as marginal flags rather than
failures. The headline compression factor is a range, not the single 4.49x the
2026-07-20 run advertised (a figure since retired), and it is shrinking year on year. RQ2, the Mortgage
Charter interrupted time series, is underpowered for modest effects and must be
reported with its minimum detectable effect attached. Neither changes whether
the paper can be written; both change what it may claim.

## What the O4.8 gate changed

1. Corrected the abstract-carrying statistic. The retired 4.49x figure divides England
   and Wales court repossessions by UK MLAR arrears cases, so its numerator and
   denominator cover different populations. Recomputed across every defensible
   numerator, denominator and comparison year, the compression factor ranges
   2.53x to 5.51x (C7). The scope-consistent figure, MLAR possessions over MLAR
   arrears cases, is 3.11x for 2024. The wedge is real in all twelve cells, so
   the finding survives; the single number did not.
2. Fixed a silent parsing fault in the MLAR workbook. The regulated
   arrears-stock cell at 2015 Q1 is stored as the string `(a)      131507`,
   a footnote marker glued to the value. The previous parser turned it into a
   blank and then summed it as zero, understating that quarter's arrears stock
   by 62%, 78,754 against the true 210,261. This never touched the headline,
   whose quarters are clean, but it corrupted the quarterly series used for the
   Charter power calculation. The parser now strips markers and prefers the
   published total row, cross-checked against the section sum in all 77
   quarters.
3. Measured what the earlier run asserted. C4 reported a 98.1% join and called
   the residual closable by a standard lookup. C9 shows it actually closes to
   100%, names the mechanism, and quantifies what a naive join would cost.
4. Wrote data/raw/MANIFEST.md, which the repository gitignore expects and which
   was missing; provenance had been recorded only in the root DATA-MANIFEST.md.

## C1. Funnel stages observable at court and LA level: PASS

Court CSV 333,095 rows, 91,485 of them mortgage actions, quarterly 1999 to
2026 Q1, 218 courts. LA CSV 528,532 rows, 144,698 mortgage, 2003 to 2026 Q1,
363 LA codes. All five funnel actions are present at both levels (Claims,
Outright_Orders, Suspended_Orders, Warrants, Repossessions) with
possession_type separating mortgage from landlord.

Episode event counts, mortgage, England and Wales:

| Stage | 2008-10 | 2022-25 |
|---|---|---|
| Claims | 311,705 | 76,894 |
| Outright orders | 148,600 | 35,313 |
| Suspended orders | 129,268 | 17,169 |
| Warrants | 230,741 | 45,859 |
| Repossessions | 91,861 | 13,598 |

Episode 1 (1990-92) is not in the court CSV, which starts in 1999. It is
carried by the open historical tables at C3. The court and LA files agree
exactly on national mortgage repossessions in 2009, 2024 and 2025, so the two
granularities are mutually consistent.

## C2. Severity-matched entry from MLAR: PASS

MLAR detailed long-run table 1.7 gives 77 quarterly columns, 2007 Q1 to
2026 Q1. All five percent-of-balance severity bands are present, plus an
in-possession line, in every sub-table. Forbearance shares are present as
published data (a temporary concession, a formal arrangement, neither), so the
design's forbearance measure exists quarterly from 2007 rather than needing to
be inferred. Lender-side flows are present: new possessions, possession sales,
possession stocks.

Real magnitudes, regulated plus non-regulated, from the published total rows:
new possessions 52,963 in 2009, 8,826 in 2019, 5,847 in 2023, 8,209 in 2024
and 9,418 in 2025. Arrears cases at end quarter 395,464 in 2009 Q2, 188,932 in
2023 Q4, 183,658 in 2024 Q4.

The section arithmetic was verified rather than trusted: sections A and B sum
to the published total in all 77 quarters for both the possessions and the
arrears-stock series, so no figure here double counts.

## C3. Historical splice for episode 1: PASS

Table 1300 (CML) is annual 1969 to 2013, 45 years: mortgages outstanding,
arrears at 6 to 12 months, arrears at 12 months or more, properties taken into
possession. Table 1301 is annual 1990 to 2013 mortgage claims and orders.

| Year | Arrears 6-12m | Arrears 12m+ | Possessions | Claims | Orders |
|---|---|---|---|---|---|
| 1990 | 123,100 | 36,100 | 43,900 | 145,350 | 103,508 |
| 1991 | 183,600 | 91,700 | 75,500 | 186,649 | 142,905 |
| 1992 | 205,000 | 147,000 | 68,600 | 142,162 | 126,881 |

Episode 1 is therefore fully coverable from open data at annual frequency:
arrears severity on a months basis, claims, orders and possessions.

## C4. Geography join to Census 2021 leverage: PASS

TS054 LTLA file holds 331 England and Wales authorities. Mortgaged-tenure share
ranges 10.44% to 39.97%, real cross-sectional variation for RQ3. MoJ LA codes
across the full window match TS054 at 91.4% (331 of 362 standard England and
Wales codes); codes active in 2024 and later match at 98.1% (320 codes). See
C9 for what happens to the residual.

## C5. The wedge exists at matched severity: PASS

Annual MoJ mortgage funnel:

| Year | Claims | Outright orders | Suspended orders | Warrants | Repossessions |
|---|---|---|---|---|---|
| 2009 | 93,533 | 44,856 | 38,039 | 77,461 | 32,457 |
| 2023 | 16,599 | 7,153 | 3,528 | 9,900 | 2,619 |
| 2024 | 23,138 | 9,827 | 4,768 | 12,355 | 3,481 |
| 2025 | 23,946 | 12,062 | 5,526 | 14,370 | 4,646 |

At matched arrears-stock exposure, MoJ repossessions per 1,000 MLAR arrears
cases were 82.1 in 2009 against 18.3 in 2024, a factor of 4.49. Claims per
1,000 arrears cases were 236.5 against 121.3. The paper's object is in the
data. The factor itself is scope-dependent, which C7 quantifies.

## C7. Scope robustness of the wedge: PASS

The compression factor recomputed over two numerators, two denominators and
three comparison years, twelve cells in total:

| Numerator / denominator | vs 2023 | vs 2024 | vs 2025 |
|---|---|---|---|
| MoJ court repossessions (E&W) / Q2 stock, retired convention | 5.18x | 4.50x | 3.14x |
| MoJ court repossessions (E&W) / mean 4Q stock | 5.51x | 4.51x | 3.15x |
| MLAR lender new possessions (UK) / Q2 stock | 3.79x | 3.11x | 2.53x |
| MLAR lender new possessions (UK) / mean 4Q stock | 4.02x | 3.12x | 2.53x |

Range 2.53x to 5.51x. Every cell exceeds 2x, so the wedge is not an artefact of
scope choice and C5 stands. But three things follow for the manuscript. The
scope-consistent figure is 3.11x, not the retired 4.49x, because MLAR possessions and MLAR
arrears cases cover the same population whereas the MoJ numerator does not.
The MoJ numerator is also narrower in kind, counting only court repossessions
and so excluding voluntary surrender and possession without court action, which
is exactly the margin forbearance pushes borrowers towards. And the choice of
comparison year moves the answer by more than the choice of source: on the
scope-consistent measure the factor falls from 3.79x (2023) to 3.11x (2024) to
2.53x (2025). The wedge is closing as rates normalise, so the headline must be
dated, and the paper should lead with the range and the trajectory rather than
a single number.

## C6. ITS windows around the institutional dates: PASS

Pre-Action Protocol (2008 Q4): 39 quarters before, 69 after. Possession
moratorium (2020 Q1): 84 before, 24 after. Mortgage Charter (2023 Q2): 97
before, 11 after. All exceed the 8-quarter minimum on both sides. The Charter
post-window is the thinnest and grows by one quarter per release.

## C8. Power for RQ2: reported, and it is the design's weak arm

Outcome: MoJ mortgage claims per 1,000 MLAR arrears cases, quarterly. Pre-window
2013 Q1 to 2023 Q1, 36 quarters after dropping the five COVID quarters
(2020 Q2 to 2021 Q2). Pre-window mean 30.0, trend -0.567 per quarter,
detrended residual standard deviation 7.98. Post-Charter window 2023 Q3 to 2026 Q1, 11
quarters, observed mean 30.7.

Minimum detectable level shift at 80% power and two-sided 5%: 6.74 claims per
1,000 arrears cases, which is 22.5% of the pre-Charter mean.

RQ2 can only detect a Charter diversion of roughly a fifth of the claims rate
or larger. A genuine but modest diversion would return a null here, and that
null would be uninformative unless the MDE is quoted beside it. This is a
constraint on what RQ2 may conclude, not a reason to drop it: the estimate and
its interval remain publishable, and the window grows by one quarter per
release. It is deliberately not scored as a pass-fail gate, because the
programme requires an MDE for every null and this is that MDE.

## C9. Join closure: PASS

The C4 residual is fully closable and the mechanism is now named. Seventeen
TS054 LTLAs are absent from MoJ 2024-and-later data, and they are exactly the
predecessor districts of the four 2023 reorganisation unitaries: Cumberland,
Westmorland and Furness, North Yorkshire and Somerset. Aggregating those 17
into 4 closes them with nothing left over.

The two remaining unmatched MoJ codes are not a reorganisation at all. They are
the 2025 re-codings of Barnsley (E08000038, formerly E08000016) and Sheffield
(E08000039, formerly E08000019), and both authorities report under old and new
codes within the same year. A naive join drops the successor rows and
undercounts Barnsley by 19.3% and Sheffield by 26.8% in 2025, which is 137 of
52,265 national mortgage claims in 2024 and later, 0.26%. Immaterial
nationally, material for those two authorities, and invisible unless checked.

With both fixes the 2024-and-later join reaches 100%.

## C10. Court-panel thinness for RQ3: PASS

135 of 218 courts record at least one mortgage repossession in 2022-25. Per
active court the median is 84 with an interquartile range of 46 to 129.5, and 3
active courts fall below 10 events across the whole episode. The court panel is
usable for RQ3, on about 135 units rather than 218, and the thin tail confirms
the SPEC's requirement for small-count inference with counts kept visible
alongside every rate.

## Caveats carried into G1 and G2

1. The compression factor must be quoted as a range with its scope stated,
   never as a bare 4.49x (retired), and it must be dated because it is falling.
2. Episode 1 is annual, not quarterly. The quarterly national series back to
   1987 sits in Commons Library SN04769, whose file host returns HTTP 403 to
   automated clients behind a Cloudflare bot check (verified 2026-07-20, no
   bypass attempted). A user-side browser download upgrades episode 1; the
   design does not depend on it.
3. Severity crosswalk: CML bands are months in arrears, MLAR bands are percent
   of balance. The era comparison at matched severity needs an explicit
   months-to-balance crosswalk with sensitivity bounds. G2 methods task.
4. Scope joints: MoJ series are England and Wales, CML table 1300 is UK, MLAR
   is UK regulated plus non-regulated. C7 shows this is not cosmetic, since it
   moves the headline from 3.11x to the retired 4.50x. Scope harmonisation is a named G2
   robustness axis.
5. Any code reading MLAR table 1.7 must strip footnote markers glued to values
   and prefer the published total rows, or it will silently zero cells.
6. MoJ CSVs are the 2026 Q1 vintage snapshot and 2026 is a partial year, one
   quarter. Possessions are the thin tail of the funnel, 13,598 events across
   2022-25, so all rate statements carry counts and small-count inference.
