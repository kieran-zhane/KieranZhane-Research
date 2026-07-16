#!/bin/bash
# capture_monthly.sh — cron wrapper for ch_snapshot.py
#
# Captures the current month's Companies House register snapshot. This data
# cannot be backfilled: dissolved companies are removed from the register, not
# flagged, so a firm-survival panel only accrues forward. See ch_snapshot.py.
#
# Installed via crontab (see docs/SNAPSHOT-CAPTURE.md). Runs on the 3rd of each
# month; Companies House publishes on the 1st, so the 3rd allows for slippage.
# Idempotent — a month already captured is skipped, so a missed run can be
# recovered by simply running it late in the same month.

set -uo pipefail

INFRA="/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research/05-paper-workspaces/_shared-infrastructure"
LOG="$INFRA/data/snapshots/capture.log"

mkdir -p "$INFRA/data/snapshots"

{
  echo "=============================================="
  echo "run: $(date '+%Y-%m-%d %H:%M:%S %Z')"
  cd "$INFRA" || { echo "FATAL: infra dir not found"; exit 1; }
  ./.venv/bin/python code/ch_snapshot.py
  rc=$?
  echo "exit: $rc"
  if [ $rc -ne 0 ]; then
    echo "WARNING: capture failed. The month is not yet lost — rerun any time"
    echo "before month end:  cd \"$INFRA\" && ./.venv/bin/python code/ch_snapshot.py"
  fi
} >> "$LOG" 2>&1
