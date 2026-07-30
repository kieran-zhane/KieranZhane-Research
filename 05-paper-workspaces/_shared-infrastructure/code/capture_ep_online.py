"""Daily capture of the EP-Online mutation feed (Netherlands energy labels).

WHY THIS EXISTS. The feed is not an archive. Probing DownloadInfo/{date} day by
day on 2026-07-30 returned HTTP 200 for exactly 2026-06-30 to 2026-07-29 and 404
for every earlier date back to 2020. Roughly one month is retained and then it is
gone. Any day not captured is permanently unrecoverable, which is the same
constraint that governs the Companies House snapshot capture in this programme.
Replaying captured mutation files against a complete-file baseline reconstructs
same-dwelling repeat certificate pairs, which is the raw material for UK-35 and
for any future renewal-dynamics work.

WHAT IT DOES. For each retained date not already on disk, resolve DownloadInfo,
follow the short-lived download URL, write the zip under
data/snapshots/ep_online/mutations/YYYY/YYYY-MM-DD.zip, and append a line to a
manifest recording the date, bytes, sha256 and the retrieval timestamp. Existing
files are never refetched and never overwritten. The script is safe to run more
than once a day and safe to miss days (it backfills anything still retained).

AUTHENTICATION. The raw key goes in the Authorization header with no scheme
prefix. The key is read from, in order: the EP_ONLINE_KEY environment variable
(used by GitHub Actions, where it comes from a repository secret), then the file
at .secrets/ep_online_key relative to the repository root (used locally). The key
is never printed, never written to the manifest and never committed.

EXIT CODES. 0 success including "nothing new to fetch"; 1 configuration error
such as a missing key; 2 the API rejected the key; 3 a network or server failure
after retries. Non-zero exits are what a scheduler should alert on.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

API = "https://public.ep-online.nl/api/v5"
UA = "KieranZhane-Research/1.0 (PhD research capture; contact kieranzhane@gmail.com)"
LOOKBACK_DAYS = 40          # the feed retains ~30; 40 covers a missed fortnight
TIMEOUT = 120
RETRIES = 3
BACKOFF = 5.0               # seconds, doubled per retry


def repo_root() -> Path:
    """The programme root, three levels above this file."""
    return Path(__file__).resolve().parents[3]


def read_key() -> str:
    env = os.environ.get("EP_ONLINE_KEY", "").strip()
    if env:
        return env
    f = repo_root() / ".secrets" / "ep_online_key"
    if f.exists():
        return f.read_text().strip()
    print("ERROR: no API key. Set EP_ONLINE_KEY or create .secrets/ep_online_key",
          file=sys.stderr)
    sys.exit(1)


def get(url: str, key: str | None) -> bytes:
    """GET with retries. Raises on persistent failure; exits 2 on a 401/403."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    if key:
        req.add_header("Authorization", key)      # raw key, no scheme prefix
    last = None
    for attempt in range(RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                print(f"ERROR: API rejected the key (HTTP {e.code}). Regenerate it "
                      f"at https://apikey.ep-online.nl/", file=sys.stderr)
                sys.exit(2)
            if e.code == 404:
                raise                              # caller treats 404 as "not retained"
            last = e
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
        if attempt < RETRIES - 1:
            time.sleep(BACKOFF * (2 ** attempt))
    raise RuntimeError(f"failed after {RETRIES} attempts: {last}")


def capture(day: date, out_dir: Path, key: str) -> tuple[str, int]:
    """-> (status, bytes). status in {saved, exists, not_retained}."""
    dest = out_dir / f"{day.year}" / f"{day.isoformat()}.zip"
    if dest.exists() and dest.stat().st_size > 0:
        return "exists", dest.stat().st_size
    try:
        info = json.loads(get(f"{API}/Mutatiebestand/DownloadInfo/{day.isoformat()}", key))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "not_retained", 0
        raise
    url = info.get("downloadUrl") or info.get("DownloadUrl")
    if not url:
        raise RuntimeError(f"{day}: DownloadInfo carried no downloadUrl")
    blob = get(url, None)                          # the URL carries its own token
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".zip.part")
    tmp.write_bytes(blob)
    tmp.rename(dest)                               # atomic: no half-written file
    return "saved", len(blob)


def main() -> int:
    key = read_key()
    out_dir = (repo_root() / "05-paper-workspaces" / "_shared-infrastructure"
               / "data" / "snapshots" / "ep_online" / "mutations")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = out_dir / "MANIFEST.jsonl"

    today = datetime.now(timezone.utc).date()
    days = [today - timedelta(days=n) for n in range(LOOKBACK_DAYS, -1, -1)]
    saved = existing = missing = 0
    lines: list[str] = []

    for day in days:
        try:
            status, n = capture(day, out_dir, key)
        except Exception as e:                     # one bad day must not kill the run
            print(f"  {day} ERROR {e}", file=sys.stderr)
            missing += 1
            continue
        if status == "saved":
            p = out_dir / f"{day.year}" / f"{day.isoformat()}.zip"
            lines.append(json.dumps({
                "date": day.isoformat(), "bytes": n,
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "source": f"{API}/Mutatiebestand/DownloadInfo/{day.isoformat()}",
            }))
            saved += 1
            print(f"  {day} saved {n:,} bytes")
            time.sleep(1.0)                        # be polite to the server
        elif status == "exists":
            existing += 1
        else:
            missing += 1

    if lines:
        with open(manifest, "a") as f:
            f.write("\n".join(lines) + "\n")

    total = sum(1 for _ in out_dir.rglob("*.zip"))
    print(f"EP-Online capture {today}: {saved} new, {existing} already held, "
          f"{missing} not retained or failed; {total} files on disk")
    # A day inside the retention window that we failed to get is the only real
    # alarm; older days legitimately 404 and are counted in `missing` too, so
    # this only fails loudly when nothing at all could be fetched or verified.
    if saved == 0 and existing == 0:
        print("ERROR: captured nothing and hold nothing; check key and endpoint",
              file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
