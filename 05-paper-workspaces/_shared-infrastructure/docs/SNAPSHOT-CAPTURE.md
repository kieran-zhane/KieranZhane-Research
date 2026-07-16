# Companies House register snapshots — the survival panel

## Why this is urgent and cannot wait

Companies House publishes the register **as it stands today**. When a company
dissolves it is **removed**, not flagged. The UK-1 pipeline established this
directly: `dissolution_date` is populated for **0 of 5,734,779 rows**, and the
register is the only address source available, so both the risk set and the
events in any survival design are conditioned on survival to the snapshot date.

Therefore a firm-survival panel **cannot be built retrospectively**. It accrues
forward only:

> A company present in month *t* and absent in month *t+1* dissolved in between.
> That is the event, and it exists nowhere else.

**Every month without a snapshot is permanently lost.** No archive, purchase or
FOI recovers it. This is the binding constraint on UK-1's core design (does
premises energy efficiency predict firm failure), and the reason capture started
on 16 July 2026 rather than "when the paper is ready".

## Status

| | |
|---|---|
| Started | **2026-07** — 5,734,779 companies, 100.3 MB |
| Cadence | monthly, 3rd of the month (CH publishes on the 1st; the 3rd allows slippage) |
| Cost | ~500 MB downloaded, ~100 MB retained, per month |
| Events available | **from the 2nd snapshot onward** (2026-08) |

Check what has accrued at any time:

```bash
cd "…/05-paper-workspaces/_shared-infrastructure"
./.venv/bin/python code/ch_snapshot.py --list
```

This prints each month, its company count, and how many companies left the
register since the previous snapshot — i.e. the survival events bought.

## Install the monthly job (one-time, user action required)

Claude's sandbox blocks writing to your crontab (it is persistent system
configuration). Run this once:

```bash
( crontab -l 2>/dev/null | grep -v capture_monthly.sh; \
  echo '# Companies House register snapshot — UK-1 survival panel. Cannot be backfilled.'; \
  echo '0 9 3 * * "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/_shared-infrastructure/code/capture_monthly.sh"' \
) | crontab -
```

Verify:

```bash
crontab -l | grep capture_monthly
```

On macOS you may be prompted to grant `cron` (or Terminal) Full Disk Access the
first time it runs; the log will show a permissions error if not.

### If you would rather not use cron

The job is only a convenience. Running this **once a month, any day of the
month**, is exactly equivalent:

```bash
cd "…/05-paper-workspaces/_shared-infrastructure" && ./.venv/bin/python code/ch_snapshot.py
```

The script is idempotent (a captured month is skipped), so a late or repeated run
is harmless. **A missed month is not recoverable** — but a month captured late is
fine, because the snapshot only changes as the register changes.

## What is kept

Full snapshot: ~500 MB zipped / ~2.8 GB raw. Survival needs almost none of it, so
each month is parsed to a lean parquet (~100 MB) and the zip deleted:

`company_number`, `company_status`, `postcode`, `sic_1`, `incorporation_date`, `snapshot`

Snapshots live in `data/snapshots/` and are **gitignored** (parquet). They are the
only irreplaceable asset in this repository: everything else can be re-downloaded.
**Back them up.**

## Files

| File | Role |
|---|---|
| `code/ch_snapshot.py` | capture one month; `--list` to audit; idempotent |
| `code/capture_monthly.sh` | cron wrapper; logs to `data/snapshots/capture.log` |
| `data/snapshots/ch_register_YYYY-MM.parquet` | the panel |
| `data/snapshots/capture.log` | run history (check after a missed month) |
