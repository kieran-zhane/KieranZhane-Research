# UK31 (E7) - raw data manifest

Retrieval date: 2026-07-21. Retrieved by: O4.8 gate agent (Stage-0 for candidate E7).
Total on disk: 89.2 MB (well under the 2 GB per-candidate cap).

## Source 1: community forecast archive (the lead dataset)

- Project: nmpowell/carbon-intensity-forecast-tracking (GitHub).
- Source URL (repo): https://github.com/nmpowell/carbon-intensity-forecast-tracking
- Raw file base: https://raw.githubusercontent.com/nmpowell/carbon-intensity-forecast-tracking/main/<path>
- Repo pushed_at at retrieval: 2026-07-20T23:13:57Z. Repo default branch: main.
- Licence: MIT (repo code and the committed compilation). The underlying carbon-intensity
  values derive from the NESO / University of Oxford Carbon Intensity API, published under
  Creative Commons Attribution 4.0 (CC BY 4.0).
- Provenance note (required): this is a community-custodied scrape. The API keeps no forecast
  history, so the git history is the only record of the forecasts as published. Capture is
  about 90% of twice-hourly slots; gaps are recorded and kept as gaps, never imputed as
  unchanged values. Any downstream use must document this provenance and the coverage gap.
- Coverage on disk (authoritative, from the recursive git tree):
  - National monthly databases: 2023-03, 2023-04, 2023-05, 2023-06, 2023-07, 2023-08,
    2023-09, 2023-10, 2023-11, 2023-12, 2024-01, 2024-02, 2026-07.
  - Contiguous run 2023-03 to 2024-02 (12 months); then a 28-month gap; then 2026-07 (resumed,
    partial). The gap is explained by the project runbook (GitHub auto-disables the scheduled
    workflow after 60 days without commits).
  - We downloaded ALL 13 national months (small, full census) plus generation for 2023/2024/2026,
    the analysis and reference summary databases, three regional samples, and one raw inbox snap.
  - We did NOT download the remaining regional monthly halves (each is a change-log up to
    tens of MB; the three samples are enough to confirm schema and the forecast-only constraint).

Files (name, bytes, sha256):
- analysis.sqlite                49152     5b30e021b95f96cbd277b7c7ef6da761d98292d1ffe7f2c330bb81d616e26280
- generation_2023.sqlite         2957312   d9627e905df6857fbe597f217f69ae80676a7e2fdeaddaaa02606592f3b9dd68
- generation_2024.sqlite         352256    a51c8a79db0d0f92139e5f0713a2aef506dc617afa80ac5caa509d2acfd98b65
- generation_2026.sqlite         32768     f4858a55d4f4276947e4b6382b326a062ec363c299502afac8e5e1f30c71e650
- national_2023-03.sqlite        1880064   b88f2c6e3bb6ef780c04f0ce52b0259f8b312613c6c3e18d227daaedbd726021
- national_2023-04.sqlite        3137536   d17315442e1e8675aa4d3c483ad795f1593959df2111f58d1e3de04b1d8440e5
- national_2023-05.sqlite        3796992   8b80c6c53fd73d43620142cfd065bf4b00c53c95152c370722ca25a682504a6e
- national_2023-06.sqlite        3973120   566dbabe9556daab90b0b61fc105cbac61b88e91c1cd0ba4d2edeb7a4a86fcdf
- national_2023-07.sqlite        4063232   f5580b04d7fb9b35999b20d952707e04e0c579bc95d8512389ec41601d5629db
- national_2023-08.sqlite        4173824   9c9e11918bb3ed7eaefc2b2b019d7c341029fbbe5173e3970cba88ebbc16d90e
- national_2023-09.sqlite        3686400   892931b619f6385ef62b01b08b9eaee69e5124ae7d142392ff5fe4567018e293
- national_2023-10.sqlite        3584000   395e805512bf08c96f1f25e74453e5c0ef52a867a943388bdcfad240874b7121
- national_2023-11.sqlite        3915776   1f141b3e7473a05789f9393ebbdb253bcc7d730b3c29db1a64a648634e7e3858
- national_2023-12.sqlite        3977216   982fefbcaa3598c3302b73e40415bc8f97adfb59e65284e2d9750b32f44676d0
- national_2024-01.sqlite        3997696   bdfadff51c0a7e2828b599dd25b704ae96fa0df3afe3b99983004c5fbceaa3d4
- national_2024-02.sqlite        413696    20d064c93612598d5b6cda2d8b92b661a6c148285e1f73177e4ce60ec4d1f216
- national_2026-07.sqlite        131072    1b7ecc05604f218476dced05d816fc56d73608fd13564063120759e43fc7a8b7
- reference.sqlite               2342912   155c0895426a6a46825be82d23fea9deef8bce2d1e87beb58a5362db6237dc56
- regional_2023-06a.sqlite       21598208  7b9f0ce734bc286c56051a3f2fb11bf1b9aee174fdfe2a19848f88fda9f86daa
- regional_2024-01a.sqlite       22740992  15bc21e75766b5ec68c4093d518be6145196ecdf3936a11812ad3da514d3f315
- regional_2026-07b.sqlite       2605056   24fc8fee8065377f2ab538f42922d5ef24b86971b07e6b04b7538ce54ed88b98
- snap_2026-07-20T1230Z.sqlite   135168    958bda3a1aeae1c0d1ccd2ebc85d9feb28b68ff1f96f28c104ff779c756284a1

Schema (national_intensity): window_utc INTEGER (target half-hour, unix seconds UTC),
capture_utc INTEGER (when observed), forecast INTEGER (gCO2/kWh), actual INTEGER. Horizon =
window_utc minus capture_utc. Regional_intensity adds region_id and fuel columns but has NO
actual column (regional is forecast-only in the API). reference.sqlite:ngeso_history is a
static settled national series 2017-09 to 2023-03; ci_index_bands holds the index thresholds
2017 to 2030.

## Source 2: Carbon Intensity API (actuals and live capture)

- API root: https://api.carbonintensity.org.uk (national), .../regional, .../generation.
- Access: open, no key. Licence: CC BY 4.0. Two-week windows, loopable for back-fill of
  settled actuals; forecast history is not served (overwritten). Live probe 2026-07-21
  returned forecast and actual per half-hour. Not stored as a file in this download; used live
  by code/00_stage0.py check F and reserved for the own forward-capture cron (user-side).

## Source 3 (RQ3 only, not downloaded here)

- Elexon fuel-mix / balancing-mechanism data for marginal-unit inference. Open, programme
  infrastructure. Deferred to the G2 marginal-wedge arm.

## User-side blockers

None. All lead data is open and downloaded without any account, wall or CAPTCHA. The only
user-side standing action is the recommended own forward-capture cron (see STAGE0.md), which is
option value for future coverage, not a blocker on the current gate.
