# UK-5 — Results

## STAGE 0 CONCLUSION: the 1 January 2009 Flood Re build-date cutoff is NOT resolvable in the public data on disk. The RDD is not identified. Per protocol, analysis stops at Stage 0 and the documented infeasibility is the result. Full reasoning: BLOCKERS.md.

Environment: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
(pandas 2.3.3, matplotlib 3.10.3). All EPC reads stream the register in place at
`02-datasets/data/raw/epc/`; nothing was copied.

Pipeline actually run (Stage 0 only, by design):

```
.venv/bin/python code/00_stage0_age_bands.py   # full-register enumeration (~21 GB streamed)
.venv/bin/python code/01_stage0_derived.py     # derived quantities + PPD tabulation
.venv/bin/python code/04_figures.py            # Figure 1
```

## Computed results

### Register scale (command: `code/00_stage0_age_bands.py`; outputs in `data/processed/`)

| Quantity | Value |
|---|---|
| Certificate rows streamed (certificates-2012..2026.csv) | 23,568,263 |
| Distinct `construction_age_band` values | 269 |

Per-file row counts are in `data/processed/stage0_summary.txt`.

### The band structure around the cutoff (command: `code/00_stage0_age_bands.py`; `data/processed/stage0_age_band_value_counts.csv`)

England and Wales band values and certificate counts (full list; of the 269
distinct values, 15 are these bands, 228 are exact 4-digit years, and 26 are
malformed or empty entries carrying 259 certificates in total — command:
`code/01_stage0_derived.py`):

| Band | Certificates |
|---|---|
| before 1900 | 2,099,103 |
| 1900-1929 | 3,236,554 |
| 1930-1949 | 2,884,776 |
| 1950-1966 | 3,739,231 |
| 1967-1975 | 2,559,894 |
| 1976-1982 | 1,277,799 |
| 1983-1990 | 1,332,642 |
| 1991-1995 | 795,799 |
| 1996-2002 | 971,472 |
| 2003-2006 | 765,826 |
| **2007-2011** | **496,112** |
| **2007 onwards** | **92,024** |
| 2012-2021 | 84,011 |
| 2012 onwards | 205,757 |
| 2022 onwards | 2,814 |

**1 January 2009 is not a band edge.** It is interior to '2007-2011' and to
'2007 onwards'. Nearest edges: 2007 and 2012. Certificates in bands whose
interval contains the cutoff: 588,136 (2.50% of the register)
(command: `code/01_stage0_derived.py`).

### The exact-year subset (commands: `code/00_stage0_age_bands.py`, `code/01_stage0_derived.py`; `data/processed/stage0_uprn_dedup_counts.csv`, `stage0_exact_year_by_transaction.csv`)

| Quantity | Value |
|---|---|
| Certificates carrying an exact 4-digit year | 3,024,190 |
| Certificates with exact year 2007/2008/2009 | 18,103 (0.077% of register) |
| ... of which `transaction_type = "new dwelling"` | 18,043 (99.7%) |
| Distinct UPRNs, exact build year 2007 | 4,960 |
| Distinct UPRNs, exact build year 2008 | 5,558 |
| Distinct UPRNs, exact build year 2009 | 6,601 |
| Distinct UPRNs, exact build year 2010 | 30,016 |
| Distinct UPRNs, exact build year 2011 | 63,702 |
| Distinct UPRNs, exact build year 2013 | 162,045 |
| Ratio 2011/2008 | 11.46 |
| Ratio 2013/2008 | 29.2 |
| Ratio 2009/2008 | 1.188 |
| Distinct UPRNs, band '2007-2011' | 468,946 |
| Distinct UPRNs, band '2007 onwards' | 86,621 |
| Exact-year share of observed 2007-2011 cohort values | 16.6% (110,837 of 666,404) |
| Eligible side of that subset (2007-2008) | 10,518 |
| Ineligible side (2009-2011) | 100,319 |

Interpretation (the identification failure): exact years come almost entirely
from certificates lodged at completion of a new dwelling, the published
register contains lodgements from 2012 onwards only ("Data has been published
from 2012 onwards" — get-energy-performance-data.communities.gov.uk guidance),
and homes re-assessed later receive the coarse band. The 11.46x step from
build year 2008 to 2011 is the publication window, not a construction cohort:
housebuilding contracted over 2008-2011. Any density, composition, or McCrary
diagnostic across the cutoff in this subset measures the register's publication
floor. The subset is unusable as a running variable.

### Land Registry PPD on disk (command: `code/01_stage0_derived.py`)

| Quantity | Value |
|---|---|
| `pp-2025.csv` rows | 216,863 |
| Transaction date range | 2025-01-01 to 2025-12-31 |
| New-build flag Y / N | 11,052 / 205,811 |

No 2008-2010 transactions exist on disk; and PPD's flag dates a new build's
first sale, not its completion, so even the full PPD cannot assign eligibility
at the threshold (see BLOCKERS.md §4).

## Figure

**Figure 1** (`figures/Figure_1_stage0_identification.png`; command:
`.venv/bin/python code/04_figures.py`; 300 dpi, colour-blind-safe palette,
identity never colour-alone).
*Caption:* Why the Flood Re regression discontinuity is not identified in the
public EPC register. Panel A: `construction_age_band` intervals spanning the
cutoff, with certificate counts from the full 23,568,263-row England and Wales
register (lodgements 2012-2026). The 1 January 2009 eligibility boundary
(dashed line) falls strictly inside 'England and Wales: 2007-2011' and
'England and Wales: 2007 onwards'; the nearest band edges are 2007 and 2012.
Panel B: distinct UPRNs whose certificate records an exact build year,
2003-2015, log scale. More than 95% of exact years near the cutoff are
new-dwelling certificates lodged at completion, and the register publishes
lodgements from 2012 onwards only (hatched region: build cohorts whose
construction-time lodgement predates that floor), so the series collapses left
of 2012 (build year 2008: 5,558 properties; 2011: 63,702; 2013: 162,045).
The apparent density around the cutoff is a publication-window artefact and
cannot serve as an RDD running variable.

## What was not computed, and why

No RDD estimates, no McCrary test, no bandwidth or placebo diagnostics, no
flood-zone joins, no outcome regressions: Stage 0 established that no credible
running variable exists in the data on disk, so estimates would be forced.
Environment Agency flood data was deliberately not downloaded — it conditions
the analysis but cannot repair the missing running variable. The honest output
of UK-5 is this documented infeasibility of a widely proposed design, plus the
precise data request that would unblock it (BLOCKERS.md, final section).
