# UK-42 Stage-0 gate: verdict PASS

Run 2026-07-23 by code/00_stage0.py (SEED=0) on real downloaded data; all
numbers below are printed by that script and stored in results/stage0.json.
Candidate INT-3 (WAVE3-ENERGY-INTL.md), selected as UK-42 (WAVE3-INDEX.md).

## Verdict

PASS. All five named identification checks succeeded on real data. The design
exists in this data: a harmonised horizon-limited cohort attrition estimand is
computable in all three jurisdictions, and one real vintage-horizon cell per
jurisdiction has been produced at overlapping horizons (2.9 to 4.5 years).
Thin points are listed at the end; none blocks G1 and none requires any
user-side action.

## Check 1. US: LBNL request-level compilation through 2025

- File: LBNL_Ix_Queue_Data_File_thru2025.xlsx (15,571,236 bytes, May 2026
  update), open download, no registration. Sheet 03 is request-level with
  codebook on sheet 04.
- 38,201 request rows. Status counts: withdrawn 24,221; active 8,513;
  operational 4,789; suspended 668; unknown 10.
- Headline reproduction (the Rand-et-al-style rates, Queued Up 2026 edition
  states 13 percent operational, 75 percent withdrawn, 10 percent active for
  capacity requesting 2000-2020): computed on the 2000-2020 Generation entry
  cohort (22,279 requests, 3,577 GW): operational 12.83 percent, withdrawn
  75.19 percent, active 10.66 percent. Maximum absolute deviation 0.7
  percentage points. Reproduced.

## Check 2. Ireland: ECP batch publications and contracted lists

- Six EirGrid publications downloaded open (cms.eirgrid.ie), plus both TSO
  contracted reports; see data/raw/MANIFEST.md.
- ECP-2.2 initial Category A list (November 2021): stated 85 projects and
  2,897 MW; word-position parser recovers 84 rows summing 2,880.4 MW (the
  first two projects share a row band under the page header; a G1 layout
  extractor closes this). The publication's own summary table parses exactly:
  85 applications, 2,897 MW.
- Status transitions are recoverable at project level, two independent ways:
  1. Within-batch restatement: the ECP-2.2 TSO Category A leg baseline (May
     2022, 28 projects) is restated in October 2024 with an explicit
     per-project Status column: Contracted 19, Energised 1, Live 2, Removed 2,
     Lapsed 4 (28 of 28 rows parsed).
  2. Cross-publication linkage: 21 of 84 initial-list facility names match the
     TSO contracted lists of 28 November 2025 (128 projects, each carrying its
     processing batch tag ECP-1 through ECP-2.5 and a signed date); 11 carry
     the ECP-2.2 tag.
- Batch depth confirmed across formats: ECP-2.3 (June 2023) summary 61
  Category A projects, 2,499.8 MW (74 rows parsed including further category
  lists); ECP-2.5 (January 2025) 65 projects, 4,509 MW, all 65 rows parsed.
- Contracted-by-batch tally (28 Nov 2025): ECP-2.3 30, ECP-2.4 24, ECP-2.1
  22, ECP-2.2 18, ECP-1 7, ECP-2.5 3, plus non-GPA and capacity-auction
  routes.

## Check 3. GB: UK-22 TEC snapshot panel (owned)

- tec_panel.parquet loads: 7 snapshots (2023-02-14 to 2026-07-17), 11,801
  snapshot rows, 2,198 distinct projects; 953 projects in the first snapshot
  rising to 2,070 in the last.
- Entry (first appearance), exit (disappearance without Built) and connection
  (Built) are all observable. First-seen cohort outcomes by the final
  snapshot: the 2023-02-14 stock cohort has 54 exits, 358 Built, 541 still
  queued; the 2023-12-08 entrant cohort (486 projects) has 42 exits, 12
  Built, 432 still queued.

## Check 4. Institutional coding table

Drafted in SPEC.md across the three regimes (GB pre-reform first come first
served versus Gate 2; US Order 2003 serial versus Order 2023 first-ready
clusters; Irish annual capped batches), citing CRU/20/060 and successor ECP
decisions (as cited inside the downloaded SO publications), FERC Order No.
2023 and 2023-A, the Ofgem TMO4+ connections-reform decision with CUSC
CMP434/435, and the LBNL codebook for US register semantics. Full citation
verification is a G1/G3 item as usual.

## Check 5. The common estimand, instantiated

A_j(v, h): share of vintage-v entered capacity (companion: projects) exited
without connection by queue age h; C_j(v, h): share connected; still-queued
censored. Register crosswalk stated in SPEC.md. Real cells computed today:

- US, vintage 2021, h about 4.5 years (end-2025): n = 3,124 requests, 577.3
  GW; A = 58.7 percent of capacity withdrawn; C = 1.8 percent operational;
  39.5 percent censored active or suspended.
- IE, ECP-2.2 TSO Category A leg (window closed September 2021), h about 3.1
  years (October 2024 restatement): n = 28; A = 21.4 percent removed or
  lapsed; C = 3.6 percent energised; 75.0 percent censored (contracted or
  live).
- GB, first-seen 2023-12-08 entrant cohort, h about 2.9 years (final
  snapshot): n = 486; A = 8.6 percent exited without Built; C = 2.5 percent
  built; 88.9 percent censored.

These cells already exhibit the paper's motivating pattern (attrition timing
and mass differ sharply across designs) while illustrating exactly the
pre-specified attacks: the US cell is capacity-based and the IE/GB cells
project-based at Stage-0 (the atlas computes both bases everywhere at G1),
and the horizons are near but not identical (matched-vintage alignment is the
G1 harmonisation job).

## Thin points named (none gating, no user-side action needed)

1. Irish DSO leg: the ESB Networks statistics page loads but its per-project
   list files were not resolved to direct URLs this session (script-driven
   page). The TSO leg carries Stage-0; the DSO leg (the majority of Category
   A projects by count) is a G1 scraping item on the same open site.
2. Irish TSO-leg cohorts are small (28 projects for ECP-2.2); the Irish arm
   aggregates across at least five batches (ECP-1 through ECP-2.5, plus GSS)
   at G1, and project-count confidence intervals will be reported.
3. The Nov 2021 full-batch parse recovers 84 of 85 rows; complete recovery
   and the remaining batch publications (ECP-1, ECP-2.1, ECP-2.4, GSS-1,
   GSS-2, plus the May 2025 ECP-2.5/2.5.1 restatement already on disk) are G1
   enumeration items; their existence is verified by the contracted-list
   processing tags and the EirGrid publications index.
4. GB horizons are short (panel starts 2023-02) and early-cohort exits are
   few (54 of 953 at 3.4 years); GB claims stay horizon-limited as
   pre-specified, and the REPD panel supplies the longer-history GB context.
5. Access note: the LBNL page HTML sits behind a Cloudflare check for
   non-browser clients; the page was read in a real browser and the file link
   used directly. No account, no wall and no challenge was bypassed anywhere;
   every file above is a plain public download.

## Independent verification (same day, second gate pass)

A second gate pass on 2026-07-23 re-ran code/00_stage0.py from scratch on the
files on disk: every printed number above reproduced exactly (all five gate
inputs true). All nine raw-file sha256 values were recomputed independently
with shasum -a 256 and match results/stage0.json. The first-pass MANIFEST.md
had transcribed the console-truncated 16-character hash prefixes with
incorrect tails; MANIFEST.md now carries the full verified hashes. The script
inventory was also fixed to exclude MANIFEST.md itself from the raw-file
inventory. No computed number changed.

## Next step

G1: full harmonised panel build (all LBNL vintages by region and technology;
complete Irish batch enumeration including the DSO leg; UK-22 panel consumed
with documented semantics), the definitional crosswalk table, and both
capacity and project bases for every cell.
