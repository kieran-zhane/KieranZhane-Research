# UK18 (CR-3) code

Run order (shared venv: _shared-credit-data/.venv/bin/python; no extra packages,
requests is absent from the venv so all HTTP uses stdlib urllib):

1. 01_pull_gazette.py: Gazette open Atom feed. Year totals (2450/2461/2451), bulk
   census 2450 and 2461 2022-01-01..2026-07-19, 2452 winding-up orders top-up
   2025-01-01..2026-07-19 (2022-2024 orders already in _shared-infrastructure).
   Fair use: 4.0 s delay, identifiable User-Agent. Runtime about 25 minutes.
2. 03_fetch_notice_sample.py: per-notice full-text XML for a seeded stratified
   sample (the feed snippet truncates before the petitioner name). SEED=0.
   Runtime about 25 minutes.
3. 02_pull_insolvency_service.py: Insolvency Service June 2026 company insolvency
   statistics (long-run CSV, data tables, record-level zip). Independent of 1-2.
4. 00_stage0.py: the Stage-0 identification checks. Reads only local files written
   by 1-3 plus the shared-infrastructure orders and Companies House parquets.
   Writes results/stage0.json. Deterministic (SEED=0): re-running reproduces the
   JSON byte for byte.

   Two extractor generations are kept deliberately. v1 handles only the England
   and Wales notice template; v2 adds the Scottish sheriff-court and Northern
   Ireland templates and the bare-parenthetical company number used by the modern
   London and Belfast Gazette layout. v2 is the parser to build the census with:
   v1 recovers the petitioner from 85.7% of 2022-2026 notices against v2's 99.3%,
   and 83% of v1's failures are Scottish notices. v1 is retained only so that gap
   stays measurable and cannot be reintroduced unnoticed.

STAGE0.md (workspace root) is the human-readable verdict; results/stage0.json is the
machine record. DATA-MANIFEST.md sits in data/raw/.
