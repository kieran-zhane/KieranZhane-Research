# UK-1b — Premises Energy Efficiency and Firm Survival

**Status: G0 — blocked by design, not by access. Earliest viable: 2027–2028.**
**Target:** Energy Economics → Journal of Financial Stability → Business Strategy & the Environment

## The question

Conditional on sector, size, age and region, do firms operating from energy-inefficient
premises fail at higher rates? This was the original UK-1 question. It remains open and
worth answering; it is simply **not identifiable from the data that exists today**.

## Why it is blocked, precisely

The UK-1a pipeline established the constraint by direct test, not assumption:

> `dissolution_date` is populated for **0 of 5,734,779** rows in the Companies House
> Basic Company Data snapshot.

Companies House publishes the register **as it stands today**. Dissolved companies are
**removed, not flagged**, and the register is the only address source available — so an
address-matched firm panel is, by construction, conditioned on survival to the snapshot
date. Both the risk set and the events are selected on the outcome. Winding-up notices
link at 79.51% and CVLs at 31.52%, and the attrition is non-random.

The bias attenuates the gradient, so UK-1a's cross-sectional M1 estimates are conservative
in sign. But no reweighting fixes a risk set that excludes every firm that already failed.

**This cannot be repaired retrospectively.** No archive, purchase or FOI recovers a
register state that was never published.

## The unblock, which is already running

A firm-survival panel accrues **forward only**: a company present in month *t* and absent
in month *t+1* dissolved in between, and that is the event.

| | |
|---|---|
| Capture started | **2026-07** (5,734,779 companies) |
| Tooling | `_shared-infrastructure/code/ch_snapshot.py`, monthly |
| Docs | [`_shared-infrastructure/docs/SNAPSHOT-CAPTURE.md`](../_shared-infrastructure/docs/SNAPSHOT-CAPTURE.md) |
| First events available | 2026-08 (second snapshot) |
| Usable for this paper | **~2027-07** (12 months) minimum; **2028** (24 months) preferred |

Audit the panel at any time:

```bash
cd ../_shared-infrastructure && ./.venv/bin/python code/ch_snapshot.py --list
```

**Every month without a snapshot is a month this paper can never have.** That is the whole
reason capture began before the paper did.

## What UK-1b inherits from UK-1a

Do not rebuild any of this — UK-1a is the methods foundation and its citation:

- The **registered-office concentration filter** (≤5 firms per address) and the evidence
  for it. Without it the EPC gradient **inverts** (band A 2.62 → F 0.63, p < 1e-77);
  with it, the gradient is monotone (A 0.53 → F 2.04). UK-1b must apply the filter and
  cite UK-1a for why.
- The **matching pipeline** (`UK01a/code/01_parse_epc.py`, `02_match.py`): T1 exact
  address matching, the rejected T2 variant, the floor test.
- The **characterised estimand**: matched firms are owner-occupied, premises-based small
  firms — shops, pubs, restaurants — not UK companies. UK-1b inherits this selection and
  must restate it, not rediscover it.
- **Measurement findings**: `CareOf` is useless as an agent flag (0.45% populated); string
  concentration understates (postcode max 88,424 vs string max 75,522); SIC 99999 is
  "Dormant Company", not an Extraterritorial organisation.

## Design notes for when the panel matures

1. **Risk set** = firms present in snapshot *t*, matched to a premises under the ≤5 filter.
   **Event** = absence from snapshot *t+1*. Cross-validate against Gazette notice types —
   the two disagree, and the disagreement is informative (dissolution ≠ insolvency: strike-off
   and voluntary dissolution are not failure).
2. **Left-truncation**: firms already gone before 2026-07 are unobservable. State it; the
   panel is an inception cohort from 2026-07, not the population history.
3. **The Gazette window** (currently 2022–2024) should be extended forward alongside the
   snapshots so notice-type detail covers the panel period. See
   `_shared-infrastructure/docs/SCALE-PLAN.md`.
4. **The energy-shock DiD is permanently lost** for 2021–22 (no pre-period exists in the
   Gazette). A future shock could be studied prospectively.
5. **VOA rating list** is the highest-value acquisition: it would let matches be *scored*
   rather than bounded, sharpening both papers.

## Files

Empty by design. This workspace holds nothing until the panel is long enough to answer the
question. Do not populate it with placeholder analysis.
