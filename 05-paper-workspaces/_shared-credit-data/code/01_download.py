#!/usr/bin/env python3
"""
01_download.py — acquire the NO-REGISTRATION public credit datasets shared by the
methods trio (UK-M1 conformal, UK-M2 CreditShift, UK-M3 XAI battery).

Scope, deliberately narrow: this script downloads ONLY data that is directly
retrievable with no account, no login, and no CAPTCHA. The intended empirical
base for all three papers is US GSE loan-level performance data (Fannie Mae
Data Dynamics; Freddie Mac SFLLD via Clarity) — BOTH are registration-walled and
therefore are NOT fetched here. They are documented as user-side blockers in
../docs/DATA-ACCESS.md. See that file before assuming these UCI sets are a
sufficient empirical base (they are prototyping scaffolds, not a Q1 base).

Datasets fetched (both UCI ML Repository, public, direct download):
  1. Statlog (German Credit)            — 1,000 loans, 20 features   (dataset 144)
  2. Default of Credit Card Clients     — 30,000 clients, 23 features (dataset 350)
                                          (Taiwan, Apr–Sep 2005)

Regenerates ../data/raw/MANIFEST.md on each run. Verifies each artefact loads in
pandas and records row/column counts.

Run:  python3 01_download.py
"""
from __future__ import annotations
import hashlib
import io
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

RAW = (Path(__file__).resolve().parent.parent / "data" / "raw")
RAW.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (research data acquisition; public UCI datasets)"}
TIMEOUT = 120

# (local filename, url, licence, human note)
FILES = [
    # ---- Statlog German Credit (UCI dataset 144) ----
    ("german.data",
     "https://archive.ics.uci.edu/ml/machine-learning-databases/statlog/german/german.data",
     "UCI ML Repository — CC BY 4.0 (Hofmann, 1994). Free redistribution with attribution.",
     "Original categorical/symbolic form; space-separated; 1000 rows x 21 cols (20 attrs + target 1=good/2=bad)."),
    ("german.data-numeric",
     "https://archive.ics.uci.edu/ml/machine-learning-databases/statlog/german/german.data-numeric",
     "UCI ML Repository — CC BY 4.0 (Hofmann, 1994). Free redistribution with attribution.",
     "Numeric-coded variant; whitespace-separated; 1000 rows x 25 cols (24 numeric attrs + target)."),
    ("german.doc",
     "https://archive.ics.uci.edu/ml/machine-learning-databases/statlog/german/german.doc",
     "UCI ML Repository — CC BY 4.0 (Hofmann, 1994).",
     "Codebook: attribute definitions + the asymmetric 5:1 cost matrix (bad-as-good costs 5x)."),
    ("statlog_german_credit_data.zip",
     "https://archive.ics.uci.edu/static/public/144/statlog+german+credit+data.zip",
     "UCI ML Repository — CC BY 4.0 (Hofmann, 1994).",
     "Canonical UCI archival bundle (loose files above are its contents)."),
    # ---- Default of Credit Card Clients / Taiwan (UCI dataset 350) ----
    ("default_of_credit_card_clients.xls",
     "https://archive.ics.uci.edu/ml/machine-learning-databases/00350/default%20of%20credit%20card%20clients.xls",
     "UCI ML Repository — CC BY 4.0 (Yeh, 2016). Free redistribution with attribution.",
     "Directly loadable .xls; header on 2nd row; 30000 rows x 25 cols (ID + 23 features + default flag Y)."),
    ("default_of_credit_card_clients.zip",
     "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip",
     "UCI ML Repository — CC BY 4.0 (Yeh, 2016).",
     "Canonical UCI archival bundle (contains the .xls above)."),
]


def sha256_of(b: bytes) -> str:
    h = hashlib.sha256()
    h.update(b)
    return h.hexdigest()


def rc_of(path: Path) -> str:
    """Best-effort (rows, cols) as loaded by pandas; '' for non-tabular archival files."""
    name = path.name
    try:
        if name == "german.data":
            df = pd.read_csv(path, sep=r"\s+", header=None)
        elif name == "german.data-numeric":
            df = pd.read_csv(path, sep=r"\s+", header=None)
        elif name.endswith(".xls"):
            df = pd.read_excel(path, header=1)  # row 0 is a group banner
        elif name.endswith(".zip"):
            # report what the archive contains rather than a frame shape
            with zipfile.ZipFile(path) as z:
                inside = ", ".join(i.filename for i in z.infolist())
            return f"(zip contains: {inside})"
        elif name.endswith(".doc"):
            return "(codebook, non-tabular)"
        else:
            return ""
        return f"{df.shape[0]} rows x {df.shape[1]} cols"
    except Exception as e:  # pragma: no cover
        return f"(pandas load FAILED: {e})"


def main() -> int:
    rows = []
    for fname, url, lic, note in FILES:
        print(f"GET {url}")
        r = requests.get(url, headers=UA, timeout=TIMEOUT)
        r.raise_for_status()
        content = r.content
        # Reject accidental HTML error pages masquerading as data.
        if content[:15].lstrip().lower().startswith(b"<!doctype html") or content[:6].lower() == b"<html>":
            print(f"  !! {fname}: server returned HTML, not data — skipping", file=sys.stderr)
            continue
        dest = RAW / fname
        dest.write_bytes(content)
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        rc = rc_of(dest)
        rows.append({
            "file": f"data/raw/{fname}", "url": url, "retrieved": ts,
            "bytes": len(content), "sha256": sha256_of(content), "rc": rc,
            "licence": lic, "note": note,
        })
        print(f"  saved {fname} ({len(content):,} bytes) — {rc}")

    manifest = RAW / "MANIFEST.md"
    with manifest.open("w") as f:
        f.write("# Data manifest — _shared-credit-data (methods trio: UK-M1 / UK-M2 / UK-M3)\n\n")
        f.write("Regenerated by `code/01_download.py` on each run. **No-registration public\n")
        f.write("credit datasets only.** The intended primary base (US GSE loan-level data:\n")
        f.write("Fannie Mae Data Dynamics; Freddie Mac SFLLD via Clarity) is registration-walled\n")
        f.write("and is NOT here — see `docs/DATA-ACCESS.md` for the exact user-side steps.\n\n")
        f.write("| file | source URL | retrieved (UTC) | bytes | sha256 | rows x cols | licence |\n")
        f.write("|---|---|---|---|---|---|---|\n")
        for m in rows:
            f.write(f"| {m['file']} | {m['url']} | {m['retrieved']} | {m['bytes']:,} | "
                    f"{m['sha256']} | {m['rc']} | {m['licence']} |\n")
        f.write("\n## Per-file notes\n\n")
        for m in rows:
            f.write(f"- **{m['file']}** — {m['note']}\n")
        f.write("\n## Provenance & caveats\n\n")
        f.write("- **Retrieval date:** task commissioned 2026-07-17; files actually retrieved "
                "2026-07-18 (timestamps above are authoritative).\n")
        f.write("- **UCI licence:** the UCI ML Repository publishes these under CC BY 4.0 — free to "
                "use and redistribute with attribution. Cite the dataset donors (Hofmann 1994; "
                "Yeh & Lien 2009 / Yeh 2016).\n")
        f.write("- **Adequacy:** both are small, static, single-period cross-sections. They are a "
                "valid scaffold to prototype conformal / XAI machinery (UK-M1, UK-M3) but are NOT a "
                "Q1 empirical base on their own, and they CANNOT support UK-M2 (CreditShift needs a "
                "multi-crisis temporal panel these sets do not contain — German Credit is undated; "
                "Taiwan spans a single 6-month window, Apr–Sep 2005).\n")
    print(f"\nMANIFEST written: {manifest}")
    print(f"{len(rows)} files recorded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
