# UK18 (CR-3) code

Shared venv: `_shared-credit-data/.venv/bin/python`. No extra packages; `requests` is absent
from the venv so all HTTP uses stdlib urllib. SEED=0 throughout; every script is
deterministic and re-running reproduces its JSON byte for byte.

## Pull and gate (Stage 0, already run)

1. `01_pull_gazette.py` - Gazette open Atom feed. Year totals (2450/2461/2451), bulk census
   2450 and 2461 for 2022-01-01..2026-07-19, 2452 winding-up orders top-up
   2025-01-01..2026-07-19 (2022-2024 orders already in `_shared-infrastructure`).
   Fair use: 4.0 s delay, identifiable User-Agent. About 25 minutes.
2. `03_fetch_notice_sample.py` - per-notice full-text XML for a seeded stratified sample,
   because the feed snippet truncates at 201 characters, before the petitioner name.
   SEED=0. About 25 minutes.
3. `02_pull_insolvency_service.py` - Insolvency Service June 2026 company insolvency
   statistics (long-run CSV, data tables, record-level zip). Independent of 1 and 2.
4. `00_stage0.py` - the Stage-0 identification checks. Writes `results/stage0.json`;
   `STAGE0.md` is the human-readable verdict.

Two extractor generations are kept deliberately. v1 handles only the England and Wales
notice template; v2 adds the Scottish sheriff-court and Northern Ireland templates and the
bare-parenthetical company number used by the modern London and Belfast Gazette layout. v2
is the parser the census is built with: v1 recovers the petitioner from 85.7 per cent of
2022-2026 notices against v2's 99.3 per cent, and 84 per cent of v1's failures are Scottish
notices. v1 is retained only so that gap stays measurable and cannot be reintroduced
unnoticed, and `12_attack.py` rebuilds the whole headline on v1 labels to price it.

## G1/G2 pipeline (run in this order)

- `uk18lib.py` - shared extractors (v1 and v2), the creditor-type classifier, the
  census-observable strata functions, and the survey estimators (Wilson, stratified design
  estimate, Jeffreys-prior Monte Carlo post-stratification, Manski bounds, MDE).
- `10_build_panel.py` (87 s) - builds the two measurement layers and states the coverage:
  L1 the 24,688-notice census at feed level with census-observable strata, L2 the 360
  labelled full texts. Writes `data/processed/census_petitions.parquet`,
  `labelled_sample.parquet`, `orders_census.parquet`, `official_compulsory.parquet` and
  `results/panel.json`.
- `11_headline.py` (0.4 s) - NAMES the abstract-carrying statistic and computes it three
  ways (unweighted pooled sample, year-stratified design, post-stratified on the census
  template). Writes `results/headline.json`. This script is written before `12_attack.py`
  and the statement of the statistic is fixed in its docstring.
- `12_attack.py` (38 s) - the G2 confound attack. Attack A composition (level
  decomposition, the CIGA taper base year, the pre-COVID anchor and its day-clustering
  check, firm sector and age standardisation, jurisdiction standardisation, and the joint
  least-favourable cut). Attack B parser and coverage by year (v1 against v2, Manski bounds
  on parser failure, template-map stability and leave-one-year-out validation, the map
  outside the window, sampling error, and a publication-day clustered bootstrap of the
  headline). Writes `results/attack.json`.
- `13_support.py` (0.5 s) - supporting findings: full creditor-type composition, RQ4 as the
  gate forced it to be restated, reconciliation against the Insolvency Service, the monthly
  census series, coverage and the dissolved-firm constraint, and MDEs for the stated nulls.
  Writes `results/support.json`.

## Round-1 review pass (run after 10-13)

- `9x_redteam_fixes.py` (0.9 s) - the recomputation pass answering the round-1 review
  (one adversarial verifier, two referees): the like-for-like conversion decomposition,
  MDEs recomputed at the stated 80 per cent power, the rise family that replaces the
  withdrawn +17.1 joint cut, Jeffreys uncertainty on the recovery decomposition, the
  rate-homogeneity band, the Advocate General and bank-classifier audits, the
  submission-form and official-record coverage checks, the leave-one-year-out joint test
  and the folk-figure interval check. Writes `results/redteam_fixes.json`; written up in
  the "Red-team corrections (round 1)" section of `RESULTS.md`. Reads the published
  `results/*.json` and the processed parquets; modifies nothing upstream.
- `9v_visual_abstract.py` - renders `figures/visual_abstract.png` from the released JSONs
  at run time. The accent colour marks only what was withdrawn; withdrawn claims are drawn
  as withdrawn (outlined, hatched), nulls carry their MDE band.

The one new measurement idea in this pipeline is in `uk18lib.census_template`. The Gazette
Atom feed truncates notice content at 201 characters, so the petitioner is unobservable for
24,688 of 24,688 notices, but the court heading survives the truncation for all of them and
identifies the filing route. In the labelled sample the "High Court of Justice (Chancery
Division) Companies Court" heading is HMRC in 125 of 125 notices with no exception in any of
the five years, and five further headings are HMRC in 0 of 144. That turns a 300-notice
sample into a post-stratified census estimate. `12_attack.py` B4 shows the map does not hold
before 2022, so it must be revalidated on any period the paper extends to.

`RESULTS.md` at the workspace root is the single source of truth for numbers.
`data/raw/DATA-MANIFEST.md` records sources, bytes, sha256 digests and licences.
