# UK-34 v2 attack run, ANALYST record

Run 2026-08-06 under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md` against
`attacks/ATTACK-REGISTER-V2.md`. Code: `code/v2/` (`lib.py`, `arm_table.py`,
`attacks.py`, `run_all.py`). Machine-readable output: `results/v2_results.json`.
Shared venv python, SEED = 0, deterministic. No git commands. Public data only.

Order was mandatory and was followed: both positive controls for all seven
attacks were built and run BEFORE any attack was run on the real data. No
control was altered after seeing its result. Attacks failing either control
are reported as INADMISSIBLE and their real-data verdict is NOT reported.

## Headline

Three of seven registered attacks are admissible. Of those three, two return
OVERTURNED and one SURVIVES. Four attacks (A1, A4, A5, A7) failed the
two-sided control gate and are deleted from the register with their claims.

| attack | claim | claim-false control | claim-true control | admissible | real verdict |
|---|---|---|---|---|---|
| A1 | K1 two-of-five census | WEAKENED (needs OVERTURNED) | NO_REGISTERED_STATE (needs SURVIVES) | NO | not reported |
| A2 | K2 horizon is the unique separator | OVERTURNED | SURVIVES | YES | OVERTURNED |
| A3 | K3 5 of 5 chart-only | OVERTURNED | SURVIVES | YES | OVERTURNED |
| A4 | K4 chart does not resolve its ordering | WEAKENED (needs OVERTURNED) | WEAKENED (needs SURVIVES) | NO | not reported |
| A5 | K5 both legs below MDE floors | OVERTURNED | 175/200, needs 190 | NO | not reported |
| A6 | K6 CBES leg is a replication | OVERTURNED | SURVIVES | YES | SURVIVES |
| A7 | K7 forward register dates | OVERTURNED | OVERTURNED (needs SURVIVES) | NO | not reported |

## The shared object

`data/processed/arm_table.csv`, built once by `code/v2/arm_table.py`. 65 rows,
48 confirmed by the independent extractor. Row set derived from the documents'
own caption objects (no typed list). Two extractors, both recorded in the
output: E1 `fitz_blocks` (PyMuPDF block assembly, whitespace normalisation)
builds the rows; E2 `char_geom` (character bounding boxes reassembled into
lines by y-banding with an independent space-insertion rule, NFKD fold, dash
and ligature mapping, casefold) re-confirms every anchor. This answers the
register's NOTE ON THE U4 DEFECT: the anchor check does not use the pipeline
that produced the string. E2 shares only the glyph-to-unicode layer with E1;
no second PDF library exists in the venv and installs are not permitted.

Minimum published calendar node at sector-or-finer resolution, confirmed rows:

| exercise | minimum node year |
|---|---|
| ECB 2022 CST | 2024 |
| BoC/OSFI pilot | 2020 |
| APRA CVA | 2030 |
| Fed pilot CSA | none published |
| CBES | none published |

CBES publishes no calendar year on any of its projection arms: its sectoral
object is a thirty-year cumulative quantity and its horizon is stated in
relative years ("Cumulative thirty year impairment rate ... minus year 0
impairment rate", Chart 4.4, page 43). This is a property of the publication,
recovered from the document, and it is what breaks A1's controls below.

## Control results, attack by attack

### A1 (K1). INADMISSIBLE. Both controls fail.

Claim-false control, as registered: BoC/OSFI's earliest numeric node year set
to 2023, every other field untouched. Registered requirement OVERTURNED, that
is a maximum admitted count of at least 3 over the 18-cell lattice. Computed
maximum count 2, minimum 1, so the control returns WEAKENED.

Claim-true control, as registered: Fed, BoC/OSFI and APRA arms pushed to node
year 2040, aggregate resolution, not level-anchored. Registered requirement
SURVIVES with count 2 in 18 of 18 cells. Computed maximum count 1, minimum 0.
No registered state is reached.

Cause, stated because it is a fact about the documents rather than about the
code: the lattice can never reach 3 because only two of the five exercises
have any elapsed calendar node at any resolution, and neither of them is CBES.
The maximum count of 2 is attained by {ECB, BoC/OSFI}, not by {CBES, ECB}.
K1's OVERTURNED state is therefore unreachable by construction, which is the
defect class this protocol exists to catch. K1 is dropped.

### A2 (K2). ADMISSIBLE under the threshold reading. Real verdict OVERTURNED.

Property table: `data/processed/a2_property_table.csv`, nine non-horizon
properties, all read from the documents or `MANIFEST.md`: publication year,
page count, participating institutions, bottom-up submission present, finest
published resolution, outputs level-anchored, NGFS scenario vintage,
jurisdiction is European, file size in bytes.

Claim-false control: the property "jurisdiction is UK or euro area" added.
N_rival 2, verdict OVERTURNED, as required.
Claim-true control: seed-0 permutation of each property's own values,
redrawing until no property reproduces the partition; accepted on the first
draw. N_rival 0, verdict SURVIVES, as required.

REAL: N_rival = 1 of 9 properties tested. The rival is
`jurisdiction_is_european` (CBES and the ECB True, Fed, BoC/OSFI and APRA
False), which reproduces the {CBES, ECB} partition exactly. Analytic chance
rate 1 / C(5,2) = 0.100; expected chance separators 0.9 on nine properties.
OVERTURNED. The register's pre-committed fallback for K2 is adopted verbatim:
"horizon is sufficient to reproduce the partition, and at n = 5 no property
can be identified as uniquely responsible", with N_rival = 1 reported. The
exclusivity wording is removed.

### A3 (K3). ADMISSIBLE. Real verdict OVERTURNED.

Claim-false control: the 22 ECB Chart 14 values rendered to a one-page PDF
with a real text layer. Detected, 22 qualifying rows, OVERTURNED as required.
Claim-true control: the same 22 values rendered as an image-only bar chart
with the sector labels present as text and no numeric values in the text
layer. 0 qualifying tables, SURVIVES as required.

Implementation note recorded as a deviation below: PyMuPDF `find_tables()`
alone failed the claim-false control (a text-layer table without ruling lines
is invisible to it), so the extractor was made the union of `find_tables()`
and the register's own row-level definition applied to E2's reconstructed
lines, requiring a contiguous block of at least three qualifying rows. The
controls were then re-run unchanged and both passed. The control was never
adjusted.

REAL: 7 qualifying in-document objects, 1 of them from `find_tables()` and 6
from the block scanner, so the verdict is the same under the strictest
reading. Landing-page arm: 5 parent pages fetched, 4 returned HTTP errors,
1 (bankofcanada.ca) returned 200 with 0 links ending in .csv, .xlsx, .xls,
.zip or .json, so arm (ii) contributes 0. OVERTURNED on arm (i).

Evidence, reported in full because the verdict turns on it: the single
`find_tables()` hit is the ECB report's annex NACE concordance (page 56, 12
qualifying rows, "A01 Crop and animal production ..."); the block-scanner hits
are the ACPR annex NACE concordance (page 58, 10 rows) and five prose passages
in the ECB and Fed reports that name sectors alongside numeric codes. None of
the seven is a machine-readable sectoral projection table. The registered
falsification condition does not distinguish concordance annexes from
projection tables, and the condition is met, so the verdict is OVERTURNED as
registered. K3 as worded is dropped; what the evidence supports is the
narrower statement that no exercise published its sectoral projection VALUES
in machine-readable form, which is a different claim and needs its own attack.

### A4 (K4). INADMISSIBLE. Both controls fail.

Geometry, derived from the chart rather than chosen: calibration residual
0.1342 bp, smallest printed axis increment g = 100 bp, so the registered grid
is {0.067, 0.134, 0.268, 0.537, 1.073, 2.146, 50.0} bp.

Claim-false control, uniformly spaced 22 values over the real range: stability
1.000 at every grid point below 50 bp and 0.191 at 50 bp, so j_star = 50.0 bp
exactly, and the near-tie count is 21. Registered OVERTURNED requires
j_star > 0.5g = 50 bp strictly, or a 22-sector near-tie count of 0. Neither
holds; the control returns WEAKENED.

Claim-true control, four pairs separated by 0.3 bp with the remaining values
well spaced: stability 1.000 below 50 bp, 0.202 at 50 bp, j_star = 50.0 bp,
near-tie count 21. Registered SURVIVES requires j_star <= 0.25g = 25 bp. The
control returns WEAKENED.

Cause: the registered grid's largest point is exactly 0.5g and its next
largest is 2.146 bp, so j_star is either at most 2.146 bp or exactly 50 bp.
OVERTURNED then requires the nine-section ordering to survive plus or minus
50 bp jitter, and SURVIVES requires it to break below 2.146 bp. Neither the
claim-false nor the claim-true case can reach its required state. K4 is
dropped, and with it the 0.358-against-0.95 certificate statement as a claim.

### A5 (K5). INADMISSIBLE. Claim-true control fails its own registered rule.

Grid enumerated with `itertools.product` over aggregation rule (mean, median),
realisation variable, window and realisation resolution, with resolutions read
from the files: 9 EBA NACE sections present at both dates and mapped by the
ECB concordance, plus every leave-one-out subset; 4 Eurostat activity
groupings, plus every leave-one-out subset; and UK-8's own parameter grids on
disk for the CBES leg. Exact two-sided alpha 0.05 critical absolute Spearman
rho by full enumeration of n! at n <= 10.

Claim-false control: at the primary cut n = 9, the realisation replaced by a
rank vector with summed squared rank differences of exactly 16.0, giving
rho = 0.8667 against a critical of 0.700. Maximum ratio 1.2381, OVERTURNED as
required.

Claim-true control: 200 seed-0 permutations of the realisation at the primary
cut, single-cut decision rule each time. SURVIVES in 175 of 200, share 0.875.
The register requires at least 190 of 200 and states that below that "the
decision rule is mis-calibrated and the attack is deleted". Deleted.

Cause: the WEAKENED boundary of 0.850 times the exact critical is 0.595 at
n = 9, and the exact two-sided permutation probability of |rho| >= 0.595 at
n = 9 is 0.0968, so roughly one permutation in ten trips the WEAKENED state
under the null. Expected survivals are 180.6 of 200 against a requirement of
190, so the registered rule cannot meet its own calibration test whatever the
draw. The rule is not a 5 per cent rule. K5 is dropped.

### A6 (K6). ADMISSIBLE. Real verdict SURVIVES.

Claim-false control: the recomputation pointed at UK-8's stored result file.
Read set `redteam_baseline_family_rho.csv`, which matches the forbidden
pattern *rho*, so OVERTURNED on the read-set test alone; the number agreed
exactly (-0.321, difference 0.0000), which is precisely why the read-set test
and not the numeric test has to do the work. As required.

Claim-true control and REAL run, the same computation: recomputed entirely in
process from two primitive inputs under an audit hook wrapping `builtins.open`,
`pandas.read_csv` and `numpy.load`. Read set is exactly
`cbes_chart44_sectoral.csv` and `insolvency_cbes_sector_quarter.csv`, two
paths, no forbidden reads. Recomputed levels rho = -0.3214 on n = 7 against
UK-8's published -0.321, absolute difference 0.0004, inside the registered
tolerance of 0.005. SURVIVES. K6 stands.

### A7 (K7). INADMISSIBLE. Claim-true control fails.

Classifier as registered: every 2019-2060 year token in the full text, a
200-character window either side, a projection unit from the exercise's own
vocabulary required, publication and citation markers excluded, minimum taken
at sector-or-finer resolution.

Claim-false control: the synthetic APRA sentence "Figure 12a reports
annualised loss rates by ANZSIC division for 2024 of 0.42 per cent" appended.
APRA's classified minimum falls to 2024. OVERTURNED as required.

Claim-true control: a sentence with a year in range and no projection unit
("the 2024 review of the assessment methodology") appended instead.
Registered requirement SURVIVES. Computed: OVERTURNED, because the unmodified
corpus already fires. BoC/OSFI's classified minimum is 2019, on the caption
"Chart 1: credit exposures in scope, by sector (2019)", which carries a sector
token, a year in range and percentage numbers, and APRA's is 2025 on a
physical-risk lending-loss passage. The classifier cannot return SURVIVES on
this corpus, so its SURVIVES state is unreachable and A7 cannot discriminate.

Note that the classified minima are portfolio-composition and narrative
passages rather than published projection nodes, which is exactly why the
control gate rather than the verdict is the right place to stop. K7 is dropped
as untested; the forward dates remain in the paper only as a description of
the arm table (BoC/OSFI 2030, APRA 2030, Fed no calendar node), not as a
tested claim.

## Deviations from the register

1. A3 table extractor. The register says "a deterministic table extractor".
   PyMuPDF `find_tables()` alone failed the registered claim-false control, so
   the extractor is the union of `find_tables()` and the register's own
   row-level definition ("at least 3 rows, each row containing a sector label
   and a numeric cell") applied to extractor E2's reconstructed lines, with
   the rows required to form a contiguous block. The controls were re-run and
   both passed. The real verdict is unchanged under `find_tables()` alone
   (count 1). No control was modified.
2. A2 split space. The register says "every threshold or every binary split".
   Both readings were implemented. The arbitrary-binary-split reading is
   INADMISSIBLE by the register's own claim-true control: page count,
   participant count and file size are all-distinct on five exercises, so some
   subset of values reproduces any 2/3 partition, and 1,000 seed-0 permutation
   draws all reproduced the partition, making the claim-true control not
   constructible. The threshold reading is used for ordered numeric properties
   and binary splits for unordered categorical ones. Both readings are in
   `results/v2_results.json`.
3. Independent extractor. The register requires a second extractor and a
   second normalisation for anchor checking. No second PDF library is
   installed and installs are not permitted, so E2 is a character-geometry
   reassembly with independent line banding, space insertion and
   normalisation. The glyph-to-unicode layer is shared with E1. Recorded as a
   partial independence, not full independence.
4. Arm-table node years. The register defines the node year as taken "from
   axis labels or interval endpoints". Implemented geometry-first: detected
   chart year axes, then horizon phrases in the caption window, then None.
   Arms whose horizon is published only in relative years get None, which is
   what CBES and the Fed sectoral and portfolio arms return.
5. A5 CBES cells. The register says the level sets come from "the pipeline's
   own parameter dictionaries". UK-8's robustness grids on disk (baseline
   family, mapping grid, window grid, leave-one-out) were included as CBES-leg
   cells, which is the more adverse reading. This is recorded because it goes
   beyond UK-34's own `05_confront.py`. A5 is inadmissible in any case.
6. A1, A4, A5 and A7 real-data verdicts were computed by the code but are not
   reported here or in the structured return, per the protocol's rule that an
   attack failing either control is reported as inadmissible rather than by
   its result.

## Consequence for the paper

K1, K4, K5 and K7 are dropped for want of a failable attack, and the protocol
records each as an honest limitation rather than a finding. K2 and K3 are
OVERTURNED as worded; K2 falls back to the pre-committed weaker statement, K3
needs re-wording around projection VALUES and a new attack written by an
ADVERSARY, not by this ANALYST. K6 survives cleanly.

What is left standing without a new registration round is one replication
result and one fallback. The register's own ladder note said Journal of
Financial Stability required A1 and A3 both to survive cleanly; neither did.
