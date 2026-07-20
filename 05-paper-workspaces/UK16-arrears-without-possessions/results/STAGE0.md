# UK16 (CR-1) Stage-0 report, run 2026-07-20

Verdict: PASS. The design exists in the data. All eight named identification
checks passed on real downloaded files (code/00_stage0.py; machine-readable
copy in results/stage0.json). Every number below was printed by the script
from the raw files in data/raw/.

## C1. Funnel stages observable at court and LA level: PASS

- Court CSV: 333,095 rows (91,485 mortgage), quarterly 1999-2026Q1, 218
  courts. LA CSV: 528,532 rows (144,698 mortgage), 2003-2026Q1, 363 LA codes.
- All five funnel actions present at both levels: Claims, Outright_Orders,
  Suspended_Orders, Warrants, Repossessions, with possession_type separating
  Mortgage from landlord actions.
- Episode event counts (mortgage, England and Wales):
  - 2008-10: claims 311,705; outright orders 148,600; suspended orders
    129,268; warrants 230,741; repossessions 91,861.
  - 2022-25: claims 76,894; outright orders 35,313; suspended orders 17,169;
    warrants 45,859; repossessions 13,598.
- Episode 1 (1990-92) is not in the court CSV (starts 1999); it is carried by
  the open historical tables (C3).

## C2. Severity-matched entry from MLAR: PASS

- MLAR detailed long-run table 1.7: 77 quarterly columns, 2007Q1 to 2026Q1.
- Arrears severity bands present in all sub-tables (1.5-2.5, 2.5-5, 5-7.5,
  7.5-10, 10 plus percent of balance, and an in-possession line).
- Forbearance shares present (percent of arrears cases with a temporary
  concession, a formal arrangement, or none): the design's forbearance
  measure exists as published data, quarterly, from 2007.
- Lender-side possession flows present: new possessions, possession sales,
  possession stocks.
- Real magnitudes (regulated plus non-regulated): new possessions 52,963 in
  2009 vs 5,847 in 2023 and 8,209 in 2024; arrears cases at end quarter
  395,464 (2009Q2) vs 183,658 (2024Q4).

## C3. Historical splice for episode 1: PASS

- Table 1300 (CML): annual 1969-2013, 45 years, arrears at 6-12 months and 12
  months plus, and properties taken into possession. 1990: 123,100 in 6-12
  month arrears, possessions 43,900. 1991: 183,600 and 75,500. 1992: 205,000
  and 68,600.
- Table 1301: annual 1990-2013 mortgage claims and orders. 1990: claims
  145,350, orders 103,508. 1991: 186,649 and 142,905. 1992: 142,162 and
  126,881.
- Episode 1 is therefore fully coverable from open data at annual frequency:
  arrears severity (months basis), claims, orders, possessions.

## C4. Geography join to Census 2021 leverage: PASS

- TS054 LTLA file: 331 England and Wales authorities; mortgaged-tenure share
  ranges 10.4% to 40.0% (real cross-sectional variation for RQ3).
- MoJ LA codes (all years) match TS054 codes at 91.4% (331 of 362 standard
  E and W codes); codes active in 2024+ match at 98.1%.
- The shortfall is the 2023 local government reorganisation plus pre-2019
  predecessor codes; a standard ONS LTLA lookup closes it (G1 task, named in
  DATA-MANIFEST.md).

## C5. The wedge exists at matched severity: PASS

- Annual MoJ mortgage funnel: 2009 claims 93,533 and repossessions 32,457;
  2024 claims 23,138 and repossessions 3,481; 2025 claims 23,946 and
  repossessions 4,646.
- Severity-matched margin (MoJ repossessions per 1,000 MLAR arrears cases at
  mid-year stock): 82.1 in 2009 vs 18.3 in 2024.
- Compression factor 4.49x: possessions per arrears case in the rate-shock
  era are less than a quarter of the 2009 rate. The paper's object is in the
  data, not just the narrative.

## C6. ITS windows around the institutional dates: PASS

- Pre-Action Protocol (2008Q4): 39 quarters before, 69 after.
- Possession moratorium (2020Q1): 84 before, 24 after.
- Mortgage Charter (2023Q2): 97 before, 11 after.
- All exceed the 8-quarter minimum on both sides; the Charter post-window (11
  quarters) is the thinnest and grows one quarter per release.

## Caveats carried forward (honest, none verdict-changing)

1. Episode 1 depth is annual, not quarterly. The quarterly national series to
   1987 lives in Commons Library SN04769, whose file host is behind a
   Cloudflare bot check for automated clients (403 to curl, verified
   2026-07-20; no bypass attempted per programme rules). A user-side browser
   download upgrades episode 1 from annual to quarterly; the design does not
   depend on it.
2. Severity crosswalk: CML bands are months-in-arrears counts, MLAR bands are
   percent-of-balance. The era comparison at matched severity requires an
   explicit months-to-balance crosswalk with sensitivity bounds (G2 methods
   task; flagged in SPEC guardrails).
3. Scope joints: MoJ series are England and Wales; CML Table 1300 is UK; MLAR
   is UK regulated plus non-regulated. Scope harmonisation is a named G2
   robustness axis, not a Stage-0 defect.
4. MoJ CSVs are the 2026Q1 vintage snapshot; possessions are the thin tail
   (13,598 events in 2022-25), so all rate statements will carry counts and
   small-count inference.
