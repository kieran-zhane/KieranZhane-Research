# UK-5 — Blockers

## STAGE 0 VERDICT (17 Jul 2026): NOT IDENTIFIED — the 1 January 2009 Flood Re cutoff CANNOT be resolved as a running variable from the public data on disk. The RDD is infeasible, and the documented infeasibility is the paper's finding. Work stops here per protocol.

The entire design rests on observing build date across the 1 Jan 2009 boundary
(homes built before it are Flood Re-eligible; homes built from it are
permanently ineligible). Stage 0 tested whether any public source on disk
resolves that boundary. It does not, for four independent reasons, each computed
from the full 23,568,263-certificate EPC register
(`code/00_stage0_age_bands.py`, `code/01_stage0_derived.py`; all numbers in
RESULTS.md).

### 1. The 2009 boundary is interior to every EPC age band that reaches it

`construction_age_band` takes 269 distinct values; the England and Wales band
set is: before 1900, 1900-1929, 1930-1949, 1950-1966, 1967-1975, 1976-1982,
1983-1990, 1991-1995, 1996-2002, 2003-2006, **2007-2011**, **2007 onwards**,
2012-2021, 2012 onwards, 2022 onwards. **1 January 2009 is not a band edge.**
It falls strictly inside '2007-2011' (496,112 certificates) and inside the
earlier-vintage '2007 onwards' (92,024). The nearest band edges are 2007 and
2012. A sharp RDD on banded build age is therefore not identified: 2.50% of the
register (588,136 certificates) sits in bands whose interval contains the
cutoff, and within those bands eligibility is unobservable.

### 2. The exact-year subset is a publication-window artefact, not a running variable

3,024,190 certificates carry an exact 4-digit build year instead of a band, but
99.7% of those near the cutoff (build years 2007-2009) are `new dwelling`
certificates lodged at completion — and the published register contains
lodgements **from 2012 onwards only** (platform statement: "Data has been
published from 2012 onwards",
get-energy-performance-data.communities.gov.uk/guidance/data-limitations).
Construction-time certificates for the 2007-2011 cohorts were lodged 2007-2011
and are therefore absent; those homes re-enter the register only via later
RdSAP re-assessment, which records the coarse band, destroying the year.
Computed consequences (distinct UPRNs): build year 2008 = 5,558; 2009 = 6,601;
2011 = 63,702; 2013 = 162,045. The 2011/2008 ratio of 11.46 (2013/2008: 29.2)
is impossible as a cohort density — housebuilding fell over 2008-2011 — and is
instead the lodgement window. Exact years cover only 16.6% of observed
2007-2011 cohort values (110,837 of 666,404), tilted 10,518 (2007-08) against
100,319 (2009-11), with selection on an unobservable (late lodgement of a
construction certificate). Density, composition, and McCrary diagnostics in
this subset measure the register's publication floor, not behaviour at the
Flood Re threshold. See `figures/Figure_1_stage0_identification.png`.

### 3. A fuzzy/cohort design at the nearest band edges (2007 or 2012) is not defensible

- **2012 edge** ('2007-2011' vs '2012 onwards'/'2012-2021'): both sides are
  ineligible. Zero first stage for Flood Re; identifies nothing about the
  scheme.
- **2007 edge** ('2003-2006' vs '2007-2011'): the left side is entirely
  eligible, but the right side mixes roughly two eligible build years
  (2007-2008) with three ineligible ones (2009-2011) in proportions the data
  cannot supply — estimating the first-stage jump in P(ineligible) requires the
  within-band build-year distribution, i.e. exactly the running variable that
  is missing (the 16.6% exact-year subset in §2 is selected and cannot stand in
  for it). The 2007 edge additionally coincides with the April 2006 Part L
  building-regulation uplift, which is why RdSAP draws a band edge there:
  any outcome discontinuity at 2007 conflates insurance eligibility with
  construction-standard vintage, the very confound the 2009 design was meant to
  difference out. EPC/HIP introduction (2007-08) changes the measurement regime
  at the same margin. Conclusion: the fuzzy variant conflates the Flood Re
  cutoff with a different (2007) regulatory date and an unknown first stage;
  it is not a defensible identification of the Flood Re effect.

### 4. No other public source supplies the running variable

- **Land Registry PPD**: on disk, only `pp-2025.csv` (216,863 transactions,
  all dated 2025; new-build flag Y = 11,052). No 2008-2010 transactions on
  disk. Even the full PPD gives the *first-sale date* of a new build, not the
  build-completion date; completion-to-sale lags straddle 1 Jan 2009 and
  misclassify treatment precisely at the threshold, and resold existing stock
  (the sample carrying post-2015 outcomes) has no build date in PPD at all.
  The UK HPI file on disk is area-level index data with no build dates.
- **VOA CTSOP4.1** (build-period tables added May 2026) is published at
  LSOA/MSOA aggregate level only; whatever its band edges, it cannot supply a
  property-level running variable. (Its edges are worth checking for a separate
  *area-exposure* design; that is a different paper, not this RDD.)
- Address-level build dates exist (VOA property attributes, insurer databases,
  CORE/NHBC records) but none is public.
- Scotland's EPC register is separate (not on disk); immaterial to the verdict
  for England and Wales.

### What would unblock the design (documented data request, not a workaround)

The 2008-2011 lodgement archive previously distributed via
epc.opendatacommunities.org (superseded 30 May 2026 by
get-energy-performance-data.communities.gov.uk, which publishes 2012+ only)
would restore date-resolved new-dwelling lodgements spanning the cutoff. Even
then the window is asymmetric by construction: EPCs became mandatory for new
dwellings in England and Wales on 6 April 2008, so completions before ~April
2008 carry no construction-time certificate and any bandwidth reaching further
left than that is structurally uncovered. The best conceivable public-data
design is a narrow-bandwidth (roughly ±8 months) lodgement-date RDD inside
Apr 2008-Sep 2009, and it requires data MHCLG no longer publishes. Requesting
that archive is a user-level action; nothing on disk substitutes for it.

## Superseded blocker

- ~~EPC bulk register requires GOV.UK One Login registration~~ — resolved
  before this session; the register (certificates-2012..2026.csv, 23,568,263
  rows) is on disk at `02-datasets/data/raw/epc/` and was read in place.
