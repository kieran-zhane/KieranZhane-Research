# UK-23 (E4) Stage-0 gate — run 2026-07-20

Verdict: MARGINAL (design exists in the data; one named margin is thin in the later
winters; nothing is blocked and no user-side unblock is required).

All numbers below are printed by code/00_stage0.py against the real files in data/raw/
(manifest: DATA-MANIFEST.md); machine-readable copy in results/stage0.json.

## Check (i): per-event delivered-volume fields, all four winters — PASS

All four winters are present and every procured event window carries a populated settled
(delivered) volume. The candidate section anticipated the 2022/23 schema break and it is
real: 2022/23 publishes separate live/test datasets with GMT window columns plus D0
in-day-updated procurement; 2023/24 onward use a single file with a Service Requirement
Type flag and Settled Volume MW. The portal's Archive 2025/2026 resources in fact span
29 Nov 2024 to 27 Mar 2026, so winter 2024/25 lives inside them (no separate dataset).

| winter, type | windows | event days | settled populated | mean settled MW | settled cost GBP |
|---|---|---|---|---|---|
| 2022/23 live | 5 | 2 | 100% | 272.0 | 3,062,271 |
| 2022/23 test | 40 | 19 | 100% | 132.0 | 7,922,750 |
| 2023/24 live | 6 | 2 | 100% | 335.3 | 4,763,625 |
| 2023/24 test | 26 | 14 | 100% | 211.8 | 7,129,160 |
| 2024/25 live | 308 | 57 | 100% | 34.0 | 945,130 |
| 2025/26 live | 310 | 50 | 100% | 22.6 | 353,520 |
| summer 2025 (year-round service) | 512 | 83 | 99.4% | 14.0 | 289,527 |

Delivered volume is an event-window quantity (summary files); the per-unit utilisation
reports carry procured (accepted) MW with the GSP split, not per-unit settled MW. RQ2's
provider-level forensics therefore runs on procured volumes and profiles, with settlement
confronted at window level. Note the regime shift the gate exposes: from 2024/25 the DFS
becomes a frequent small service (hundreds of windows, tens of MW) rather than a rare
large one (a handful of windows, hundreds of MW), and from April 2025 it runs year-round.

## Check (ii): demand-noise floor for a typical event window, and the MDE — PASS (computable; confirms the honest-null framing)

Typical event window taken as winter weekday evening peak, settlement periods 34-38
(16:30-19:00 GMT), matching where DFS windows overwhelmingly sit.

- Estimator A, week-on-week ND persistence residual (2022-2026 winters): n = 2,350,
  sigma = 3,456 MW (robust 3,164 MW).
- Estimator B, day-ahead cardinal-point forecast error, ND basis, winters from 2021/22:
  n = 495, mean error -866 MW, sigma = 1,287 MW (robust 1,170 MW). Median forecast issue
  time is 11:00 on D-1, which precedes DFS despatch decisions, so the forecast is a valid
  pre-notice conditioning variable.
- Best available sigma (robust, estimator B): 1,170 MW.
- MDE (two-sided 5%, 80% power): single window 3,275 MW; pooled over the 5 live windows
  of 2022/23, 1,465 MW; pooled over all 802 live windows in the archive, 116 MW.
- Credited (settled) volumes: 2022/23 live mean 272 MW; all-winters live mean 26 MW.
- Credited/MDE for the strongest single-winter pooling (2022/23 live): 0.19.

The credited volumes sit well below the system-level detection floor in every winter.
This is exactly the branch the candidate section pre-registered: the honest RQ1 headline
is the quantified detection floor (what open system-level data can and cannot see), with
the evidential weight carried by RQ2's within-report forensics. The large pooled-n MDE
(116 MW over 802 windows) is a best case that assumes exchangeable windows and no
event-day selection; the build must treat it as a lower bound on honesty, not a promise.
The -866 MW mean forecast error also warns that the day-ahead forecast basis needs care
(embedded generation and possible operator anticipation of DFS) before any wedge is read
as demand response.

## Check (iii): GSP-level granularity in the archive files — MARGINAL (full early, thin late)

All archived winters keep the 14 GSP-group + Other split per accepted unit-window, and
the split sums to the row total in 99-100% of accepted rows. Population differs sharply:

- 2022/23 live: 90.3% of accepted rows carry a nonzero named-GSP split (165 rows).
- 2022/23 test: 91.2% (613 rows).
- 2023/24: 82.7% (946 rows).
- 2024/25 (archive): 61.5% of 1,523 accepted rows; 79.5% of accepted volume in named GSPs.
- 2025/26 winter (archive): 8.4% of 881 accepted rows; 26.3% of volume in named GSPs,
  the rest lumped in Other.
- summer 2025 (archive): 20.1% of 1,812 rows; 25.7% of volume.
- 2026/27 current file: schema moves to 12 zones (Z1-Z12); GSP-group columns end.

So RQ2's GSP-profile forensics carries full power in 2022/23 and 2023/24, partial power
in 2024/25, and is largely dark in 2025/26. This is the thin margin behind the MARGINAL
verdict; it narrows RQ2's regional arm, it does not block the paper.

## What Stage 0 changes in the build plan

1. RQ1 proceeds as the pre-registered honest-null: the deliverable is the detection-floor
   arithmetic (both estimators, with the caveats above) plus the credited-vs-floor wedge,
   not a claimed detection.
2. RQ2 is the evidential core and gains a new, gate-discovered object: the 2024/25 regime
   change (rare-large to frequent-small events, then year-round operation) and the
   near-disappearance of the GSP split, which is itself a finding about the auditability
   of the successor product.
3. The 2026/27 zone-based schema break is documented now; the study window closes at
   27 Mar 2026.
4. No user-side unblocks needed for the study window; HadUK/CEDA registration is an
   optional build-stage nicety, with open substitutes as default.
