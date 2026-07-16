#!/usr/bin/env python3
"""
embed_figures.py — insert real image embeds ahead of figure captions.

The manuscripts carry figure captions of the form

    **Figure 3.** *Short title.* Long description ... (`figures/Figure_3.png`)

i.e. the image is only *referenced* in a trailing backticked path, so a Word
export would contain the caption but no picture. This helper rewrites each such
caption into

    ![](figures/Figure_3.png)

    **Figure 3.** *Short title.* Long description ...

so pandoc embeds the actual 300-dpi PNG above its caption (empty alt text keeps
pandoc from generating a second, duplicate caption of its own). Paths are left
relative to the paper folder, which md_to_docx.py passes to pandoc via
--resource-path.

Idempotent: a caption that already has an embed immediately above it is skipped.

Usage:
    python3 embed_figures.py <path/to/MANUSCRIPT.md> [--dry-run]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Matches the caption styles used across the programme, e.g.
#   **Figure 3.** *Title.* ... (`figures/Figure_3.png`)
#   **Figure 1** (`figures/Figure_1_capture_ratio.png`): *Title...*
CAPTION_RE = re.compile(r"^\*{0,2}Figure\s+(\d+)\b")
PATH_RE = re.compile(r"`(figures/[^`]+\.(?:png|jpg|jpeg))`")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    md_path = args.source.resolve()
    if not md_path.is_file():
        sys.exit(f"No such manuscript: {md_path}")
    paper_dir = md_path.parent.parent

    lines = md_path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    inserted, skipped, missing = 0, 0, []

    for line in lines:
        cap = CAPTION_RE.match(line.strip())
        path_hit = PATH_RE.search(line)
        if cap and path_hit:
            rel = path_hit.group(1)
            if not (paper_dir / rel).is_file():
                missing.append(rel)
            # already embedded directly above?
            prev = next((p for p in reversed(out) if p.strip()), "")
            if prev.strip().startswith("!["):
                skipped += 1
            else:
                if out and out[-1].strip():
                    out.append("")
                out.append(f"![]({rel})")
                out.append("")
                inserted += 1
        out.append(line)

    print(f"{md_path.parent.parent.name}: {inserted} embed(s) inserted, {skipped} already present")
    if missing:
        print(f"  WARNING — caption references a file that does not exist: {missing}")

    if args.dry_run:
        print("  (dry run — file not written)")
        return
    if inserted:
        md_path.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
