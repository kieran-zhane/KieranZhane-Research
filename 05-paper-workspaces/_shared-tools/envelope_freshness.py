#!/usr/bin/env python3
"""Does the envelope a paper PUBLISHES still match the one its code COMPUTES?

The submission gate reads attacks/ENVELOPE-CHECK.md and confirms that the
extremes recorded there appear in the manuscript beside their winning cells. It
never runs the envelope script, so it cannot see any of the four ways an
envelope stops meaning anything:

  1. the script no longer runs at all (a vanished input, a hard-coded path into
     somebody's temp directory, a generating script that was never committed);
  2. the space no longer matches the source it audits, because a later repair
     round changed the pipeline and nobody re-derived the space;
  3. a declared dimension is dead, so the space is smaller than it claims;
  4. the script runs and the record is simply stale, because someone re-ran it
     and did not carry the new numbers into ENVELOPE-CHECK.md.

candidate_space.py catches 2 and 3 by refusing to build. This catches 1 and 4,
by running the script and reading its own printed extremes back against the
record. Run it before calling anything submission-ready.

    python3 envelope_freshness.py <workspace-dir> [<workspace-dir> ...]
    python3 envelope_freshness.py --all      # every workspace with an envelope

Exit status is non-zero if any paper fails, so it can gate a release.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
WORKSPACES = TOOLS.parent

NUM = r"(-?\d+\.?\d*(?:[eE][-+]?\d+)?)"
# Two shapes are in use. Most papers go through candidate_space's
# ExtremeResult.report(), which prints "  MINIMUM  1.234". Papers evaluating
# several statistics over one space print their own line instead, as UK-26 does
# with "  failed_share minimum: 0.509091 at D_metric=...". Both are read, or the
# checker would pass a paper by failing to look at it.
EXTREME_RES = (
    re.compile(r"^\s*(MINIMUM|MAXIMUM|LEAST-FAVOURABLE.*?)\s+" + NUM + r"\s*$"),
    re.compile(r"^\s*(\S+\s+(?:minimum|maximum)):\s*" + NUM + r"\b"),
)


def extremes_in(text: str) -> list[tuple[str, str]]:
    found = []
    for ln in text.splitlines():
        for rx in EXTREME_RES:
            m = rx.match(ln)
            if m:
                found.append((m.group(1).strip(), m.group(2)))
                break
    return found

SCRIPT_GLOBS = ("*envelope*.py",)
SKIP_PARTS = {"__pycache__", "superseded", "archive"}


# Helpers that live beside the driver and print no extremes of their own.
# Picking one of these was the checker's own bug: it reported NO-EXTREMES for
# nine papers because it had run a precompute step, a probe or a follow-up
# rather than the script that computes the envelope.
HELPERS = re.compile(r"(precompute|probe|followup|follow_up|helper|"
                     r"analyse|analysis|null|design)", re.I)


def find_script(ws: Path) -> Path | None:
    """The script that computes the envelope, not a helper beside it.

    ENVELOPE-CHECK.md usually names its own generator, so that is trusted first.
    """
    cands: list[Path] = []
    for root in (ws / "code", ws / "attacks"):
        if not root.is_dir():
            continue
        for p in root.rglob("*.py"):
            if SKIP_PARTS & set(p.parts):
                continue
            # by filename, or by living in an envelope/ directory: UK-17's
            # generator is code/envelope/e1_product_space.py, whose NAME does
            # not contain "envelope", so a filename glob alone never saw it and
            # the checker silently ran an unrelated script instead.
            if "envelope" in p.name.lower() or "envelope" in {
                    q.lower() for q in p.parts}:
                cands.append(p)
    if not cands:
        return None

    rec = ws / "attacks" / "ENVELOPE-CHECK.md"
    if rec.exists():
        named = set(re.findall(r"([A-Za-z0-9_]+\.py)", rec.read_text()))
        # A record names its generator, but it also names the helpers that
        # generator calls. Preferring any named file outranked the helper filter
        # and picked precompute.py for UK-1a and UK-M1, which compute nothing:
        # that turned three passing papers into "nothing was compared". So take
        # a named NON-helper first, and only fall back to a named helper when
        # the record names nothing else.
        for allow_helper in (False, True):
            for p in cands:
                if p.name in named and (allow_helper
                                        or not HELPERS.search(p.name)):
                    return p

    cands.sort(key=lambda p: (
        1 if HELPERS.search(p.name) else 0,
        0 if re.search(r"(^run_|_check\.py$|^envelope)", p.name) else 1,
        len(p.parts)))
    return cands[0]


# A record legitimately writes a number differently from the way a script
# prints it, and the first version of this checker called all three of those
# differences staleness. They are not, and each cost a false accusation against
# a paper that was fine:
#   UK-11 writes minus as U+2212, the house convention for mathematical minus,
#         so the ASCII "-4.99874" the script prints never matched "−4.9987";
#   UK-11 also states some extremes as magnitudes, without the sign;
#   UK-35 reports percentages, 22.3966, where its script prints the proportion
#         0.223966.
# All three are matched here, but each is REPORTED, because a scale or sign
# convention silently applied is also how a real error would look.
DASHES = {"−": "-", "–": "-", "—": "-", "‐": "-",
          "‑": "-", "­": ""}


THOUSANDS = re.compile(r"(?<=\d),(?=\d\d\d\b)")


def normalise(text: str) -> str:
    for bad, good in DASHES.items():
        text = text.replace(bad, good)
    # Records write large extremes with thousands separators, "-1,605,906",
    # while the trace carries -1605906.33. Stripping the separators is what lets
    # the two meet; without it UK-17 reported all four of its extremes missing
    # when the record carried every one of them.
    return THOUSANDS.sub("", text)


def sig_figs(s: str) -> int:
    """Digits carried by a formatted decimal string, leading zeros excluded.

    Trailing zeros are NOT stripped, because after a decimal point they are
    written precision: "-1.0000" carries five digits, not one. Stripping them
    made every form of -1.0 score a single digit, so the filter below rejected
    all of them and UK-08's extremes were reported missing from a record that
    prints them as -1.0000 and +0.9429. Same shape of bug as zero, one step
    further along.
    """
    d = s.lstrip("-+").replace(".", "").lstrip("0")
    return len(d)


def roundings(v: float) -> list[str]:
    """Every way a record might legitimately print this value.

    Bounded by SIGNIFICANT FIGURES, not decimal places, which is what makes
    this both permissive and safe. A record writes a large extreme as the whole
    number -1,605,906 and a percentage as -97.2, so decimal places alone cannot
    cover both: stopping at 3 dp missed UK-17 entirely, and going to 2 dp let a
    small value match a coincidental 0.35 somewhere in the prose. Requiring 3
    significant figures keeps 97.2 and rejects 0.35, and a false failure only
    costs an investigation whereas a false pass ships.
    """
    if v == 0:
        # Zero has no significant figures, so the filter below rejects every
        # form of it and a genuine extreme of exactly 0 could never match.
        # UK-07 and UK-42 were both reported stale on precisely this.
        return ["0.0", "0", "0.00", "0.000"]
    out = []
    for dp in range(6, -1, -1):
        s = f"{v:.{dp}f}"
        for cand in (s, s.rstrip("0").rstrip(".") if "." in s else s):
            if cand and cand not in out and sig_figs(cand) >= 3:
                out.append(cand)
    return out


def match_kind(tok: str, body: str) -> str | None:
    """How the record carries this value, or None if it does not.

    Returns "exact", "sign" (magnitude only), or "scale" (a factor of 100).
    """
    try:
        v = float(normalise(tok))
    except ValueError:
        return "exact" if tok in body else None
    if any(s in body for s in roundings(v)):
        return "exact"
    if v < 0 and any(s in body for s in roundings(abs(v))):
        return "sign"
    for factor in (100.0, 0.01):
        scaled = v * factor
        if any(s in body for s in roundings(scaled)):
            return "scale"
        if scaled < 0 and any(s in body for s in roundings(abs(scaled))):
            return "scale"
    return None


def check(ws: Path) -> tuple[str, str]:
    """Returns (verdict, detail). Verdict is ok / STALE / NO-RUN / NO-SCRIPT."""
    rec = ws / "attacks" / "ENVELOPE-CHECK.md"
    script = find_script(ws)
    if script is None:
        return "NO-SCRIPT", "no envelope script found under code/ or attacks/"
    if not rec.exists():
        return "NO-RECORD", "no attacks/ENVELOPE-CHECK.md to check against"

    # candidate_space appends every extreme it computes to $ENVELOPE_TRACE.
    # That is the authority here. Scraping stdout was the first design and it
    # was wrong: each paper prints its extremes in its own words, so a format
    # the scraper did not recognise came back as "nothing to compare", which
    # reads like a pass. Stdout is still parsed, but only as a fallback for a
    # script that computes extremes without going through the shared library.
    trace = ws / "_envelope_trace.jsonl"
    trace.unlink(missing_ok=True)
    env = dict(os.environ, ENVELOPE_TRACE=str(trace))
    proc = subprocess.run([sys.executable, str(script.relative_to(ws))],
                          cwd=ws, capture_output=True, text=True, env=env)
    out = proc.stdout + "\n" + proc.stderr
    if proc.returncode != 0:
        err = ""
        for pat in ("InertDimensionError", "UnderEnumerationError",
                    "CoverageError", "HandWrittenSpaceError"):
            if pat in out:
                err = pat
                break
        if not err:
            m = re.findall(r"^\w*(?:Error|Exception).*$", out, re.M)
            err = m[-1][:90] if m else f"exit {proc.returncode}"
        return "NO-RUN", f"{script.name}: {err}"

    found: list[tuple[str, str]] = []
    if trace.exists():
        for line in trace.read_text().splitlines():
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            found.append(("min", repr(row["min"])))
            found.append(("max", repr(row["max"])))
        trace.unlink(missing_ok=True)
    if not found:
        found = extremes_in(out)
    if not found:
        return "NO-EXTREMES", (f"{script.name} ran but emitted no extreme via "
                               f"candidate_space and printed none this could "
                               f"parse, so nothing was compared")

    body = normalise(rec.read_text())
    missing, conv = [], []
    for lab, tok in found:
        kind = match_kind(tok, body)
        if kind is None:
            missing.append(f"{lab} {tok}")
        elif kind != "exact":
            conv.append(f"{lab} {tok} ({kind})")

    if missing:
        return "STALE", (f"{len(missing)} of {len(found)} computed extreme(s) "
                         f"absent from ENVELOPE-CHECK.md: "
                         + "; ".join(missing[:4]))
    if conv:
        return "ok*", (f"{len(found)} extreme(s) present, {len(conv)} only "
                       f"under a sign or scale convention: "
                       + "; ".join(conv[:3]))
    return "ok", f"{len(found)} computed extreme(s) all present in the record"


def main(argv: list[str]) -> int:
    if not argv or argv[0] == "--all":
        targets = sorted(p for p in WORKSPACES.iterdir()
                         if p.is_dir() and (p / "attacks").is_dir()
                         and find_script(p) is not None)
    else:
        targets = [Path(a).resolve() for a in argv]

    print("=" * 92)
    print("ENVELOPE FRESHNESS -- does the published envelope match the computed one?")
    print("=" * 92)
    bad = 0
    for ws in targets:
        verdict, detail = check(ws)
        if verdict not in ("ok", "ok*"):
            bad += 1
        print(f"  {ws.name:<34} {verdict:<12} {detail}")
    print("-" * 92)
    print(f"  {len(targets) - bad} of {len(targets)} paper(s) fresh")
    if bad:
        print(f"\n  {bad} paper(s) did NOT pass. A published envelope that its own")
        print("  code no longer reproduces is not evidence, whatever the gate says.")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
